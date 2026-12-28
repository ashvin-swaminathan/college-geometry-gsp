"""
Clean, self-contained RFB 3.8 (VNC) client + live MP4 recorder for driving
The Geometer's Sketchpad inside a headless Tart macOS VM.
"""
from __future__ import annotations

import socket
import struct
import subprocess
import threading
import time
from pathlib import Path
from typing import Iterable, Optional, Tuple

import numpy as np
from Crypto.Cipher import DES
from PIL import Image

# Standard X11 keysyms used by RFB KeyEvent
KEYSYMS = {
    "backspace": 0xFF08,
    "tab": 0xFF09,
    "return": 0xFF0D,
    "enter": 0xFF0D,
    "escape": 0xFF1B,
    "esc": 0xFF1B,
    "delete": 0xFFFF,
    "home": 0xFF50,
    "left": 0xFF51,
    "up": 0xFF52,
    "right": 0xFF53,
    "down": 0xFF54,
    "shift": 0xFFE1,
    "shift_l": 0xFFE1,
    "shift_r": 0xFFE2,
    "ctrl": 0xFFE3,
    "control": 0xFFE3,
    "alt": 0xFFE9,
    "option": 0xFFE9,
    "cmd": 0xFFEB,      # Super_L -> macOS Command in Apple VZ VNC
    "super": 0xFFEB,
    "meta": 0xFFE7,
    "space": 0x0020,
}


def _bit_reverse_byte(b: int) -> int:
    out = 0
    for _ in range(8):
        out = (out << 1) | (b & 1)
        b >>= 1
    return out


def _vnc_des_encrypt(password: str, challenge: bytes) -> bytes:
    key = password.encode("latin-1")[:8].ljust(8, b"\x00")
    rev_key = bytes(_bit_reverse_byte(b) for b in key)
    cipher = DES.new(rev_key, DES.MODE_ECB)
    return cipher.encrypt(challenge)


def _recv_exact(sock: socket.socket, n: int) -> bytes:
    buf = bytearray()
    while len(buf) < n:
        chunk = sock.recv(n - len(buf))
        if not chunk:
            raise ConnectionError("VNC socket closed unexpectedly")
        buf.extend(chunk)
    return bytes(buf)


def _ease_in_out(t: float) -> float:
    return t * t * (3.0 - 2.0 * t)


class VNCClient:
    def __init__(self, host: str = "127.0.0.1", port: int = 5900, password: str = ""):
        self.host = host
        self.port = port
        self.password = password
        self.sock: Optional[socket.socket] = None
        self.width = 0
        self.height = 0
        self.desktop_name = ""
        self.fb: Optional[np.ndarray] = None  # (H, W, 3) uint8 RGB
        self._lock = threading.Lock()
        self._send_lock = threading.Lock()
        self._running = False
        self._rx_thread: Optional[threading.Thread] = None
        self._rec_thread: Optional[threading.Thread] = None
        self._recording = False
        self._ffmpeg: Optional[subprocess.Popen] = None
        self._frame_ready = threading.Event()
        self.cursor_x = 0
        self.cursor_y = 0
        self.draw_cursor_in_video = False  # Enable if server omits cursor from framebuffer
        self._button_mask = 0

    def connect(self, timeout: float = 15.0) -> None:
        self.sock = socket.create_connection((self.host, self.port), timeout=timeout)
        self.sock.settimeout(None)
        self.sock.setsockopt(socket.IPPROTO_TCP, socket.TCP_NODELAY, 1)

        # 1. ProtocolVersion handshake
        server_ver = _recv_exact(self.sock, 12)
        if not server_ver.startswith(b"RFB "):
            raise RuntimeError(f"Not an RFB server: {server_ver!r}")
        # Negotiate 3.8 if supported, else match server
        self.sock.sendall(b"RFB 003.008\n")

        # 2. Security negotiation (RFB 3.8)
        n_types = _recv_exact(self.sock, 1)[0]
        if n_types == 0:
            reason_len = struct.unpack("!I", _recv_exact(self.sock, 4))[0]
            reason = _recv_exact(self.sock, reason_len).decode("utf-8", errors="replace")
            raise RuntimeError(f"VNC connection refused: {reason}")
        sec_types = list(_recv_exact(self.sock, n_types))

        if 1 in sec_types and not self.password:
            self.sock.sendall(bytes([1]))
        elif 2 in sec_types:
            self.sock.sendall(bytes([2]))
            challenge = _recv_exact(self.sock, 16)
            response = _vnc_des_encrypt(self.password, challenge)
            self.sock.sendall(response)
        elif 1 in sec_types:
            self.sock.sendall(bytes([1]))
        else:
            raise RuntimeError(f"Unsupported VNC security types: {sec_types}")

        sec_result = struct.unpack("!I", _recv_exact(self.sock, 4))[0]
        if sec_result != 0:
            reason_len = struct.unpack("!I", _recv_exact(self.sock, 4))[0]
            reason = _recv_exact(self.sock, reason_len).decode("utf-8", errors="replace")
            raise RuntimeError(f"VNC authentication failed ({sec_result}): {reason}")

        # 3. ClientInit (shared = 1)
        self.sock.sendall(b"\x01")

        # 4. ServerInit
        init_hdr = _recv_exact(self.sock, 24)
        self.width, self.height = struct.unpack("!HH", init_hdr[:4])
        name_len = struct.unpack("!I", init_hdr[20:24])[0]
        self.desktop_name = _recv_exact(self.sock, name_len).decode("utf-8", errors="replace")
        self.fb = np.zeros((self.height, self.width, 3), dtype=np.uint8)

        # 5. SetPixelFormat: 32bpp, depth 24, little-endian, RGBX (R=0, G=8, B=16)
        pf = struct.pack(
            "!BBBBHHHBBBxxx",
            32,   # bits-per-pixel
            24,   # depth
            0,    # big-endian-flag (little endian)
            1,    # true-colour-flag
            255, 255, 255,
            0, 8, 16,  # red, green, blue shifts -> byte order R, G, B, X
        )
        self.sock.sendall(b"\x00\x00\x00\x00" + pf)

        # 6. SetEncodings: Raw (0), CopyRect (1), DesktopSize (-223)
        encodings = [0, 1, -223]
        enc_msg = struct.pack("!BBH" + "i" * len(encodings), 2, 0, len(encodings), *encodings)
        self.sock.sendall(enc_msg)

        # Start receiver thread
        self._running = True
        self._rx_thread = threading.Thread(target=self._rx_loop, daemon=True)
        self._rx_thread.start()

        # Request initial full frame
        self._request_update(incremental=False)
        if not self._frame_ready.wait(timeout=10.0):
            raise TimeoutError("Timed out waiting for initial VNC framebuffer")

    def close(self) -> None:
        self.stop_recording()
        self._running = False
        if self.sock:
            try:
                self.sock.shutdown(socket.SHUT_RDWR)
            except OSError:
                pass
            try:
                self.sock.close()
            except OSError:
                pass
            self.sock = None

    def _request_update(self, incremental: bool = True) -> None:
        if not self.sock or not self._running:
            return
        msg = struct.pack("!BBHHHH", 3, 1 if incremental else 0, 0, 0, self.width, self.height)
        with self._send_lock:
            try:
                self.sock.sendall(msg)
            except OSError:
                pass

    def _rx_loop(self) -> None:
        try:
            while self._running and self.sock:
                msg_type = _recv_exact(self.sock, 1)[0]
                if msg_type == 0:  # FramebufferUpdate
                    _recv_exact(self.sock, 1)  # padding
                    n_rects = struct.unpack("!H", _recv_exact(self.sock, 2))[0]
                    for _ in range(n_rects):
                        x, y, w, h, enc = struct.unpack("!HHHHi", _recv_exact(self.sock, 12))
                        if enc == 0:  # Raw
                            raw = _recv_exact(self.sock, w * h * 4)
                            arr = np.frombuffer(raw, dtype=np.uint8).reshape((h, w, 4))[:, :, :3]
                            with self._lock:
                                if self.fb is not None and y + h <= self.height and x + w <= self.width:
                                    self.fb[y : y + h, x : x + w] = arr
                        elif enc == 1:  # CopyRect
                            sx, sy = struct.unpack("!HH", _recv_exact(self.sock, 4))
                            with self._lock:
                                if self.fb is not None:
                                    region = self.fb[sy : sy + h, sx : sx + w].copy()
                                    self.fb[y : y + h, x : x + w] = region
                        elif enc == -223:  # DesktopSize
                            with self._lock:
                                self.width, self.height = w, h
                                self.fb = np.zeros((h, w, 3), dtype=np.uint8)
                        else:
                            raise RuntimeError(f"Unexpected VNC encoding: {enc}")
                    self._frame_ready.set()
                    # Immediately ask for next incremental update
                    self._request_update(incremental=True)
                elif msg_type == 1:  # SetColourMapEntries
                    _recv_exact(self.sock, 3)
                    n_colors = struct.unpack("!H", _recv_exact(self.sock, 2))[0]
                    _recv_exact(self.sock, n_colors * 6)
                elif msg_type == 2:  # Bell
                    pass
                elif msg_type == 3:  # ServerCutText
                    _recv_exact(self.sock, 3)
                    length = struct.unpack("!I", _recv_exact(self.sock, 4))[0]
                    _recv_exact(self.sock, length)
                else:
                    # Unknown server message; bail cleanly
                    break
        except (ConnectionError, OSError):
            pass

    def get_frame(self) -> np.ndarray:
        with self._lock:
            return self.fb.copy()

    def screenshot(self, path: str | Path) -> Path:
        p = Path(path)
        p.parent.mkdir(parents=True, exist_ok=True)
        # Small nudge to ensure latest paint arrived
        self._request_update(incremental=False)
        time.sleep(0.08)
        frame = self.get_frame()
        Image.fromarray(frame).save(p)
        return p

    # --- Input helpers ---

    def _send_pointer(self, x: int, y: int, mask: int) -> None:
        x = max(0, min(self.width - 1, int(round(x))))
        y = max(0, min(self.height - 1, int(round(y))))
        self.cursor_x, self.cursor_y = x, y
        self._button_mask = mask
        msg = struct.pack("!BBHH", 5, mask, x, y)
        with self._send_lock:
            self.sock.sendall(msg)

    def _send_key(self, keysym: int, down: bool) -> None:
        msg = struct.pack("!BBHI", 4, 1 if down else 0, 0, keysym)
        with self._send_lock:
            self.sock.sendall(msg)

    def move(self, x: float, y: float, duration: float = 0.16, steps: int = 14) -> None:
        x0, y0 = self.cursor_x, self.cursor_y
        if duration <= 0 or steps <= 1:
            self._send_pointer(int(round(x)), int(round(y)), self._button_mask)
            return
        dt = duration / steps
        for i in range(1, steps + 1):
            t = _ease_in_out(i / steps)
            nx = x0 + (x - x0) * t
            ny = y0 + (y - y0) * t
            self._send_pointer(int(round(nx)), int(round(ny)), self._button_mask)
            time.sleep(dt)

    def click(
        self,
        x: float,
        y: float,
        button: int = 1,
        hold: float = 0.04,
        move_dur: float = 0.14,
        shift: bool = False,
    ) -> None:
        mask = 1 << (button - 1)
        self.move(x, y, duration=move_dur)
        if shift:
            self._send_key(KEYSYMS["shift"], True)
            time.sleep(0.02)
        self._send_pointer(int(round(x)), int(round(y)), mask)
        time.sleep(hold)
        self._send_pointer(int(round(x)), int(round(y)), 0)
        if shift:
            time.sleep(0.02)
            self._send_key(KEYSYMS["shift"], False)
        time.sleep(0.04)

    def double_click(self, x: float, y: float, move_dur: float = 0.14) -> None:
        self.move(x, y, duration=move_dur)
        ix, iy = int(round(x)), int(round(y))
        for _ in range(2):
            self._send_pointer(ix, iy, 1)
            time.sleep(0.03)
            self._send_pointer(ix, iy, 0)
            time.sleep(0.05)

    def drag(
        self,
        x1: float,
        y1: float,
        x2: float,
        y2: float,
        duration: float = 0.45,
        steps: int = 28,
        button: int = 1,
        move_dur: float = 0.14,
    ) -> None:
        mask = 1 << (button - 1)
        self.move(x1, y1, duration=move_dur)
        self._send_pointer(int(round(x1)), int(round(y1)), mask)
        time.sleep(0.05)
        dt = max(0.005, duration / max(1, steps))
        for i in range(1, steps + 1):
            t = _ease_in_out(i / steps)
            nx = x1 + (x2 - x1) * t
            ny = y1 + (y2 - y1) * t
            self._send_pointer(int(round(nx)), int(round(ny)), mask)
            time.sleep(dt)
        time.sleep(0.05)
        self._send_pointer(int(round(x2)), int(round(y2)), 0)
        time.sleep(0.06)

    def press_hold_drag_release(
        self,
        x1: float,
        y1: float,
        x2: float,
        y2: float,
        hold_before_drag: float = 0.45,
        drag_dur: float = 0.25,
    ) -> None:
        """Useful for GSP pull-out tools (Straightedge / Polygon / Custom Tools)."""
        self.move(x1, y1, duration=0.14)
        self._send_pointer(int(round(x1)), int(round(y1)), 1)
        time.sleep(hold_before_drag)
        steps = 16
        dt = drag_dur / steps
        for i in range(1, steps + 1):
            t = _ease_in_out(i / steps)
            self._send_pointer(int(round(x1 + (x2 - x1) * t)), int(round(y1 + (y2 - y1) * t)), 1)
            time.sleep(dt)
        time.sleep(0.08)
        self._send_pointer(int(round(x2)), int(round(y2)), 0)
        time.sleep(0.08)

    def key_tap(self, key: str | int, modifiers: Iterable[str] = ()) -> None:
        mods = [KEYSYMS[m.lower()] for m in modifiers]
        ks = key if isinstance(key, int) else KEYSYMS.get(key.lower(), ord(key[0]))
        for m in mods:
            self._send_key(m, True)
            time.sleep(0.02)
        self._send_key(ks, True)
        time.sleep(0.03)
        self._send_key(ks, False)
        time.sleep(0.02)
        for m in reversed(mods):
            self._send_key(m, False)
            time.sleep(0.02)

    def type_text(self, text: str, delay: float = 0.025) -> None:
        for ch in text:
            if ch == "\n":
                self.key_tap("return")
            else:
                ks = ord(ch)
                need_shift = ch.isupper() or ch in '~!@#$%^&*()_+{}|:"<>?'
                if need_shift:
                    self._send_key(KEYSYMS["shift"], True)
                    time.sleep(0.01)
                self._send_key(ks, True)
                time.sleep(0.015)
                self._send_key(ks, False)
                if need_shift:
                    time.sleep(0.01)
                    self._send_key(KEYSYMS["shift"], False)
            time.sleep(delay)

    # --- Video Recording ---

    def _draw_cursor(self, frame: np.ndarray, x: int, y: int) -> None:
        """Draw a crisp 2x Retina macOS-style black pointer arrow with white border."""
        h, w, _ = frame.shape
        # Classic macOS arrow polygon vertices (scaled ~2x for 2048x1536 Retina)
        # Body: (0,0) -> (0,32) -> (8,25) -> (14,38) -> (19,36) -> (13,23) -> (23,23) -> (0,0)
        if not hasattr(self, "_cursor_mask"):
            from PIL import Image, ImageDraw
            size = 44
            img = Image.new("RGBA", (size, size), (0, 0, 0, 0))
            d = ImageDraw.Draw(img)
            poly = [(2, 2), (2, 34), (10, 27), (16, 40), (21, 38), (15, 25), (25, 25)]
            # Thick white outline via offsets
            for ox in (-2, -1, 0, 1, 2):
                for oy in (-2, -1, 0, 1, 2):
                    if ox * ox + oy * oy <= 4:
                        d.polygon([(px + ox, py + oy) for px, py in poly], fill=(255, 255, 255, 255))
            d.polygon(poly, fill=(15, 15, 15, 255))
            arr = np.array(img)
            self._cursor_rgb = arr[:, :, :3]
            self._cursor_alpha = arr[:, :, 3] > 128

        x0, y0 = x - 2, y - 2
        ch, cw = self._cursor_alpha.shape
        sx0 = max(0, -x0)
        sy0 = max(0, -y0)
        dx0 = max(0, x0)
        dy0 = max(0, y0)
        dx1 = min(w, x0 + cw)
        dy1 = min(h, y0 + ch)
        if dx1 > dx0 and dy1 > dy0:
            mw = dx1 - dx0
            mh = dy1 - dy0
            mask = self._cursor_alpha[sy0 : sy0 + mh, sx0 : sx0 + mw]
            patch = frame[dy0:dy1, dx0:dx1]
            patch[mask] = self._cursor_rgb[sy0 : sy0 + mh, sx0 : sx0 + mw][mask]

    def start_recording(
        self,
        output_mp4: str | Path,
        fps: int = 18,
        crop: Optional[Tuple[int, int, int, int]] = None,
        scale_to: Optional[Tuple[int, int]] = (1200, 900),
        crf: int = 23,
    ) -> None:
        """Record the VNC framebuffer directly to an H.264 MP4 file."""
        if self._recording:
            self.stop_recording()
        out = Path(output_mp4)
        out.parent.mkdir(parents=True, exist_ok=True)
        if crop:
            cx, cy, cw, ch = crop
            cw -= cw % 2
            ch -= ch % 2
            crop = (cx, cy, cw, ch)
            rw, rh = cw, ch
        else:
            rw = self.width - (self.width % 2)
            rh = self.height - (self.height % 2)
            crop = (0, 0, rw, rh)

        cmd = [
            "ffmpeg",
            "-y",
            "-loglevel", "error",
            "-f", "rawvideo",
            "-pix_fmt", "rgb24",
            "-s", f"{rw}x{rh}",
            "-r", str(fps),
            "-i", "-",
        ]
        if scale_to:
            cmd += ["-vf", f"scale={scale_to[0]}:{scale_to[1]}:flags=lanczos"]
        cmd += [
            "-c:v", "libx264",
            "-preset", "fast",
            "-crf", str(crf),
            "-pix_fmt", "yuv420p",
            "-movflags", "+faststart",
            str(out),
        ]
        self._ffmpeg = subprocess.Popen(cmd, stdin=subprocess.PIPE)
        self._recording = True
        self._rec_thread = threading.Thread(
            target=self._record_loop, args=(fps, crop), daemon=True
        )
        self._rec_thread.start()

    def _record_loop(self, fps: int, crop: Tuple[int, int, int, int]) -> None:
        cx, cy, cw, ch = crop
        period = 1.0 / fps
        next_t = time.monotonic()
        while self._recording and self._ffmpeg and self._ffmpeg.stdin:
            frame = self.get_frame()
            if self.draw_cursor_in_video:
                self._draw_cursor(frame, self.cursor_x, self.cursor_y)
            sub = np.ascontiguousarray(frame[cy : cy + ch, cx : cx + cw])
            try:
                self._ffmpeg.stdin.write(sub.tobytes())
            except BrokenPipeError:
                break
            next_t += period
            sleep_for = next_t - time.monotonic()
            if sleep_for > 0:
                time.sleep(sleep_for)
            else:
                next_t = time.monotonic()

    def stop_recording(self) -> None:
        if not self._recording:
            return
        self._recording = False
        if self._rec_thread:
            self._rec_thread.join(timeout=3.0)
            self._rec_thread = None
        if self._ffmpeg:
            try:
                if self._ffmpeg.stdin:
                    self._ffmpeg.stdin.close()
            except OSError:
                pass
            self._ffmpeg.wait(timeout=10.0)
            self._ffmpeg = None

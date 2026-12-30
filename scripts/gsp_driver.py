"""
High-level Geometer's Sketchpad 5.11 (build 3060) driver over VNC for the
headless Tart macOS VM (2048x1536 Retina framebuffer).

All actions use calibrated menu clicks and exact canvas coordinates (zero
fragile Command-key mappings), so every construction is 100% deterministic
and visually authentic on video.
"""
from __future__ import annotations

import os
import re
import subprocess
import time
from pathlib import Path
from typing import Iterable, Optional, Tuple

import numpy as np
from vnc_client import VNCClient

Pt = Tuple[float, float]

# Calibrated coordinates on 2048x1536 Retina VM framebuffer
MENUS = {
    "sketchpad": (180, 26),
    "file": (308, 26),
    "edit": (394, 26),
    "display": (504, 26),
    "construct": (648, 26),
    "transform": (816, 26),
    "measure": (974, 26),
    "number": (1126, 26),
    "graph": (1252, 26),
    "window": (1372, 26),
    "help": (1485, 26),
}

TOOLS = {
    "arrow": (44, 148),
    "point": (44, 232),
    "compass": (44, 318),
    "straightedge": (44, 405),
    "polygon": (44, 492),
    "text": (44, 578),
    "marker": (44, 665),
    "info": (44, 752),
    "custom": (44, 838),
}

FILE_ITEMS = {
    "new": 92,
    "open": 140,
    "close": 256,
    "save": 305,
    "save_as": 352,
    "export_web": 468,
    "document_options": 540,
}

EDIT_ITEMS = {
    "undo": 92,
    "redo": 140,
    "cut": 212,
    "copy": 256,
    "paste": 300,
    "clear": 344,
    "select_all": 492,
    "select_parents": 540,
    "select_children": 588,
}

CONSTRUCT_ITEMS = {
    "point_on_object": 92,
    "midpoint": 142,
    "intersection": 188,
    "segment": 258,
    "ray": 305,
    "line": 352,
    "parallel_line": 400,
    "perpendicular_line": 448,
    "angle_bisector": 496,
    "circle_center_point": 570,
    "circle_center_radius": 618,
    "arc_on_circle": 665,
    "arc_3_points": 712,
    "interior": 784,
    "locus": 856,
}

DISPLAY_ITEMS = {
    "point_style": 92,
    "line_style": 140,
    "color": 188,
    "text": 236,
    "hide": 305,
    "show_all_hidden": 352,
    "show_labels": 422,
    "label": 470,
    "trace": 540,
    "erase_traces": 588,
    "animate": 656,
}

LINE_STYLE_ITEMS = {
    "hairline": 144,
    "thin": 192,
    "medium": 242,
    "thick": 288,
    "solid": 358,
    "dashed": 406,
    "dotted": 454,
}

COLOR_ITEMS = {
    "black": 190,
    "blue": 241,
    "sky": 291,
    "cyan": 341,
    "lime": 391,
    "yellow": 441,
    "red": 491,
    "magenta": 541,
    "pink": 591,
    "purple": 641,
    "green": 691,
    "orange": 741,
    "brown": 741,
    "navy": 791,
}

TRANSFORM_ITEMS = {
    "mark_center": 96,
    "mark_mirror": 144,
    "mark_angle": 193,
    "mark_ratio": 240,
    "mark_vector": 288,
    "mark_distance": 336,
    "translate": 406,
    "rotate": 454,
    "dilate": 502,
    "reflect": 550,
    "iterate": 622,
}

CUSTOM_TOOL_Y = {
    "Perp Bisector": 1045,
    "Circumcircle": 1089,
    "Incircle": 1135,
    "Orthocenter": 1177,
    "Nine-Point Circle": 1221,
    "Tangents (Pt to Circle)": 1265,
    "Inverse Point": 1309,
    "Centroid": 1353,
    "Excircle": 1397,
    "Point Reflection": 1441,
}

BOUNDS = (150, 160, 1940, 1430)

# Bottom-left corner of the maximized canvas — completely away from macOS Notification banners!
DESELECT_PT = (180, 1450)
VM_SHARED_ROOT = "/Volumes/My Shared Files/project"
HOST_PROJECT_ROOT = Path(__file__).resolve().parent.parent


def discover_vnc_endpoint(log_path: Optional[str] = None) -> Tuple[str, int, str]:
    if os.environ.get("GSP_VNC_PORT") and os.environ.get("GSP_VNC_PASS"):
        return ("127.0.0.1", int(os.environ["GSP_VNC_PORT"]), os.environ["GSP_VNC_PASS"])
    candidates = []
    if log_path:
        candidates.append(Path(log_path))
    else:
        log_dir = os.environ.get("GSP_VNC_LOG_DIR")
        if log_dir and Path(log_dir).exists():
            candidates.extend(sorted(Path(log_dir).glob("*.log"), key=lambda p: p.stat().st_mtime, reverse=True))
    for p in candidates:
        txt = p.read_text(errors="ignore")
        m = re.search(r"vnc://:([^@]+)@([^:]+):(\d+)", txt)
        if m:
            return (m.group(2), int(m.group(3)), m.group(1))
    raise RuntimeError("Could not discover Tart VNC endpoint; set GSP_VNC_PORT and GSP_VNC_PASS")


class GSPDriver:
    def __init__(self, vnc: VNCClient, speed: float = 1.25):
        self.vnc = vnc
        self.vnc.draw_cursor_in_video = True
        self.speed = speed
        self.current_tool = "arrow"
        self._problems_since_restart = 999
        self._pattern_is_solid = False

    def _d(self, sec: float) -> float:
        return max(0.03, sec / self.speed)

    def pause(self, sec: float = 0.2) -> None:
        time.sleep(self._d(sec))

    def begin_problem(self, video_rel_path: str, restart_every: int = 7) -> None:
        """Prepare a spotless canvas with CollegeGeometryTools loaded and start MP4 recording."""
        # Self-healing check: verify Toolbox is visible on left (x=20..70 has light gray/white toolbox)
        need_restart = self._problems_since_restart >= restart_every
        if not need_restart:
            frame = self.vnc.get_frame()
            # Toolbox top white title cap (75:105, 18:65): ~247 when visible vs ~131 wallpaper when hidden
            if frame[75:105, 18:65].mean() < 200:
                need_restart = True
        if need_restart:
            self.restart_fresh_gsp("tools/CollegeGeometryTools.gsp")
            self._problems_since_restart = 0
        else:
            self.clear_including_hidden()
            self.pause(0.25)
            # Verify canvas is spotless white; if anything survived, do a clean restart!
            frame = self.vnc.get_frame()
            non_white = (frame[150:1400, 160:1940] < 245).any(axis=2).mean()
            if non_white > 0.002:
                self.restart_fresh_gsp("tools/CollegeGeometryTools.gsp")
                self._problems_since_restart = 0
        self._problems_since_restart += 1
        self._pattern_is_solid = False
        self.vnc.start_recording(HOST_PROJECT_ROOT / video_rel_path, fps=18, scale_to=(1200, 900), crf=23)
        self.pause(0.25)

    def finish_problem(self, sketch_rel_path: str, qa_png_name: Optional[str] = None) -> Path:
        """Snap QA screenshot, stop recording, and save .gsp file cleanly."""
        self.deselect()
        self.pause(0.30)
        if qa_png_name:
            self.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa" / qa_png_name)
        self.vnc.stop_recording()
        return self.save_as(sketch_rel_path)

    def invoke_tool(self, tool_name: str, *pts: Pt) -> None:
        """Select a Custom Tool from CollegeGeometryTools and click its Given points."""
        self.deselect()
        self.select_custom_tool_at_y(CUSTOM_TOOL_Y[tool_name])
        time.sleep(0.22)
        for pt in pts:
            self.vnc.click(pt[0], pt[1], move_dur=0.16)
            time.sleep(0.24)
        time.sleep(0.28)
        self.deselect()
        self._pattern_is_solid = False

    def style(self, color: Optional[str] = None, weight: Optional[str] = None, pattern: Optional[str] = None) -> None:
        if color:
            self.set_color(color)
        if pattern:
            if pattern == "solid":
                if not self._pattern_is_solid:
                    self.set_line_style("solid")
                    self._pattern_is_solid = True
            else:
                self.set_line_style(pattern)
                self._pattern_is_solid = False
        if weight:
            self.set_line_style(weight)

    def label_point(self, pt: Pt, label: str) -> None:
        self.select_objects(pt)
        self.show_labels()
        self.rename_selected_label(label)

    # --- Tool & Menu helpers ---

    def select_tool(self, tool: str) -> None:
        x, y = TOOLS[tool]
        self.vnc.click(x, y, move_dur=self._d(0.14))
        self.current_tool = tool
        self.pause(0.10)

    def _pick_blank_deselect_pt(self) -> Pt:
        """Pick a guaranteed pure-white canvas point so deselect() NEVER clicks a line or circle."""
        frame = self.vnc.get_frame()
        for cx, cy in [DESELECT_PT, (1960, 1450), (180, 130), (1960, 130), (1024, 1450), (180, 780), (1960, 780)]:
            patch = frame[cy - 10 : cy + 11, cx - 10 : cx + 11]
            if patch.size > 0 and patch.min() >= 245:
                return (cx, cy)
        return DESELECT_PT

    def deselect(self) -> None:
        if self.current_tool != "arrow":
            self.select_tool("arrow")
        pt = self._pick_blank_deselect_pt()
        self.vnc.click(*pt, move_dur=self._d(0.10))
        self.pause(0.08)

    def _dismiss_if_menu_open(self, mx: int) -> bool:
        """Detect a lingering open macOS menu dropdown (R-B warm tint over neutral titlebar) and dismiss with Escape."""
        if not hasattr(self.vnc, "get_frame"):
            return False
        frame = self.vnc.get_frame()
        x0, x1 = max(120, mx - 40), min(frame.shape[1], mx + 160)
        bar = frame[72:105, x0:x1]
        if bar.size > 0 and (bar[:, :, 0].astype(int) - bar[:, :, 2].astype(int)).mean() > 8.0:
            self.vnc.key_tap("escape")
            time.sleep(0.12)
            return True
        return False

    def click_menu(self, menu: str, item_y: int, item_x_offset: int = 80) -> None:
        mx, my = MENUS[menu]
        self.vnc.click(mx, my, move_dur=self._d(0.12))
        time.sleep(0.20)
        self.vnc.click(mx + item_x_offset, item_y, move_dur=self._d(0.12))
        time.sleep(0.26)
        self._dismiss_if_menu_open(mx)

    def file_menu(self, item: str) -> None:
        self.click_menu("file", FILE_ITEMS[item], item_x_offset=80)

    def edit_menu(self, item: str) -> None:
        self.click_menu("edit", EDIT_ITEMS[item], item_x_offset=80)

    def construct(self, item: str) -> None:
        self.click_menu("construct", CONSTRUCT_ITEMS[item], item_x_offset=80)

    def display(self, item: str) -> None:
        self.click_menu("display", DISPLAY_ITEMS[item], item_x_offset=80)

    def transform(self, item: str) -> None:
        self.click_menu("transform", TRANSFORM_ITEMS[item], item_x_offset=80)

    # --- Styling ---

    def set_line_style(self, style: str) -> None:
        mx, my = MENUS["display"]
        sub_y = DISPLAY_ITEMS["line_style"]
        self.vnc.click(mx, my, move_dur=self._d(0.10))
        time.sleep(0.20)
        self.vnc.move(mx + 80, sub_y, duration=self._d(0.10))
        time.sleep(0.12)
        self.vnc.move(mx + 140, sub_y, duration=self._d(0.06))
        time.sleep(0.24)
        # Enter submenu HORIZONTALLY first, then move vertically to item (zero diagonal dismissal!)
        self.vnc.move(980, sub_y, duration=self._d(0.08))
        time.sleep(0.08)
        self.vnc.click(980, LINE_STYLE_ITEMS[style], move_dur=self._d(0.08))
        time.sleep(0.24)
        self._dismiss_if_menu_open(mx)

    def set_color(self, color: str) -> None:
        mx, my = MENUS["display"]
        sub_y = DISPLAY_ITEMS["color"]
        self.vnc.click(mx, my, move_dur=self._d(0.10))
        time.sleep(0.20)
        self.vnc.move(mx + 80, sub_y, duration=self._d(0.10))
        time.sleep(0.12)
        self.vnc.move(mx + 140, sub_y, duration=self._d(0.06))
        time.sleep(0.24)
        # Enter submenu HORIZONTALLY first, then move vertically to swatch (zero diagonal dismissal!)
        self.vnc.move(1000, sub_y, duration=self._d(0.08))
        time.sleep(0.08)
        self.vnc.click(1000, COLOR_ITEMS[color], move_dur=self._d(0.08))
        time.sleep(0.24)
        self._dismiss_if_menu_open(mx)

    def hide_selected(self) -> None:
        self.display("hide")
        # GSP plays a ~0.6s fade-out animation on Hide Objects; wait for it to finish
        # so subsequent clicks on free points cannot trigger a spurious drag delta.
        time.sleep(0.90)

    def show_labels(self) -> None:
        self.display("show_labels")

    def rename_selected_label(self, label: str) -> None:
        self.display("label")
        time.sleep(0.28)
        # Safety guard: if Label... was disabled, the Display menu stayed open (Point Style '>' arrow
        # shows ~79 dark pixels in [82:104, 825:870] vs 0 when closed). Dismiss cleanly without typing!
        frame = self.vnc.get_frame()
        if (frame[82:104, 825:870].mean(axis=2) < 160).sum() >= 20:
            self.deselect()
            return
        self.vnc.type_text(label, delay=0.025)
        time.sleep(0.12)
        self.vnc.key_tap("return")
        time.sleep(0.32)

    def select_all(self) -> None:
        if self.current_tool != "arrow":
            self.select_tool("arrow")
        self.edit_menu("select_all")

    def clear_all(self) -> None:
        self.select_all()
        self.edit_menu("clear")

    def clear_including_hidden(self) -> None:
        """Unhide any hidden construction objects, then clear the entire canvas."""
        self.deselect()
        self.display("show_all_hidden")
        # Always click DESELECT_PT to dismiss Display menu in case Show All Hidden was disabled!
        self.deselect()
        self.pause(0.12)
        self.select_all()
        self.edit_menu("clear")
        self.deselect()

    # --- Geometry primitives ---

    def add_point(self, pt: Pt, label: Optional[str] = None) -> Pt:
        if self.current_tool != "point":
            self.select_tool("point")
        self.vnc.click(pt[0], pt[1], move_dur=self._d(0.16))
        self.pause(0.12)
        if label:
            self.show_labels()
            self.rename_selected_label(label)
        return pt

    def select_objects(self, *pts: Pt, clear_first: bool = True) -> None:
        if clear_first:
            self.deselect()
        elif self.current_tool != "arrow":
            self.select_tool("arrow")
        for pt in pts:
            self.vnc.click(pt[0], pt[1], move_dur=self._d(0.14))
            self.pause(0.10)

    def construct_segment(self, p1: Pt, p2: Pt) -> None:
        self.select_objects(p1, p2)
        self.construct("segment")

    def construct_line(self, p1: Pt, p2: Pt) -> None:
        self.select_objects(p1, p2)
        self.construct("line")

    def construct_ray(self, p1: Pt, p2: Pt) -> None:
        self.select_objects(p1, p2)
        self.construct("ray")

    def construct_midpoint(self, seg_click_pt: Pt, label: Optional[str] = None) -> None:
        self.select_objects(seg_click_pt)
        self.construct("midpoint")
        if label:
            self.show_labels()
            self.rename_selected_label(label)

    def construct_perp(self, point_pt: Pt, line_click_pt: Pt) -> None:
        self.select_objects(point_pt, line_click_pt)
        self.construct("perpendicular_line")

    def construct_parallel(self, point_pt: Pt, line_click_pt: Pt) -> None:
        self.select_objects(point_pt, line_click_pt)
        self.construct("parallel_line")

    def construct_angle_bisector(self, a: Pt, vertex: Pt, b: Pt) -> None:
        self.select_objects(a, vertex, b)
        self.construct("angle_bisector")

    def construct_circle(self, center: Pt, through_pt: Pt) -> None:
        self.select_objects(center, through_pt)
        self.construct("circle_center_point")

    def construct_circle_by_radius(self, center: Pt, seg_click_pt: Pt) -> None:
        self.select_objects(center, seg_click_pt)
        self.construct("circle_center_radius")

    def construct_intersection(self, obj1_pt: Pt, obj2_pt: Pt, label: Optional[str] = None) -> None:
        self.select_objects(obj1_pt, obj2_pt)
        self.construct("intersection")
        if label:
            self.show_labels()
            self.rename_selected_label(label)

    def construct_point_on_object(self, obj_pt: Pt, label: Optional[str] = None) -> None:
        self.select_objects(obj_pt)
        self.construct("point_on_object")
        if label:
            self.show_labels()
            self.rename_selected_label(label)

    def construct_locus(self, driven_pt: Pt, driver_pt: Pt) -> None:
        self.select_objects(driven_pt, driver_pt)
        self.construct("locus")

    def drag_vertex(self, start: Pt, waypoints: Iterable[Pt], step_dur: float = 0.65) -> Pt:
        self.deselect()
        cur = start
        self.vnc.move(cur[0], cur[1], duration=self._d(0.18))
        self.vnc._send_pointer(int(round(cur[0])), int(round(cur[1])), 1)
        self.pause(0.10)
        for wp in waypoints:
            steps = 30
            dt = self._d(step_dur) / steps
            for i in range(1, steps + 1):
                t = i / steps
                e = t * t * (3 - 2 * t)
                nx = cur[0] + (wp[0] - cur[0]) * e
                ny = cur[1] + (wp[1] - cur[1]) * e
                self.vnc._send_pointer(int(round(nx)), int(round(ny)), 1)
                time.sleep(dt)
            cur = wp
            self.pause(0.14)
        self.vnc._send_pointer(int(round(cur[0])), int(round(cur[1])), 0)
        self.pause(0.18)
        return cur

    # --- Custom Tools ---

    def create_custom_tool(self, tool_name: str, select_all: bool = True) -> None:
        if select_all:
            self.select_all()
        self.vnc.press_hold_drag_release(44, 838, 180, 848, hold_before_drag=0.5, drag_dur=0.25)
        self.pause(0.50)
        self.vnc.type_text(tool_name, delay=0.025)
        self.pause(0.15)
        self.vnc.key_tap("return")
        self.pause(0.40)

    def select_custom_tool_at_y(self, menu_y: int) -> None:
        self.vnc.press_hold_drag_release(44, 838, 180, menu_y, hold_before_drag=0.5, drag_dur=0.28)
        self.current_tool = "custom"
        self.pause(0.20)

    # --- Document management ---

    def new_sketch(self) -> None:
        self.file_menu("new")
        self.pause(0.45)
        self.resize_active_window_to_full()

    def close_sketch(self) -> None:
        self.file_menu("close")
        self.pause(0.35)

    def resize_active_window_to_full(self) -> None:
        frame = self.vnc.get_frame()
        white = (frame[:, :, 0] > 248) & (frame[:, :, 1] > 248) & (frame[:, :, 2] > 248)
        ys, xs = np.where(white[100:, 110:])
        if len(xs) > 0:
            max_x = int(xs.max()) + 110
            max_y = int(ys.max()) + 100
            if max_x < 1950 or max_y < 1450:
                self.vnc.drag(max_x, max_y, 2032, 1520, duration=0.28, steps=18)
                self.pause(0.30)

    def save_as(self, rel_path: str) -> Path:
        """
        Save current GSP document via File -> Save As... into the VM's default
        save folder (~/Documents), then copy it into our shared host project folder.
        """
        host_path = HOST_PROJECT_ROOT / rel_path
        host_path.parent.mkdir(parents=True, exist_ok=True)
        unique_stem = f"gsp_export_{int(time.time() * 1000)}"

        self.deselect()
        self.file_menu("save_as")
        time.sleep(1.5)
        self.vnc.type_text(unique_stem, delay=0.025)
        time.sleep(0.35)
        self.vnc.key_tap("return")
        time.sleep(1.3)

        vm_dest = f"{VM_SHARED_ROOT}/{rel_path}"
        cmd = (
            f'f=$(find "{VM_SHARED_ROOT}/tools" "$HOME/Documents" "$HOME/Desktop" "$HOME" -maxdepth 2 -name "*{unique_stem[4:]}*" 2>/dev/null | head -n 1); '
            f'if [ -n "$f" ]; then mkdir -p "$(dirname "{vm_dest}")" && cp "$f" "{vm_dest}" && rm -f "$f" && echo "SAVED:$f"; '
            f'else echo "NOT_FOUND"; fi'
        )
        res = subprocess.run(["tart", "exec", "gsp-vm", "bash", "-c", cmd], capture_output=True, text=True)
        print("save_as:", res.stdout.strip(), res.stderr.strip())
        return host_path

    def restart_fresh_gsp(self, open_rel_path: Optional[str] = None) -> None:
        """Cleanly restart GSP inside VM (optional: opening a specific .gsp file)."""
        subprocess.run(["tart", "exec", "gsp-vm", "bash", "-c", "killall Sketchpad Tips Calendar 2>/dev/null || true"], check=False)
        time.sleep(0.8)
        if open_rel_path:
            vm_path = f"{VM_SHARED_ROOT}/{open_rel_path}"
            subprocess.run(["tart", "exec", "gsp-vm", "open", "-a", "/Applications/GSP 5.11 (3060).app", vm_path], check=True)
        else:
            subprocess.run(["tart", "exec", "gsp-vm", "open", "-a", "/Applications/GSP 5.11 (3060).app"], check=True)
        time.sleep(3.6)
        # Dismiss splash screen cleanly before recording
        self.vnc.click(1000, 700, move_dur=0.1)
        time.sleep(0.5)
        # Ensure Toolbox is visible (title cap mean ~247 visible vs ~131 hidden)
        for _ in range(2):
            frame = self.vnc.get_frame()
            if frame[75:105, 18:65].mean() >= 200:
                break
            self.click_menu("display", 974, item_x_offset=80)
            time.sleep(0.5)
        self.resize_active_window_to_full()
        self.current_tool = "arrow"
        self.deselect()

    def open_file_in_vm(self, rel_path: str) -> None:
        vm_path = f"{VM_SHARED_ROOT}/{rel_path}"
        subprocess.run(
            ["tart", "exec", "gsp-vm", "open", "-a", "/Applications/GSP 5.11 (3060).app", vm_path],
            check=True,
        )
        self.pause(1.2)
        self.resize_active_window_to_full()

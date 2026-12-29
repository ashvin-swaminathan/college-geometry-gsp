#!/usr/bin/env python3
"""
Synthesize an original, copyright-free warm felt-piano & ambient pad stereo soundtrack
(48 kHz, 16-bit PCM WAV) for the College Geometry YouTube highlight reel.
"""
import argparse
import math
import wave
import numpy as np

SR = 48000


def midi_to_hz(m: float) -> float:
    return 440.0 * (2.0 ** ((m - 69.0) / 12.0))


def add_felt_piano_note(buf_l, buf_r, t_start, midi_note, dur, vel=0.5, pan=0.0):
    """Warm damped felt-piano note with realistic harmonic rolloff and soft hammer attack."""
    n0 = int(t_start * SR)
    # Allow gentle release tail beyond dur
    total_dur = dur + 2.2
    n_len = int(total_dur * SR)
    if n0 >= len(buf_l):
        return
    n_len = min(n_len, len(buf_l) - n0)
    if n_len <= 0:
        return

    t = np.arange(n_len, dtype=np.float32) / SR
    f0 = midi_to_hz(midi_note)

    # Soft hammer attack (12ms) + smooth release
    attack = np.minimum(1.0, t / 0.014)
    # Smooth cosine-ish attack
    attack = 0.5 - 0.5 * np.cos(np.pi * attack)

    # Higher harmonics decay much faster -> warm, non-harsh felt piano tone
    sig = np.zeros(n_len, dtype=np.float32)
    harmonics = [
        (1.0, 1.00, 1.15),
        (2.0005, 0.36, 2.2),
        (3.0018, 0.12, 3.8),
        (4.0040, 0.04, 5.6),
        (5.0080, 0.015, 7.5),
    ]
    # Slight scale with register (higher notes decay faster)
    reg_scale = 2.0 ** ((midi_note - 60.0) / 28.0)
    for ratio, amp, decay_rate in harmonics:
        freq = f0 * ratio
        if freq > 9500.0:
            continue
        env = np.exp(-t * decay_rate * reg_scale)
        sig += (amp * env) * np.sin(2.0 * np.pi * freq * t)

    # Gentle release damper after dur
    rel_mask = t > dur
    if np.any(rel_mask):
        sig[rel_mask] *= np.exp(-(t[rel_mask] - dur) * 2.8)

    sig *= attack * (vel * 0.18)

    # Equal-power stereo pan (-1..+1)
    angle = (pan + 1.0) * (math.pi / 4.0)
    buf_l[n0:n0 + n_len] += sig * math.cos(angle)
    buf_r[n0:n0 + n_len] += sig * math.sin(angle)


def add_ambient_pad(buf_l, buf_r, t_start, midi_notes, dur, vel=0.35):
    """Lush detuned warm string/choir pad with slow swell."""
    n0 = int(t_start * SR)
    total_dur = dur + 2.8
    n_len = int(total_dur * SR)
    if n0 >= len(buf_l):
        return
    n_len = min(n_len, len(buf_l) - n0)
    if n_len <= 0:
        return

    t = np.arange(n_len, dtype=np.float32) / SR
    # Smooth swell in (1.6s), hold, smooth swell out (2.5s)
    env_in = np.minimum(1.0, t / 1.8)
    env_in = 0.5 - 0.5 * np.cos(np.pi * env_in)
    env_out = np.ones(n_len, dtype=np.float32)
    tail_mask = t > dur
    if np.any(tail_mask):
        u = np.minimum(1.0, (t[tail_mask] - dur) / 2.6)
        env_out[tail_mask] = 0.5 + 0.5 * np.cos(np.pi * u)
    env = env_in * env_out

    # Slow breathing LFO
    lfo = 1.0 + 0.06 * np.sin(2.0 * np.pi * 0.18 * t)

    pad_l = np.zeros(n_len, dtype=np.float32)
    pad_r = np.zeros(n_len, dtype=np.float32)
    for idx, m in enumerate(midi_notes):
        f0 = midi_to_hz(m)
        # Mild ±4 cent detuning between L and R for natural stereo width
        fl = f0 * 0.9977
        fr = f0 * 1.0023
        ph = idx * 0.9
        # Warm fundamental + gentle 2nd harmonic
        wl = np.sin(2.0 * np.pi * fl * t + ph) + 0.16 * np.sin(4.0 * np.pi * fl * t + ph)
        wr = np.sin(2.0 * np.pi * fr * t + ph) + 0.16 * np.sin(4.0 * np.pi * fr * t + ph)
        pad_l += wl
        pad_r += wr

    scale = (vel * 0.042 / max(1, len(midi_notes))) * env * lfo
    buf_l[n0:n0 + n_len] += pad_l * scale
    buf_r[n0:n0 + n_len] += pad_r * scale


def add_bell_harmonic(buf_l, buf_r, t_start, midi_note, vel=0.25, pan=0.0):
    """Delicate crystalline chime accent (sparse, for sparkle)."""
    n0 = int(t_start * SR)
    n_len = int(3.2 * SR)
    if n0 >= len(buf_l):
        return
    n_len = min(n_len, len(buf_l) - n0)
    if n_len <= 0:
        return
    t = np.arange(n_len, dtype=np.float32) / SR
    f0 = midi_to_hz(midi_note)
    attack = 1.0 - np.exp(-t / 0.008)
    sig = (
        np.exp(-t * 1.3) * np.sin(2.0 * np.pi * f0 * t)
        + 0.22 * np.exp(-t * 3.1) * np.sin(2.0 * np.pi * f0 * 2.0 * t)
    )
    sig *= attack * (vel * 0.075)
    angle = (pan + 1.0) * (math.pi / 4.0)
    buf_l[n0:n0 + n_len] += sig * math.cos(angle)
    buf_r[n0:n0 + n_len] += sig * math.sin(angle)


def apply_stereo_reverb(buf_l, buf_r, wet=0.34):
    """Smooth vectorized multi-tap stereo reverb with warm high-frequency damping."""
    n = len(buf_l)
    # Build two decorrelated sparse exponentially decaying impulse responses (1.8s)
    rng = np.random.default_rng(42)
    ir_len = int(1.9 * SR)
    ir_l = np.zeros(ir_len, dtype=np.float32)
    ir_r = np.zeros(ir_len, dtype=np.float32)

    # Early reflections (musical room feel)
    early_ms = [23, 37, 53, 71, 97, 131, 167, 211]
    for i, ms in enumerate(early_ms):
        idx = int(ms * SR / 1000)
        amp = 0.22 * (0.82 ** i)
        if i % 2 == 0:
            ir_l[idx] += amp
            ir_r[idx + int(7 * SR / 1000)] += amp * 0.75
        else:
            ir_r[idx] += amp
            ir_l[idx + int(9 * SR / 1000)] += amp * 0.75

    # Dense smooth late tail (filtered white noise with exponential decay)
    t_ir = np.arange(ir_len, dtype=np.float32) / SR
    decay = np.exp(-t_ir * 2.9) * np.minimum(1.0, t_ir / 0.06)
    noise_l = rng.standard_normal(ir_len).astype(np.float32) * decay * 0.015
    noise_r = rng.standard_normal(ir_len).astype(np.float32) * decay * 0.015
    # Low-pass filter the late reverb tail with a simple moving average so it stays silky warm
    kernel = np.hanning(31).astype(np.float32)
    kernel /= kernel.sum()
    ir_l += np.convolve(noise_l, kernel, mode="same")
    ir_r += np.convolve(noise_r, kernel, mode="same")

    # FFT convolution (super fast!)
    fft_n = 1 << (n + ir_len - 1).bit_length()
    wet_l = np.fft.irfft(np.fft.rfft(buf_l, fft_n) * np.fft.rfft(ir_l, fft_n), fft_n)[:n]
    wet_r = np.fft.irfft(np.fft.rfft(buf_r, fft_n) * np.fft.rfft(ir_r, fft_n), fft_n)[:n]

    # Subtle cross-feed for spaciousness
    out_l = (1.0 - wet * 0.4) * buf_l + wet * (0.78 * wet_l + 0.22 * wet_r)
    out_r = (1.0 - wet * 0.4) * buf_r + wet * (0.78 * wet_r + 0.22 * wet_l)
    return out_l.astype(np.float32), out_r.astype(np.float32)


def generate_soundtrack(duration_sec: float, out_wav: str):
    n_samples = int(math.ceil(duration_sec * SR))
    buf_l = np.zeros(n_samples, dtype=np.float32)
    buf_r = np.zeros(n_samples, dtype=np.float32)

    bpm = 84.0
    beat = 60.0 / bpm  # ~0.7143s
    bar = beat * 4.0   # ~2.857s

    # Chord progressions in D major (warm, reflective, mathematical elegance)
    # Each tuple: (bass_midi, pad_midis, arpeggio_midis, melody_midis)
    prog_a = [
        # Dmaj9
        (38, [50, 57, 61, 64, 66], [50, 57, 61, 66, 64, 69, 66, 61], [74, 73, 69]),
        # Bm9
        (35, [47, 54, 57, 61, 62], [47, 54, 57, 62, 61, 66, 62, 57], [71, 69, 66]),
        # Gmaj9
        (43, [43, 50, 54, 57, 59], [43, 50, 54, 59, 57, 62, 59, 54], [69, 67, 66]),
        # A6sus4 -> Aadd9
        (45, [45, 52, 57, 59, 61], [45, 52, 57, 61, 59, 64, 61, 57], [69, 71, 73]),
    ]

    prog_b = [
        # F#m9 (deeper contemplative Olympiad color)
        (42, [42, 49, 52, 56, 57], [42, 49, 52, 57, 56, 61, 57, 52], [73, 71, 69]),
        # Gmaj7#11
        (43, [43, 50, 54, 59, 61], [43, 50, 54, 59, 61, 66, 61, 59], [74, 73, 71]),
        # Em9
        (40, [40, 47, 50, 54, 55], [40, 47, 50, 55, 54, 59, 55, 50], [71, 69, 67]),
        # A9sus4
        (45, [45, 52, 55, 59, 62], [45, 52, 55, 59, 62, 64, 61, 57], [71, 73, 76]),
    ]

    total_bars = int(math.ceil(duration_sec / bar)) + 1
    rng = np.random.default_rng(1337)

    for b in range(total_bars):
        t_bar = b * bar
        if t_bar >= duration_sec - 1.5:
            break

        # Choose progression section based on musical arc
        # 0..15: A (Intro + Act I + Act II)
        # 16..31: B then A (Act III Olympiad depth)
        # 32..end: A with richer upper shimmer (Act IV + Finale)
        cycle = (b // 4) % 4
        use_b = (cycle == 2) and (b >= 12)
        prog = prog_b if use_b else prog_a
        bass, pad, arp, mel = prog[b % 4]

        # Dynamic energy envelope across the whole video (gently swells into middle & finale)
        prog_frac = t_bar / max(1.0, duration_sec)
        energy = 0.72 + 0.28 * math.sin(math.pi * min(1.0, prog_frac * 1.15))
        if prog_frac > 0.80:
            energy = 0.96  # Warm triumphant finale
        if b == 0:
            energy = 0.58  # Gentle intro

        # 1. Ambient pad every bar (smooth overlapping chords)
        add_ambient_pad(buf_l, buf_r, t_bar, pad, dur=bar * 1.05, vel=0.40 * energy)

        # 2. Warm low bass piano note on beat 1 (and gentle fifth on beat 3.5 occasionally)
        add_felt_piano_note(buf_l, buf_r, t_bar, bass, dur=bar * 0.95, vel=0.58 * energy, pan=-0.18)
        if b >= 2 and (b % 2 == 1):
            add_felt_piano_note(buf_l, buf_r, t_bar + 2.5 * beat, bass + 12, dur=beat * 1.6, vel=0.32 * energy, pan=-0.10)

        # 3. Flowing 8th-note felt-piano arpeggio (gentle human timing & velocity curve)
        for step in range(8):
            t_note = t_bar + step * (beat * 0.5) + float(rng.uniform(-0.008, 0.008))
            if t_note < 0 or t_note >= duration_sec - 2.5:
                continue
            note = arp[step % len(arp)]
            # Accent beats 1 and 4 subtly
            accent = 1.0 if step in (0, 3, 6) else 0.74
            vel = (0.44 * energy * accent) * float(rng.uniform(0.90, 1.08))
            pan = np.clip((note - 60.0) / 28.0, -0.55, 0.55)
            add_felt_piano_note(buf_l, buf_r, t_note, note, dur=beat * 1.35, vel=vel, pan=float(pan))

        # 4. Singing lyrical top melody (enters gently from bar 2 onward)
        if b >= 2 and t_bar < duration_sec - 4.0:
            mel_beats = [0.0, 1.5, 3.0] if (b % 2 == 0) else [0.5, 2.0, 3.0]
            for j, mb in enumerate(mel_beats):
                if j == 2 and (b % 3 == 1):
                    continue  # Leave lyrical breathing space
                t_m = t_bar + mb * beat
                if t_m >= duration_sec - 3.5:
                    continue
                m_note = mel[j % len(mel)]
                if prog_frac > 0.78 and j == 0:
                    # Subtle octave lift in finale
                    add_bell_harmonic(buf_l, buf_r, t_m, m_note + 12, vel=0.30, pan=0.22 if b % 2 == 0 else -0.22)
                add_felt_piano_note(buf_l, buf_r, t_m, m_note, dur=beat * 2.0, vel=0.52 * energy, pan=0.18)

        # 5. Occasional crystalline harmonic sparkle on chord changes
        if b >= 4 and (b % 2 == 0) and t_bar < duration_sec - 4.0:
            spark = pad[-1] + 12
            add_bell_harmonic(buf_l, buf_r, t_bar + 0.02, spark, vel=0.22 * energy, pan=-0.30 if (b % 4 == 0) else 0.30)

    # Final resolving Dmaj9 chord at end
    t_resolve = max(0.0, duration_sec - 5.2)
    for k, m in enumerate([38, 50, 57, 61, 66, 74]):
        add_felt_piano_note(buf_l, buf_r, t_resolve + k * 0.055, m, dur=4.5, vel=0.45, pan=(k - 2.5) * 0.14)

    # Lush stereo reverb
    out_l, out_r = apply_stereo_reverb(buf_l, buf_r, wet=0.36)

    # Gentle soft-clip warmth + normalize to comfortable YouTube background level (-15 LUFS ~ RMS 0.14)
    out_l = np.tanh(out_l * 1.15) / 1.15
    out_r = np.tanh(out_r * 1.15) / 1.15

    rms = math.sqrt(float(np.mean(out_l ** 2 + out_r ** 2) * 0.5) + 1e-12)
    target_rms = 0.145
    gain = min(target_rms / rms, 0.88 / max(1e-6, float(np.max(np.abs(out_l))), float(np.max(np.abs(out_r)))))
    out_l *= gain
    out_r *= gain

    # Smooth 2.2s fade-in and 4.2s fade-out
    fi = min(n_samples, int(2.2 * SR))
    fo = min(n_samples, int(4.2 * SR))
    fade_in = 0.5 - 0.5 * np.cos(np.pi * np.linspace(0, 1, fi, dtype=np.float32))
    fade_out = 0.5 + 0.5 * np.cos(np.pi * np.linspace(0, 1, fo, dtype=np.float32))
    out_l[:fi] *= fade_in
    out_r[:fi] *= fade_in
    out_l[-fo:] *= fade_out
    out_r[-fo:] *= fade_out

    # Interleave to int16 stereo WAV
    interleaved = np.empty(n_samples * 2, dtype=np.int16)
    interleaved[0::2] = np.clip(out_l * 32767.0, -32767, 32767).astype(np.int16)
    interleaved[1::2] = np.clip(out_r * 32767.0, -32767, 32767).astype(np.int16)

    with wave.open(out_wav, "wb") as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(SR)
        wf.writeframes(interleaved.tobytes())

    print(f"Wrote soundtrack {out_wav} ({duration_sec:.2f}s, peak={max(np.max(np.abs(out_l)), np.max(np.abs(out_r))):.3f}, rms={math.sqrt(float(np.mean(out_l**2+out_r**2)*0.5)):.3f})")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--duration", type=float, default=195.0)
    ap.add_argument("--out", type=str, required=True)
    args = ap.parse_args()
    generate_soundtrack(args.duration, args.out)

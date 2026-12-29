#!/usr/bin/env python3
"""
Render a polished 1080p YouTube highlight reel (1920x1080, 30fps, H.264 + AAC)
and 1280x720 YouTube thumbnail showcasing Chapters I & II of Nathan Altshiller-Court's
*College Geometry* constructed live in Geometer's Sketchpad 5.11.
"""
import glob
import json
import math
import os
import shutil
import subprocess
import sys
from dataclasses import dataclass
from typing import List, Optional, Tuple

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WORK = os.path.join(ROOT, "scratch", "youtube_build")
OUT_VIDEO = os.path.join(ROOT, "videos", "youtube_highlight_ch01_ch02.mp4")
OUT_THUMB = os.path.join(ROOT, "videos", "youtube_thumbnail_ch01_ch02.png")

W, H = 1920, 1080
FPS = 30
XFADE = 0.45

# Left GSP viewport placement inside 1920x1080 (exact 1.3448 aspect = cropped GSP window)
VP_X, VP_Y, VP_W, VP_H = 44, 62, 1248, 928
VP_RADIUS = 14

# Font paths (macOS verified)
F_SERIF_BOLD = "/System/Library/Fonts/Supplemental/Georgia Bold.ttf"
F_SERIF_REG = "/System/Library/Fonts/Supplemental/Georgia.ttf"
F_SERIF_ITAL = "/System/Library/Fonts/Supplemental/Georgia Italic.ttf"
F_SANS = "/System/Library/Fonts/Avenir Next.ttc"
F_SANS_FALLBACK = "/System/Library/Fonts/HelveticaNeue.ttc"

# Act color palette
ACT_COLORS = {
    1: (240, 190, 94),   # Warm Gold
    2: (86, 194, 246),   # Sky Cyan
    3: (244, 140, 102),  # Coral Amber
    4: (79, 216, 164),   # Emerald Mint
    5: (196, 164, 255),  # Soft Lavender (Finale)
}


def load_font(path: str, size: int, index: int = 0) -> ImageFont.FreeTypeFont:
    try:
        return ImageFont.truetype(path, size, index=index)
    except Exception:
        return ImageFont.truetype(F_SANS_FALLBACK, size)


# Avenir Next TTC face indices on macOS:
# Let's probe safe indices: 0=Bold, 1=DemiBold, 2=DemiBoldItalic, 5=Medium, 7=Regular
def sans_bold(size: int):
    return load_font(F_SANS, size, index=0)


def sans_demi(size: int):
    return load_font(F_SANS, size, index=2)


def sans_med(size: int):
    return load_font(F_SANS, size, index=5)


def sans_reg(size: int):
    return load_font(F_SANS, size, index=7)


def serif_bold(size: int):
    return load_font(F_SERIF_BOLD, size)


def serif_reg(size: int):
    return load_font(F_SERIF_REG, size)


def serif_ital(size: int):
    return load_font(F_SERIF_ITAL, size)


def wrap_text(draw: ImageDraw.ImageDraw, text: str, font: ImageFont.FreeTypeFont, max_w: int) -> List[str]:
    words = text.split()
    lines = []
    cur = ""
    for w in words:
        test = (cur + " " + w).strip()
        bbox = draw.textbbox((0, 0), test, font=font)
        if bbox[2] - bbox[0] <= max_w:
            cur = test
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_blueprint_background(w: int, h: int, accent=(240, 190, 94), seed=1) -> Image.Image:
    """Deep midnight architectural blueprint with subtle radial gradient, fine grid, and delicate Euclidean arcs."""
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    nx = (xx - w * 0.35) / (w * 0.85)
    ny = (yy - h * 0.42) / (h * 0.85)
    r2 = np.clip(nx * nx + ny * ny, 0.0, 1.8)
    # Deep navy center (#111B36) fading to obsidian (#060A15)
    r_ch = np.clip(18.0 - 11.0 * r2, 6, 26)
    g_ch = np.clip(29.0 - 17.0 * r2, 10, 38)
    b_ch = np.clip(58.0 - 30.0 * r2, 20, 74)
    # Subtle warm/accent glow near right sidebar top
    gx = (xx - w * 0.84) / (w * 0.35)
    gy = (yy - h * 0.20) / (h * 0.45)
    glow = np.exp(-(gx * gx + gy * gy) * 1.6) * 0.075
    r_ch = np.clip(r_ch + accent[0] * glow, 0, 255)
    g_ch = np.clip(g_ch + accent[1] * glow, 0, 255)
    b_ch = np.clip(b_ch + accent[2] * glow, 0, 255)

    rgb = np.stack([r_ch, g_ch, b_ch], axis=-1).astype(np.uint8)
    bg = Image.fromarray(rgb, mode="RGB").convert("RGBA")

    overlay = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(overlay)

    # Fine architectural grid
    step = int(64 * (w / 1920.0))
    grid_col = (130, 170, 240, 11)
    for x in range(0, w, step):
        d.line([(x, 0), (x, h)], fill=grid_col, width=1)
    for y in range(0, h, step):
        d.line([(0, y), (w, y)], fill=grid_col, width=1)

    # Delicate Euclidean compass arcs in background
    sc = w / 1920.0
    arcs = [
        (int(1640 * sc), int(180 * sc), int(340 * sc), (accent[0], accent[1], accent[2], 22)),
        (int(1760 * sc), int(860 * sc), int(290 * sc), (130, 175, 255, 18)),
        (int(1420 * sc), int(540 * sc), int(480 * sc), (130, 175, 255, 13)),
        (int(220 * sc), int(920 * sc), int(360 * sc), (accent[0], accent[1], accent[2], 14)),
    ]
    for cx, cy, rad, col in arcs:
        d.ellipse([cx - rad, cy - rad, cx + rad, cy + rad], outline=col, width=max(1, int(1.5 * sc)))
        # Tiny center crosshair
        cr = max(4, int(6 * sc))
        d.line([(cx - cr, cy), (cx + cr, cy)], fill=col, width=1)
        d.line([(cx, cy - cr), (cx, cy + cr)], fill=col, width=1)

    return Image.alpha_composite(bg, overlay)


def draw_geometric_emblem(draw: ImageDraw.ImageDraw, cx: int, cy: int, rad: int, gold=(240, 190, 94), cyan=(86, 194, 246)):
    """Draw a crisp classical Euclidean emblem: circumcircle, triangle, orthocenter/Euler line, nine-point circle."""
    # Outer faint compass ring
    r_out = int(rad * 1.16)
    draw.ellipse([cx - r_out, cy - r_out, cx + r_out, cy + r_out], outline=(*gold, 55), width=2)
    # Main circumcircle
    draw.ellipse([cx - rad, cy - rad, cx + rad, cy + rad], outline=(*cyan, 170), width=4)

    # Vertices of scalene triangle on circumcircle
    angles = [-1.18, 0.42, 2.52]
    pts = [(cx + rad * math.cos(a), cy + rad * math.sin(a)) for a in angles]
    A, B, C = pts

    # Triangle sides
    draw.line([A, B, C, A], fill=(248, 250, 252, 225), width=4)

    # Circumcenter O = (cx, cy), Centroid G, Orthocenter H = A+B+C - 2O, Nine-point center N = (O+H)/2
    O = (float(cx), float(cy))
    G = ((A[0] + B[0] + C[0]) / 3.0, (A[1] + B[1] + C[1]) / 3.0)
    H = (A[0] + B[0] + C[0] - 2 * O[0], A[1] + B[1] + C[1] - 2 * O[1])
    N = ((O[0] + H[0]) / 2.0, (O[1] + H[1]) / 2.0)

    # Nine-point circle (radius = rad / 2)
    r9 = rad * 0.5
    draw.ellipse([N[0] - r9, N[1] - r9, N[0] + r9, N[1] + r9], outline=(*gold, 195), width=3)

    # Subtle altitudes
    def foot(P, U, V):
        ux, uy = V[0] - U[0], V[1] - U[1]
        t = ((P[0] - U[0]) * ux + (P[1] - U[1]) * uy) / (ux * ux + uy * uy)
        return (U[0] + t * ux, U[1] + t * uy)

    for P, U, V in [(A, B, C), (B, C, A), (C, A, B)]:
        F = foot(P, U, V)
        draw.line([P, F], fill=(148, 178, 230, 85), width=2)

    # Euler line extending slightly beyond O and H
    dx, dy = H[0] - O[0], H[1] - O[1]
    e0 = (O[0] - 0.45 * dx, O[1] - 0.45 * dy)
    e1 = (H[0] + 0.35 * dx, H[1] + 0.35 * dy)
    draw.line([e0, e1], fill=(*gold, 235), width=5)

    # Vertices & Euler points
    for px, py in pts:
        draw.ellipse([px - 7, py - 7, px + 7, py + 7], fill=(248, 250, 252, 255), outline=(14, 23, 46, 255), width=2)
    for (px, py), col in [(O, cyan), (N, gold), (G, (79, 216, 164)), (H, (244, 140, 102))]:
        draw.ellipse([px - 8, py - 8, px + 8, py + 8], fill=(*col, 255), outline=(8, 13, 27, 255), width=2)


def pill_fill(accent: Tuple[int, int, int], strength: float = 0.22) -> Tuple[int, int, int, int]:
    """Rich opaque dark-tinted pill fill blended over #0D162C (avoids PIL RGBA alpha-replace bug)."""
    br, bg, bb = 13, 22, 44
    r = int(br * (1.0 - strength) + accent[0] * strength)
    g = int(bg * (1.0 - strength) + accent[1] * strength)
    b = int(bb * (1.0 - strength) + accent[2] * strength)
    return (r, g, b, 255)


def make_title_card(out_path: str):
    """Supersampled 2x -> 1920x1080 Opening Title Card."""
    sw, sh = W * 2, H * 2
    img = draw_blueprint_background(sw, sh, accent=(240, 190, 94))
    d = ImageDraw.Draw(img)

    # Hero Euclidean emblem on the right side
    draw_geometric_emblem(d, int(sw * 0.76), int(sh * 0.49), int(sh * 0.30))

    # Left editorial typography block
    lx = int(170 * 2)
    # Top pill (crisp opaque dark-gold tint + bright gold border + bright ivory-gold text)
    pill_f = sans_demi(24 * 2)
    pill_txt = "NATHAN ALTSHILLER-COURT  ·  CHAPTERS I & II"
    pb = d.textbbox((0, 0), pill_txt, font=pill_f)
    pw, ph = pb[2] - pb[0], pb[3] - pb[1]
    d.rounded_rectangle([lx, 215 * 2, lx + pw + 44 * 2, 215 * 2 + ph + 24 * 2], radius=24 * 2,
                        fill=pill_fill((240, 190, 94), 0.18), outline=(240, 190, 94, 230), width=3)
    d.text((lx + 22 * 2, 215 * 2 + 10 * 2), pill_txt, font=pill_f, fill=(248, 218, 140, 255))

    # Main Title
    d.text((lx, 295 * 2), "College", font=serif_bold(112 * 2), fill=(248, 250, 252, 255))
    d.text((lx, 412 * 2), "Geometry", font=serif_bold(112 * 2), fill=(240, 190, 94, 255))

    # Subtitle
    sub_f = serif_ital(34 * 2)
    d.text((lx, 560 * 2), "Constructed Live in The Geometer's Sketchpad 5.11", font=sub_f, fill=(203, 213, 225, 255))

    # Gold hairline divider
    d.rounded_rectangle([lx, 636 * 2, lx + 140 * 2, 642 * 2], radius=3 * 2, fill=(240, 190, 94, 230))

    # Stats row
    stats = [
        ("251", "Dynamic Constructions"),
        ("7", "Custom GSP Tools"),
        ("100%", "Live-Drag Verified"),
    ]
    sx = lx
    for val, lbl in stats:
        d.text((sx, 678 * 2), val, font=sans_bold(50 * 2), fill=(248, 250, 252, 255))
        d.text((sx, 742 * 2), lbl, font=sans_reg(22 * 2), fill=(148, 163, 184, 255))
        sx += 295 * 2

    # Bottom quiet note
    d.text((lx, 895 * 2), "Every figure constructed from scratch via pure GUI — zero shortcuts, zero static plots.",
           font=sans_reg(22 * 2), fill=(120, 140, 175, 255))

    img.convert("RGB").resize((W, H), Image.LANCZOS).save(out_path)


def make_act_slate(act_num: int, roman: str, title: str, subtitle: str, detail: str, out_path: str):
    """Supersampled 2x -> 1920x1080 Act Transition Slate."""
    accent = ACT_COLORS[act_num]
    sw, sh = W * 2, H * 2
    img = draw_blueprint_background(sw, sh, accent=accent)
    d = ImageDraw.Draw(img)

    cx, cy = sw // 2, sh // 2

    # Subtle decorative centered compass ring
    r1, r2 = 380 * 2, 430 * 2
    d.ellipse([cx - r1, cy - r1, cx + r1, cy + r1], outline=(*accent, 34), width=3)
    d.ellipse([cx - r2, cy - r2, cx + r2, cy + r2], outline=(148, 185, 255, 20), width=2)

    # Act pill
    f_pill = sans_demi(24 * 2)
    pill_txt = f"ACT {roman}"
    pb = d.textbbox((0, 0), pill_txt, font=f_pill)
    pw, ph = pb[2] - pb[0], pb[3] - pb[1]
    px0 = cx - (pw + 56 * 2) // 2
    py0 = 335 * 2
    d.rounded_rectangle([px0, py0, px0 + pw + 56 * 2, py0 + ph + 24 * 2], radius=24 * 2,
                        fill=pill_fill(accent, 0.20), outline=(*accent, 235), width=3)
    d.text((px0 + 28 * 2, py0 + 10 * 2), pill_txt, font=f_pill, fill=(*accent, 255))

    # Main Act Title
    f_t = serif_bold(76 * 2)
    tb = d.textbbox((0, 0), title, font=f_t)
    d.text((cx - (tb[2] - tb[0]) // 2, 425 * 2), title, font=f_t, fill=(248, 250, 252, 255))

    # Subtitle
    f_s = serif_ital(34 * 2)
    sb = d.textbbox((0, 0), subtitle, font=f_s)
    d.text((cx - (sb[2] - sb[0]) // 2, 535 * 2), subtitle, font=f_s, fill=(203, 213, 225, 255))

    # Accent bar
    d.rounded_rectangle([cx - 70 * 2, 610 * 2, cx + 70 * 2, 616 * 2], radius=3 * 2, fill=(*accent, 235))

    # Detail line
    f_d = sans_reg(25 * 2)
    db = d.textbbox((0, 0), detail, font=f_d)
    d.text((cx - (db[2] - db[0]) // 2, 650 * 2), detail, font=f_d, fill=(148, 163, 184, 255))

    img.convert("RGB").resize((W, H), Image.LANCZOS).save(out_path)


def make_outro_card(out_path: str):
    """Supersampled 2x -> 1920x1080 Outro Card."""
    sw, sh = W * 2, H * 2
    img = draw_blueprint_background(sw, sh, accent=(240, 190, 94))
    d = ImageDraw.Draw(img)

    cx = sw // 2
    # Emblem centered softly at top
    draw_geometric_emblem(d, cx, 265 * 2, 130 * 2)

    # Headline
    f_h = serif_bold(72 * 2)
    t1 = "Chapters I & II — Complete"
    b1 = d.textbbox((0, 0), t1, font=f_h)
    d.text((cx - (b1[2] - b1[0]) // 2, 445 * 2), t1, font=f_h, fill=(248, 250, 252, 255))

    # Subtitle
    f_s = serif_ital(30 * 2)
    t2 = "Nathan Altshiller-Court  ·  College Geometry (2nd Ed., Dover)"
    b2 = d.textbbox((0, 0), t2, font=f_s)
    d.text((cx - (b2[2] - b2[0]) // 2, 540 * 2), t2, font=f_s, fill=(203, 213, 225, 255))

    # 4 metric cards
    cards = [
        ("187", "Chapter I Sketches", (86, 194, 246)),
        ("64", "Chapter II Sketches", (79, 216, 164)),
        ("7", "Custom GSP Tools", (240, 190, 94)),
        ("253", "Sketches & Videos", (244, 140, 102)),
    ]
    cw, ch, gap = 330 * 2, 148 * 2, 34 * 2
    total_w = len(cards) * cw + (len(cards) - 1) * gap
    x0 = cx - total_w // 2
    y0 = 625 * 2
    for i, (num, lbl, col) in enumerate(cards):
        rx = x0 + i * (cw + gap)
        d.rounded_rectangle([rx, y0, rx + cw, y0 + ch], radius=16 * 2,
                            fill=(15, 24, 46, 225), outline=(*col, 145), width=3)
        fn = sans_bold(52 * 2)
        nb = d.textbbox((0, 0), num, font=fn)
        d.text((rx + (cw - (nb[2] - nb[0])) // 2, y0 + 20 * 2), num, font=fn, fill=(*col, 255))
        fl = sans_reg(22 * 2)
        lb = d.textbbox((0, 0), lbl, font=fl)
        d.text((rx + (cw - (lb[2] - lb[0])) // 2, y0 + 92 * 2), lbl, font=fl, fill=(203, 213, 225, 255))

    # GitHub URL pill
    gh = "github.com/ashvin-swaminathan/college-geometry-gsp"
    f_gh = sans_demi(27 * 2)
    gb = d.textbbox((0, 0), gh, font=f_gh)
    gw, ghh = gb[2] - gb[0], gb[3] - gb[1]
    gx0 = cx - (gw + 70 * 2) // 2
    gy0 = 832 * 2
    d.rounded_rectangle([gx0, gy0, gx0 + gw + 70 * 2, gy0 + ghh + 30 * 2], radius=30 * 2,
                        fill=pill_fill((240, 190, 94), 0.18), outline=(240, 190, 94, 235), width=3)
    d.text((gx0 + 35 * 2, gy0 + 13 * 2), gh, font=f_gh, fill=(248, 224, 160, 255))

    # Footer
    ft = "All .gsp sketches, custom tools, proof guides & full recordings open-sourced."
    f_ft = sans_reg(22 * 2)
    fb = d.textbbox((0, 0), ft, font=f_ft)
    d.text((cx - (fb[2] - fb[0]) // 2, 938 * 2), ft, font=f_ft, fill=(148, 163, 184, 255))

    img.convert("RGB").resize((W, H), Image.LANCZOS).save(out_path)


@dataclass
class ClipSpec:
    idx: int
    act: int
    act_tag: str
    ref: str
    title: str
    problem: str
    method: str
    video_rel: str
    start_t: float
    drag_t: Optional[float]   # None means construction-only (e.g. tools library)
    end_t: float
    build_speed: float
    drag_speed: float = 1.0


CLIPS: List[ClipSpec] = [
    # ACT I: Custom Tools & The Euler Line
    ClipSpec(
        idx=1, act=1, act_tag="ACT I  ·  CUSTOM TOOLS",
        ref="CollegeGeometryTools.gsp  ·  7 Reusable Tools",
        title="Forging the Custom Tool Library",
        problem="Construct 7 reusable Euclidean & Olympiad macro-tools inside Sketchpad's Custom Tool palette.",
        method="Perp Bisector, Circumcircle, Incircle, Orthocenter, Nine-Point Circle, Tangents from a Point, and Inverse Point.",
        video_rel="videos/00_custom_tools_library.mp4",
        start_t=0.5, drag_t=None, end_t=261.0, build_speed=28.0,
    ),
    ClipSpec(
        idx=2, act=1, act_tag="ACT I  ·  CUSTOM TOOLS",
        ref="Chapter I  ·  Showcase Construction",
        title="The Euler Line & Nine-Point Circle",
        problem="Given any triangle ABC, construct its circumcenter O, centroid G, orthocenter H, and nine-point circle.",
        method="Invoke our Circumcircle, Orthocenter, and Nine-Point Circle tools — O, N, G, and H stay collinear under live dragging.",
        video_rel="videos/ch01_00_euler_line_custom_tools.mp4",
        start_t=0.5, drag_t=40.5, end_t=45.8, build_speed=6.0, drag_speed=1.0,
    ),

    # ACT II: Chapter I — Geometric Constructions & Loci
    ClipSpec(
        idx=3, act=2, act_tag="ACT II  ·  CHAPTER I  ·  §3",
        ref="Chapter I, Section A  ·  Basic Construction 9",
        title="Common Tangents to Two Circles",
        problem="Construct all four common tangents (two external, two internal) to two disjoint given circles.",
        method="Reduce to tangents from one center to auxiliary circles of radii |R - r| and R + r, then translate parallel.",
        video_rel="videos/ch01_secA_bc09_common_tangents.mp4",
        start_t=0.5, drag_t=101.2, end_t=105.0, build_speed=14.0, drag_speed=1.0,
    ),
    ClipSpec(
        idx=4, act=2, act_tag="ACT II  ·  CHAPTER I  ·  §10",
        ref="Chapter I, Section B  ·  p. 10, Ex. 6",
        title="Circle Bisecting a Given Circle",
        problem="Construct a circle with a given radius r passing through a given point A that bisects a given circle (O).",
        method="Find the circle's center at distance r from A and distance sqrt(r^2 - R^2) from O so the common chord is a diameter of (O).",
        video_rel="videos/ch01_secB_ex06_bisecting_circle.mp4",
        start_t=0.5, drag_t=40.5, end_t=45.6, build_speed=6.0, drag_speed=1.0,
    ),
    ClipSpec(
        idx=5, act=2, act_tag="ACT II  ·  CHAPTER I  ·  §10",
        ref="Chapter I, Section B  ·  p. 11, Ex. 14",
        title="Triangle from Altitude & Two Circumradii",
        problem="Construct triangle ABC given altitude AD = h and the circumradii R1, R2 of sub-triangles ABD and ACD.",
        method="Since the circumcenters lie on the perpendicular bisector of AD at distances R1 and R2 from A, both circles determine B and C.",
        video_rel="videos/ch01_secB_ex14_altitude_two_circumradii.mp4",
        start_t=0.5, drag_t=117.5, end_t=121.4, build_speed=16.0, drag_speed=1.0,
    ),

    # ACT III: Chapter I Review — Olympiad Propositions & Envelopes
    ClipSpec(
        idx=6, act=3, act_tag="ACT III  ·  OLYMPIAD REVIEW",
        ref="Chapter I Review  ·  p. 22, Ex. 29",
        title="Van Schooten's Equilateral Theorem",
        problem="For any point M on arc BC of the circumcircle of equilateral triangle ABC, prove that MA = MB + MC.",
        method="Cut MD = MB along MA; inscribed angles force triangle MBD to be equilateral, making triangles ABD and CBM congruent.",
        video_rel="videos/ch01_rev_ex29_van_schooten.mp4",
        start_t=0.5, drag_t=86.5, end_t=91.3, build_speed=12.0, drag_speed=1.0,
    ),
    ClipSpec(
        idx=7, act=3, act_tag="ACT III  ·  OLYMPIAD REVIEW",
        ref="Chapter I Review  ·  p. 24, Ex. 47",
        title="Five Concyclic Points B, C, P, Q, O",
        problem="Secants from O through B and C meet circles (OAB) and (OAC) again at P and Q. Prove B, C, P, Q, O are concyclic.",
        method="Angle chasing through both circumcircles yields supplementary opposite angles; live dragging keeps all five on one circle.",
        video_rel="videos/ch01_rev_ex47_concyclic_BCPQO.mp4",
        start_t=0.5, drag_t=63.5, end_t=68.1, build_speed=9.0, drag_speed=1.0,
    ),
    ClipSpec(
        idx=8, act=3, act_tag="ACT III  ·  OLYMPIAD LOCUS",
        ref="Chapter I Review  ·  p. 25, Ex. 59",
        title="Olympiad Secant-Chord Locus",
        problem="Variable secants from fixed point P intersect circle (O); trace the dynamic locus of the induced intersection points.",
        method="Angle and harmonic constraints lock the moving point onto a fixed circle — verified live by sweeping the secant.",
        video_rel="videos/ch01_rev_ex59_olympiad_locus.mp4",
        start_t=0.5, drag_t=76.5, end_t=85.3, build_speed=11.0, drag_speed=1.2,
    ),
    ClipSpec(
        idx=9, act=3, act_tag="ACT III  ·  OLYMPIAD ENVELOPE",
        ref="Chapter I Review  ·  p. 26, Ex. 66",
        title="Fixed-Point Tangent Envelope",
        problem="Variable perpendicular chords through a fixed point define chord DE; discover the invariant envelope of line DE.",
        method="As the secant rotates, chord DE remains continuously tangent to a fixed inner circle — traced dynamically in real time.",
        video_rel="videos/ch01_rev_ex66_chord_DE_fixed_point.mp4",
        start_t=0.5, drag_t=99.5, end_t=103.6, build_speed=13.0, drag_speed=1.0,
    ),

    # ACT IV: Chapter II — Similitude & Homothecy
    ClipSpec(
        idx=10, act=4, act_tag="ACT IV  ·  CHAPTER II  ·  §31",
        ref="Chapter II, §31  ·  p. 35, Ex. 6",
        title="Triangle from Side Ratio & Circumradius",
        problem="Construct triangle ABC given side ratio a : b, angle C, and circumradius R using the Method of Similitude.",
        method="Construct an auxiliary triangle A'B'C' with ratio a : b and angle C, then scale homothetically to match circumradius R.",
        video_rel="videos/ch02_s31_ex06_triangle_ratio_R.mp4",
        start_t=0.5, drag_t=156.2, end_t=159.6, build_speed=20.0, drag_speed=1.0,
    ),
    ClipSpec(
        idx=11, act=4, act_tag="ACT IV  ·  CHAPTER II  ·  §46",
        ref="Chapter II, §46  ·  p. 43, Ex. 3",
        title="Inscribed Square via Homothecy",
        problem="Inscribe a square inside an arbitrary triangle ABC with one side lying along base BC and two vertices on AB, AC.",
        method="Build any trial square resting on BC with one vertex on AB; the ray from B through its fourth vertex hits AC at the true corner.",
        video_rel="videos/ch02_s46_ex03_inscribed_square_homothecy.mp4",
        start_t=0.5, drag_t=175.3, end_t=179.1, build_speed=22.0, drag_speed=1.0,
    ),
    ClipSpec(
        idx=12, act=4, act_tag="ACT IV  ·  CHAPTER II  ·  §53",
        ref="Chapter II, §53  ·  p. 48, Ex. 7",
        title="Similar Triangle on Three Circles",
        problem="Construct a triangle directly similar to a given triangle with its vertices lying on three given circles (O1), (O2), (O3).",
        method="From a vertex on (O1), apply spiral similarity (rotation + homothecy) to (O2) to intersect (O3), locating all three vertices.",
        video_rel="videos/ch02_s53_ex07_sim_tri_three_circles.mp4",
        start_t=0.5, drag_t=83.2, end_t=87.0, build_speed=11.0, drag_speed=1.0,
    ),
    ClipSpec(
        idx=13, act=4, act_tag="ACT IV  ·  CHAPTER II  ·  SUPP",
        ref="Chapter II Supplementary  ·  p. 53, Ex. 2",
        title="Four Circumcenters Forming a Rhombus",
        problem="Given intersecting circles, prove that the circumcenters of the four induced triangles form a perfect rhombus.",
        method="Invoke our Circumcircle tool four times; perpendicularity and equal radii lock all four sides equal under continuous dragging.",
        video_rel="videos/ch02_supp_ex02_rhombus_circumcenters.mp4",
        start_t=0.5, drag_t=142.2, end_t=146.0, build_speed=18.0, drag_speed=1.0,
    ),
]


def make_clip_overlay(clip: ClipSpec, phase: str, speed_val: float, progress_frac: float, out_path: str):
    """
    Create a 1920x1080 RGBA overlay PNG with:
      - Deep architectural blueprint background
      - Transparent rounded-rectangle aperture at (VP_X, VP_Y, VP_W, VP_H) for the live GSP video
      - Crisp outer bezel & soft glow around the aperture
      - Clean right-hand editorial math sidebar
      - Bottom timeline progress bar
    """
    accent = ACT_COLORS[clip.act]
    bg = draw_blueprint_background(W, H, accent=accent)

    # Cut out rounded-rectangle aperture cleanly with 4x supersampled mask for silky anti-aliased corners
    mask_hi = Image.new("L", (W * 2, H * 2), 255)
    md = ImageDraw.Draw(mask_hi)
    md.rounded_rectangle(
        [VP_X * 2, VP_Y * 2, (VP_X + VP_W) * 2, (VP_Y + VP_H) * 2],
        radius=VP_RADIUS * 2,
        fill=0,
    )
    mask = mask_hi.resize((W, H), Image.LANCZOS)

    # Soft dark drop-shadow behind the viewport frame (drawn onto background BEFORE punching alpha)
    shadow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    sd = ImageDraw.Draw(shadow)
    sd.rounded_rectangle(
        [VP_X - 4, VP_Y + 6, VP_X + VP_W + 4, VP_Y + VP_H + 14],
        radius=VP_RADIUS + 4,
        fill=(0, 0, 0, 175),
    )
    shadow = shadow.filter(ImageFilter.GaussianBlur(radius=16))
    bg = Image.alpha_composite(bg, shadow)

    # Punch transparent hole into bg
    bg_arr = np.array(bg)
    mask_arr = np.array(mask)
    bg_arr[:, :, 3] = np.minimum(bg_arr[:, :, 3], mask_arr)
    frame = Image.fromarray(bg_arr, mode="RGBA")

    # Draw crisp 2px rounded bezel around viewport (using a 2x overlay for anti-aliasing)
    bezel_hi = Image.new("RGBA", (W * 2, H * 2), (0, 0, 0, 0))
    bd = ImageDraw.Draw(bezel_hi)
    bezel_col = (52, 211, 153, 215) if phase == "drag" else (*accent, 145)
    bd.rounded_rectangle(
        [VP_X * 2 - 2, VP_Y * 2 - 2, (VP_X + VP_W) * 2 + 2, (VP_Y + VP_H) * 2 + 2],
        radius=VP_RADIUS * 2 + 2,
        outline=bezel_col,
        width=4,
    )
    frame = Image.alpha_composite(frame, bezel_hi.resize((W, H), Image.LANCZOS))

    # Draw Right Editorial Sidebar
    d = ImageDraw.Draw(frame)
    sx = 1332
    sw = 544

    # 1. Top row: Act badge pill + Clip index counter
    f_badge = sans_demi(16)
    bb = d.textbbox((0, 0), clip.act_tag, font=f_badge)
    bw, bh = bb[2] - bb[0], bb[3] - bb[1]
    d.rounded_rectangle([sx, 64, sx + bw + 28, 64 + bh + 16], radius=16,
                        fill=pill_fill(accent, 0.20), outline=(*accent, 215), width=1)
    d.text((sx + 14, 64 + 7), clip.act_tag, font=f_badge, fill=(*accent, 255))

    cnt_txt = f"{clip.idx:02d} / {len(CLIPS):02d}"
    f_cnt = sans_demi(18)
    cb = d.textbbox((0, 0), cnt_txt, font=f_cnt)
    d.text((sx + sw - (cb[2] - cb[0]), 69), cnt_txt, font=f_cnt, fill=(148, 163, 184, 255))

    # 2. Textbook citation
    d.text((sx, 118), clip.ref, font=sans_med(18), fill=(156, 174, 204, 255))

    # 3. Problem Title (Georgia Bold)
    f_title = serif_bold(35)
    title_lines = wrap_text(d, clip.title, f_title, sw)
    ty = 152
    for line in title_lines[:3]:
        d.text((sx, ty), line, font=f_title, fill=(248, 250, 252, 255))
        ty += 44

    # Accent hairline rule
    ty += 10
    d.rounded_rectangle([sx, ty, sx + 74, ty + 4], radius=2, fill=(*accent, 240))
    ty += 26

    # 4. Card 1: THE PROBLEM
    f_lbl = sans_demi(14)
    f_body = sans_reg(20)
    prob_lines = wrap_text(d, clip.problem, f_body, sw - 44)
    c1_h = 46 + len(prob_lines) * 28 + 16
    d.rounded_rectangle([sx, ty, sx + sw, ty + c1_h], radius=14,
                        fill=(14, 23, 44, 220), outline=(36, 54, 94, 210), width=1)
    d.text((sx + 22, ty + 16), "THE PROBLEM", font=f_lbl, fill=(*accent, 255))
    py = ty + 42
    for line in prob_lines:
        d.text((sx + 22, py), line, font=f_body, fill=(226, 232, 240, 255))
        py += 28

    ty += c1_h + 18

    # 5. Card 2: SYNTHETIC METHOD
    meth_lines = wrap_text(d, clip.method, f_body, sw - 44)
    c2_h = 46 + len(meth_lines) * 28 + 16
    d.rounded_rectangle([sx, ty, sx + sw, ty + c2_h], radius=14,
                        fill=(14, 23, 44, 220), outline=(36, 54, 94, 210), width=1)
    d.text((sx + 22, ty + 16), "SYNTHETIC METHOD", font=f_lbl, fill=(240, 190, 94, 255))
    py = ty + 42
    for line in meth_lines:
        d.text((sx + 22, py), line, font=f_body, fill=(203, 213, 225, 255))
        py += 28

    # 6. Dynamic Live Phase Pill (fixed cleanly near bottom of sidebar)
    pill_y = 856
    pill_h = 68
    if phase == "drag":
        p_bg = (9, 44, 36, 240)
        p_bd = (52, 211, 153, 235)
        dot_c = (52, 211, 153, 255)
        main_txt = "LIVE DRAG VERIFICATION"
        sub_txt = "Invariants hold dynamically"
        spd_txt = f"{speed_val:.1f}x REAL-TIME"
        spd_c = (110, 231, 183, 255)
    else:
        p_bg = (13, 32, 58, 240)
        p_bd = (56, 189, 248, 215)
        dot_c = (56, 189, 248, 255)
        main_txt = "LIVE GSP CONSTRUCTION"
        sub_txt = "Pure GUI straightedge & compass"
        spd_txt = f"{int(round(speed_val))}x SPEED"
        spd_c = (125, 211, 252, 255)

    d.rounded_rectangle([sx, pill_y, sx + sw, pill_y + pill_h], radius=14, fill=p_bg, outline=p_bd, width=2)
    # Indicator dot
    d.ellipse([sx + 20, pill_y + 25, sx + 36, pill_y + 41], fill=dot_c)
    d.text((sx + 50, pill_y + 13), main_txt, font=sans_bold(17), fill=(248, 250, 252, 255))
    d.text((sx + 50, pill_y + 37), sub_txt, font=sans_reg(15), fill=(168, 190, 218, 255))

    # Right speed badge inside pill
    f_spd = sans_bold(15)
    sb = d.textbbox((0, 0), spd_txt, font=f_spd)
    sw_t = sb[2] - sb[0]
    spd_bg = (14, 58, 48, 255) if phase == "drag" else (18, 44, 78, 255)
    d.rounded_rectangle([sx + sw - sw_t - 34, pill_y + 18, sx + sw - 14, pill_y + 50], radius=10,
                        fill=spd_bg, outline=p_bd, width=1)
    d.text((sx + sw - sw_t - 24, pill_y + 24), spd_txt, font=f_spd, fill=spd_c)

    # 7. Subtle software credit line under pill
    d.text((sx + 4, 944), "The Geometer's Sketchpad 5.11  ·  Nathan Altshiller-Court",
           font=sans_reg(16), fill=(110, 128, 160, 255))

    # 8. Bottom Reel Timeline Bar (y = 1020..1060)
    bar_x0, bar_x1, bar_y = 44, 1876, 1026
    bar_w = bar_x1 - bar_x0
    d.rounded_rectangle([bar_x0, bar_y, bar_x1, bar_y + 5], radius=3, fill=(30, 44, 78, 220))
    fill_w = max(12, int(bar_w * progress_frac))
    d.rounded_rectangle([bar_x0, bar_y, bar_x0 + fill_w, bar_y + 5], radius=3, fill=(*accent, 240))
    # Glowing head dot
    hx = bar_x0 + fill_w
    d.ellipse([hx - 6, bar_y - 4, hx + 6, bar_y + 8], fill=(248, 250, 252, 255), outline=(*accent, 255), width=2)

    # Chapter labels beneath timeline
    labels = [
        (0.00, "I. CUSTOM TOOLS", 1),
        (0.18, "II. CH. I CONSTRUCTIONS", 2),
        (0.42, "III. OLYMPIAD LOCI & ENVELOPES", 3),
        (0.70, "IV. CH. II SIMILITUDE & HOMOTHECY", 4),
        (0.93, "FINALE", 5),
    ]
    f_tl = sans_demi(13)
    for frac, txt, act_i in labels:
        lx = bar_x0 + int(bar_w * frac)
        col = (*ACT_COLORS[act_i], 255) if act_i == clip.act else (108, 126, 158, 220)
        d.text((lx, bar_y + 14), txt, font=f_tl, fill=col)

    frame.save(out_path)


def build_finale_mosaic(out_mp4: str, dur: float = 11.5):
    """
    Build a smooth 1080p scrolling gallery of 60 crisp cropped QA screenshots from scratch/qa/,
    overlaid with a frosted glass centerpiece summary banner.
    """
    qa_paths = sorted(glob.glob(os.path.join(ROOT, "scratch", "qa", "*.png")))
    # Pick 60 evenly distributed screenshots spanning all of Chapter I & Chapter II!
    if len(qa_paths) > 60:
        idxs = np.linspace(0, len(qa_paths) - 1, 60, dtype=int)
        chosen = [qa_paths[i] for i in idxs]
    else:
        chosen = (qa_paths * 3)[:60]

    cols = 6
    rows = 10
    gap = 12
    tile_w = (W - gap * (cols + 1)) // cols  # ~306 px
    tile_h = int(tile_w * 0.75)              # ~229 px (4:3)
    wall_h = rows * (tile_h + gap) + gap

    wall = Image.new("RGB", (W, wall_h), (8, 13, 27))
    for i, p in enumerate(chosen):
        r, c = divmod(i, cols)
        try:
            im = Image.open(p).convert("RGB")
            iw, ih = im.size
            # Crop cleanly to white GSP canvas interior (skipping menu bar & left toolbox)
            im = im.crop((int(iw * 0.065), int(ih * 0.075), int(iw * 0.965), int(ih * 0.945)))
            im = im.resize((tile_w, tile_h), Image.LANCZOS)
            # Subtle rounded mask on tile
            tx = gap + c * (tile_w + gap)
            ty = gap + r * (tile_h + gap)
            wall.paste(im, (tx, ty))
        except Exception as e:
            print(f"Warn skipping QA tile {p}: {e}")

    wall_path = os.path.join(WORK, "finale_wall.png")
    wall.save(wall_path)

    # Create translucent centerpiece overlay card (1920x1080 RGBA)
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    # Subtle radial vignette so the center card pops cleanly over the bright white tiles
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    nx = (xx - W * 0.5) / (W * 0.52)
    ny = (yy - H * 0.5) / (H * 0.52)
    vig = np.clip(0.32 + 0.42 * (nx * nx + ny * ny), 0.30, 0.78)
    vig_arr = np.zeros((H, W, 4), dtype=np.uint8)
    vig_arr[:, :, 0] = 6
    vig_arr[:, :, 1] = 10
    vig_arr[:, :, 2] = 22
    vig_arr[:, :, 3] = (vig * 255).astype(np.uint8)
    ov = Image.fromarray(vig_arr, mode="RGBA")

    d = ImageDraw.Draw(ov)
    cw, ch = 1120, 320
    cx0, cy0 = (W - cw) // 2, (H - ch) // 2
    d.rounded_rectangle([cx0, cy0, cx0 + cw, cy0 + ch], radius=24,
                        fill=(9, 16, 34, 232), outline=(240, 190, 94, 210), width=2)

    f_top = sans_demi(19)
    t_top = "EVERY EXERCISE IN CHAPTERS I & II  ·  CONSTRUCTED & VERIFIED"
    tb = d.textbbox((0, 0), t_top, font=f_top)
    d.text((W // 2 - (tb[2] - tb[0]) // 2, cy0 + 38), t_top, font=f_top, fill=(240, 190, 94, 255))

    f_big = serif_bold(64)
    t_big = "251 Dynamic Constructions"
    bb = d.textbbox((0, 0), t_big, font=f_big)
    d.text((W // 2 - (bb[2] - bb[0]) // 2, cy0 + 86), t_big, font=f_big, fill=(248, 250, 252, 255))

    f_sub = serif_ital(28)
    t_sub = "Plus 7 Reusable Custom Tools — Every Sketch Live-Drag Verified in GSP 5.11"
    sb = d.textbbox((0, 0), t_sub, font=f_sub)
    d.text((W // 2 - (sb[2] - sb[0]) // 2, cy0 + 178), t_sub, font=f_sub, fill=(203, 213, 225, 255))

    f_meta = sans_med(20)
    t_meta = "187 Chapter I   ·   64 Chapter II   ·   253 .gsp Sketches   ·   253 Recorded Videos"
    mb = d.textbbox((0, 0), t_meta, font=f_meta)
    d.text((W // 2 - (mb[2] - mb[0]) // 2, cy0 + 246), t_meta, font=f_meta, fill=(134, 200, 245, 255))

    ov_path = os.path.join(WORK, "finale_overlay.png")
    ov.save(ov_path)

    # Smoothly scroll the wall from y=0 to y=wall_h-H over `dur` seconds using ffmpeg crop expression!
    max_y = max(0, wall_h - H)
    fc = (
        f"[0:v]crop={W}:{H}:0:'min({max_y},({max_y})*t/{dur:.3f})',format=rgba[bg];"
        f"[bg][1:v]overlay=0:0,format=yuv420p[v]"
    )
    cmd = [
        "ffmpeg", "-y", "-v", "error",
        "-loop", "1", "-t", f"{dur:.3f}", "-framerate", str(FPS), "-i", wall_path,
        "-loop", "1", "-t", f"{dur:.3f}", "-framerate", str(FPS), "-i", ov_path,
        "-filter_complex", fc, "-map", "[v]",
        "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p",
        out_mp4,
    ]
    subprocess.run(cmd, check=True)


def make_still_segment(img_path: str, out_mp4: str, dur: float, zoom: bool = False):
    """Encode a 1920x1080 card PNG into a smooth 30fps video segment (with optional subtle Ken Burns zoom)."""
    n_frames = int(round(dur * FPS))
    if zoom:
        # Gentle 1.00 -> 1.032 zoom centered smoothly
        vf = (
            f"scale=3840:2160,"
            f"zoompan=z='1+0.032*on/{n_frames}':d={n_frames}:x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':s={W}x{H}:fps={FPS},"
            f"format=yuv420p"
        )
        cmd = [
            "ffmpeg", "-y", "-v", "error",
            "-i", img_path,
            "-vf", vf,
            "-t", f"{dur:.3f}",
            "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p",
            out_mp4,
        ]
    else:
        cmd = [
            "ffmpeg", "-y", "-v", "error",
            "-loop", "1", "-t", f"{dur:.3f}", "-framerate", str(FPS), "-i", img_path,
            "-vf", f"scale={W}:{H},format=yuv420p",
            "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p",
            out_mp4,
        ]
    subprocess.run(cmd, check=True)


def get_video_dims(path: str) -> Tuple[int, int]:
    d = json.loads(subprocess.check_output(
        ["ffprobe", "-v", "quiet", "-print_format", "json", "-show_streams", path]
    ))
    st = [s for s in d["streams"] if s["codec_type"] == "video"][0]
    return int(st["width"]), int(st["height"])


def render_clip_segment(clip: ClipSpec, progress_start: float, progress_end: float, out_mp4: str) -> float:
    """
    Render a single showcase clip segment:
      - Phase 1 (Construction): start_t -> (drag_t or end_t) sped up by build_speed
      - Phase 2 (Live Drag, if drag_t is set): drag_t -> end_t at drag_speed (typically 1.0x)
    Both phases share the exact same framed viewport, with the sidebar status pill switching cleanly
    from 'LIVE GSP CONSTRUCTION' to 'LIVE DRAG VERIFICATION' the instant live dragging starts!
    """
    src = os.path.join(ROOT, clip.video_rel)
    sw, sh = get_video_dims(src)
    crop_w = int(round(sw * 0.974))
    crop_h = int(round(sh * 0.966))
    # Make even
    crop_w -= crop_w % 2
    crop_h -= crop_h % 2

    parts = []
    if clip.drag_t is not None:
        p1_end = clip.drag_t
        mid_prog = progress_start + (progress_end - progress_start) * 0.65
        ov1 = os.path.join(WORK, f"ov_{clip.idx:02d}_build.png")
        ov2 = os.path.join(WORK, f"ov_{clip.idx:02d}_drag.png")
        make_clip_overlay(clip, "build", clip.build_speed, progress_start, ov1)
        make_clip_overlay(clip, "drag", clip.drag_speed, mid_prog, ov2)

        p1_mp4 = os.path.join(WORK, f"part_{clip.idx:02d}_build.mp4")
        p2_mp4 = os.path.join(WORK, f"part_{clip.idx:02d}_drag.mp4")

        for (t0, t1, spd, ov, dst) in [
            (clip.start_t, p1_end, clip.build_speed, ov1, p1_mp4),
            (clip.drag_t, clip.end_t, clip.drag_speed, ov2, p2_mp4),
        ]:
            src_dur = max(0.2, t1 - t0)
            fc = (
                f"[0:v]trim=start={t0:.3f}:end={t1:.3f},setpts=(PTS-STARTPTS)/{spd:.4f},"
                f"crop={crop_w}:{crop_h}:0:0,scale={VP_W}:{VP_H}:flags=lanczos,fps={FPS}[vp];"
                f"color=c=#080D1B:s={W}x{H}:r={FPS}[base];"
                f"[base][vp]overlay={VP_X}:{VP_Y}:shortest=1[comp];"
                f"[comp][1:v]overlay=0:0:shortest=1,format=yuv420p[v]"
            )
            cmd = [
                "ffmpeg", "-y", "-v", "error",
                "-i", src,
                "-loop", "1", "-framerate", str(FPS), "-i", ov,
                "-filter_complex", fc, "-map", "[v]",
                "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p",
                dst,
            ]
            subprocess.run(cmd, check=True)
            parts.append(dst)

        # Concatenate Phase 1 + Phase 2 seamlessly (exact matching codec/fps/res)
        concat_txt = os.path.join(WORK, f"concat_{clip.idx:02d}.txt")
        with open(concat_txt, "w") as f:
            for p in parts:
                f.write(f"file '{p}'\n")
        subprocess.run([
            "ffmpeg", "-y", "-v", "error",
            "-f", "concat", "-safe", "0", "-i", concat_txt,
            "-c", "copy", out_mp4,
        ], check=True)
    else:
        ov1 = os.path.join(WORK, f"ov_{clip.idx:02d}_build.png")
        make_clip_overlay(clip, "build", clip.build_speed, progress_start, ov1)
        fc = (
            f"[0:v]trim=start={clip.start_t:.3f}:end={clip.end_t:.3f},setpts=(PTS-STARTPTS)/{clip.build_speed:.4f},"
            f"crop={crop_w}:{crop_h}:0:0,scale={VP_W}:{VP_H}:flags=lanczos,fps={FPS}[vp];"
            f"color=c=#080D1B:s={W}x{H}:r={FPS}[base];"
            f"[base][vp]overlay={VP_X}:{VP_Y}:shortest=1[comp];"
            f"[comp][1:v]overlay=0:0:shortest=1,format=yuv420p[v]"
        )
        cmd = [
            "ffmpeg", "-y", "-v", "error",
            "-i", src,
            "-loop", "1", "-framerate", str(FPS), "-i", ov1,
            "-filter_complex", fc, "-map", "[v]",
            "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p",
            out_mp4,
        ]
        subprocess.run(cmd, check=True)

    d = json.loads(subprocess.check_output(["ffprobe", "-v", "quiet", "-print_format", "json", "-show_format", out_mp4]))
    return float(d["format"]["duration"])


def make_youtube_thumbnail(out_path: str):
    """Render a crisp 1280x720 YouTube Thumbnail PNG (supersampled 2x -> 1280x720)."""
    tw, th = 1280 * 2, 720 * 2
    img = draw_blueprint_background(tw, th, accent=(240, 190, 94))
    d = ImageDraw.Draw(img)

    # Pick 3 iconic QA sketches (back-top, back-bottom, hero-front!)
    qa_candidates = [
        os.path.join(ROOT, "scratch", "qa", "ch02_s46_ex03.png"),
        os.path.join(ROOT, "scratch", "qa", "ch02_supp_ex02.png"),
        os.path.join(ROOT, "scratch", "qa", "ch01_rev_ex66.png"),
    ]
    all_qa = sorted(glob.glob(os.path.join(ROOT, "scratch", "qa", "*.png")))
    chosen = []
    for cand in qa_candidates:
        if os.path.exists(cand):
            chosen.append(cand)
    # Fallback search by partial name if exact filename differs
    for kw in ["ex66", "s46_03", "euler", "ex06", "s53_07", "supp_02"]:
        if len(chosen) >= 3:
            break
        for p in all_qa:
            if kw in os.path.basename(p) and p not in chosen:
                chosen.append(p)
                break
    while len(chosen) < 3 and all_qa:
        chosen.append(all_qa[len(chosen) * 40 % len(all_qa)])

    # Paste 3 crisp overlapping sketch cards on right half
    placements = [
        (1340, 96, 1080, 760, -2.5, (86, 194, 246)),
        (1460, 520, 1020, 720, 3.0, (79, 216, 164)),
        (1240, 290, 1140, 810, 0.0, (240, 190, 94)),
    ]
    for path, (px, py, cw, ch, rot, border_col) in zip(chosen[:3], placements):
        im = Image.open(path).convert("RGB")
        iw, ih = im.size
        im = im.crop((int(iw * 0.08), int(ih * 0.08), int(iw * 0.95), int(ih * 0.93)))
        im = im.resize((cw, ch), Image.LANCZOS).convert("RGBA")

        # Frame card with rounded border + shadow
        card = Image.new("RGBA", (cw + 40, ch + 40), (0, 0, 0, 0))
        cd = ImageDraw.Draw(card)
        cd.rounded_rectangle([14, 20, cw + 26, ch + 32], radius=24, fill=(0, 0, 0, 170))
        card = card.filter(ImageFilter.GaussianBlur(radius=14))

        # Round mask for sketch
        rmask = Image.new("L", (cw, ch), 0)
        ImageDraw.Draw(rmask).rounded_rectangle([0, 0, cw, ch], radius=20, fill=255)
        card.paste(im, (20, 16), rmask)
        ImageDraw.Draw(card).rounded_rectangle([20, 16, cw + 20, ch + 16], radius=20, outline=(*border_col, 245), width=6)

        if abs(rot) > 0.01:
            card = card.rotate(rot, resample=Image.BICUBIC, expand=True)
        img.alpha_composite(card, (px, py))

    # Left typography column (high contrast, ultra-readable at YouTube thumbnail size!)
    d = ImageDraw.Draw(img)
    lx = 110
    # Top badge (crisp dark-gold pill fill for maximum contrast)
    f_b = sans_bold(36)
    btxt = "GEOMETER'S SKETCHPAD 5.11"
    bb = d.textbbox((0, 0), btxt, font=f_b)
    d.rounded_rectangle([lx, 120, lx + (bb[2] - bb[0]) + 56, 120 + (bb[3] - bb[1]) + 32], radius=26,
                        fill=pill_fill((240, 190, 94), 0.22), outline=(240, 190, 94, 240), width=4)
    d.text((lx + 28, 134), btxt, font=f_b, fill=(248, 222, 145, 255))

    # Huge punchy title
    d.text((lx, 240), "251 Live", font=serif_bold(172), fill=(248, 250, 252, 255))
    d.text((lx, 425), "Geometry", font=serif_bold(172), fill=(240, 190, 94, 255))
    d.text((lx, 610), "Proofs", font=serif_bold(172), fill=(248, 250, 252, 255))

    # Accent divider
    d.rounded_rectangle([lx, 835, lx + 210, 847], radius=6, fill=(86, 194, 246, 240))

    # Subtitle
    d.text((lx, 888), "Altshiller-Court's College Geometry", font=sans_demi(52), fill=(226, 232, 240, 255))
    d.text((lx, 962), "Chapters I & II  ·  7 Custom Tools  ·  100% Live Dragged",
           font=sans_reg(38), fill=(148, 178, 220, 255))

    # Bottom glowing pill
    f_p = sans_bold(36)
    ptxt = "ALL 253 SKETCHES OPEN-SOURCED"
    pb = d.textbbox((0, 0), ptxt, font=f_p)
    d.rounded_rectangle([lx, 1100, lx + (pb[2] - pb[0]) + 56, 1100 + (pb[3] - pb[1]) + 36], radius=20,
                        fill=(12, 48, 40, 235), outline=(79, 216, 164, 235), width=4)
    d.text((lx + 28, 1116), ptxt, font=f_p, fill=(134, 239, 172, 255))

    img.convert("RGB").resize((1280, 720), Image.LANCZOS).save(out_path, optimize=True)
    print(f"Wrote YouTube thumbnail: {out_path}")


def fmt_ts(sec: float) -> str:
    s = int(round(sec))
    return f"{s // 60:02d}:{s % 60:02d}"


def get_video_dur(path: str) -> float:
    d = json.loads(subprocess.check_output(
        ["ffprobe", "-v", "quiet", "-print_format", "json", "-show_format", path]
    ))
    return float(d["format"]["duration"])


def main():
    os.makedirs(WORK, exist_ok=True)
    print("=== Step 1: Generating YouTube Thumbnail ===")
    make_youtube_thumbnail(OUT_THUMB)

    print("=== Step 2: Generating Title, Act Slates & Outro Cards ===")
    title_png = os.path.join(WORK, "00_title.png")
    make_title_card(title_png)
    title_mp4 = os.path.join(WORK, "seg_00_title.mp4")
    make_still_segment(title_png, title_mp4, dur=5.5, zoom=True)

    act_meta = {
        1: ("I", "Custom Tools & The Euler Line", "Accelerating classical geometry with reusable Sketchpad macros",
            "7 Custom Tools  ·  Circumcircle, Incircle, Orthocenter, Nine-Point Circle & More"),
        2: ("II", "Chapter I: Constructions & Loci", "Straightedge, compass, and geometric loci in motion",
            "Common Tangents  ·  Bisecting Circles  ·  Altitude & Two Circumradii"),
        3: ("III", "Olympiad Propositions & Envelopes", "Hard Chapter I review problems verified dynamically",
            "Van Schooten's Theorem  ·  Five Concyclic Points  ·  Loci & Tangent Envelopes"),
        4: ("IV", "Chapter II: Similitude & Homothecy", "Scaling, rotation, and homothetic constructions",
            "Method of Similitude  ·  Inscribed Square  ·  Three Circles  ·  Rhombus of Circumcenters"),
    }

    act_mp4s = {}
    for a, (rom, t, sub, det) in act_meta.items():
        p_png = os.path.join(WORK, f"slate_act{a}.png")
        p_mp4 = os.path.join(WORK, f"seg_slate_act{a}.mp4")
        make_act_slate(a, rom, t, sub, det, p_png)
        make_still_segment(p_png, p_mp4, dur=2.8, zoom=False)
        act_mp4s[a] = (p_mp4, get_video_dur(p_mp4))

    outro_png = os.path.join(WORK, "99_outro.png")
    make_outro_card(outro_png)
    outro_mp4 = os.path.join(WORK, "seg_99_outro.mp4")
    make_still_segment(outro_png, outro_mp4, dur=6.0, zoom=True)

    print("=== Step 3: Rendering 13 Framed Showcase Clips ===")
    segments: List[Tuple[str, float, str]] = [(title_mp4, get_video_dur(title_mp4), "Intro — College Geometry in GSP 5.11")]

    n_clips = len(CLIPS)
    cur_act = 0
    for i, clip in enumerate(CLIPS):
        if clip.act != cur_act:
            cur_act = clip.act
            sm, sd = act_mp4s[cur_act]
            rom, t, _, _ = act_meta[cur_act]
            segments.append((sm, sd, f"Act {rom}: {t}"))
        p0 = 0.04 + 0.86 * (i / n_clips)
        p1 = 0.04 + 0.86 * ((i + 1) / n_clips)
        seg_mp4 = os.path.join(WORK, f"seg_clip_{clip.idx:02d}.mp4")
        print(f"  Rendering clip {clip.idx:02d}/{n_clips}: {clip.title} ...", flush=True)
        dur = render_clip_segment(clip, p0, p1, seg_mp4)
        print(f"    -> {dur:.2f}s", flush=True)
        segments.append((seg_mp4, dur, f"  {clip.title} ({clip.ref})"))

    print("=== Step 4: Rendering Grand Finale 60-Sketch Mosaic ===")
    finale_mp4 = os.path.join(WORK, "seg_98_finale.mp4")
    build_finale_mosaic(finale_mp4, dur=11.5)
    segments.append((finale_mp4, get_video_dur(finale_mp4), "Grand Finale: 251 Dynamic Constructions Gallery"))
    segments.append((outro_mp4, get_video_dur(outro_mp4), "Outro & Open-Source Repository"))

    # Compute exact timeline timestamps with XFADE crossfade overlaps
    t_cursor = 0.0
    chapters = []
    for k, (path, dur, label) in enumerate(segments):
        chapters.append((t_cursor, label))
        if k < len(segments) - 1:
            t_cursor += dur - XFADE
        else:
            t_cursor += dur
    total_dur = t_cursor
    print(f"\n=== Total Highlight Video Duration: {total_dur:.2f}s ({fmt_ts(total_dur)}) ===")
    for ts, lbl in chapters:
        print(f"  {fmt_ts(ts)}  {lbl}")

    # Save chapters file for easy reference
    with open(os.path.join(WORK, "youtube_chapters.txt"), "w") as f:
        for ts, lbl in chapters:
            f.write(f"{fmt_ts(ts)} {lbl.strip()}\n")

    print("\n=== Step 5: Synthesizing Original Ambient Felt-Piano Soundtrack ===")
    wav_path = os.path.join(WORK, "soundtrack.wav")
    subprocess.run([
        sys.executable, os.path.join(ROOT, "scripts", "make_soundtrack.py"),
        "--duration", f"{total_dur + 0.5:.2f}",
        "--out", wav_path,
    ], check=True)

    print("\n=== Step 6: Crossfading All Segments & Muxing Master 1080p YouTube MP4 ===")
    inputs = []
    for path, _, _ in segments:
        inputs.extend(["-i", path])
    inputs.extend(["-i", wav_path])
    audio_idx = len(segments)

    # Normalize timebase & fps on every input before chaining xfade (prevents timebase mismatch)
    fc_parts = [f"[{k}:v]fps={FPS},settb=AVTB,format=yuv420p[s{k}]" for k in range(len(segments))]
    offset = 0.0
    prev_lbl = "[s0]"
    for k in range(1, len(segments)):
        prev_dur = segments[k - 1][1]
        offset = offset + prev_dur - XFADE if k > 1 else prev_dur - XFADE
        out_lbl = f"[v{k}]" if k < len(segments) - 1 else "[vx]"
        fc_parts.append(f"{prev_lbl}[s{k}]xfade=transition=fade:duration={XFADE:.3f}:offset={offset:.3f}{out_lbl}")
        prev_lbl = out_lbl

    # Add gentle fade-in from black (0.8s) and fade-out to black (1.4s)
    fc_parts.append(
        f"[vx]fade=t=in:st=0:d=0.8,fade=t=out:st={total_dur - 1.4:.3f}:d=1.4,format=yuv420p[vout]"
    )
    fc = ";".join(fc_parts)

    cmd = [
        "ffmpeg", "-y", "-v", "warning",
        *inputs,
        "-filter_complex", fc,
        "-map", "[vout]",
        "-map", f"{audio_idx}:a",
        "-c:v", "libx264", "-profile:v", "high", "-level", "4.2",
        "-preset", "medium", "-crf", "19", "-pix_fmt", "yuv420p",
        "-r", str(FPS),
        "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2",
        "-shortest",
        "-movflags", "+faststart",
        OUT_VIDEO,
    ]
    subprocess.run(cmd, check=True)

    sz_mb = os.path.getsize(OUT_VIDEO) / (1024 * 1024)
    print(f"\nDONE! Rendered {OUT_VIDEO} ({sz_mb:.2f} MB, {fmt_ts(total_dur)})")
    print(f"Thumbnail: {OUT_THUMB}")


if __name__ == "__main__":
    main()

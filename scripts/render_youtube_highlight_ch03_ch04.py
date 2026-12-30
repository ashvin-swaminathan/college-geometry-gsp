#!/usr/bin/env python3
"""
Render a polished 1080p YouTube highlight reel (1920x1080, 30fps, H.264 + AAC)
and 1280x720 YouTube thumbnail showcasing Chapters III & IV of Nathan Altshiller-Court's
*College Geometry* constructed live in Geometer's Sketchpad 5.11.
"""
import glob
import json
import math
import os
import subprocess
import sys
from dataclasses import dataclass
from typing import List, Optional, Tuple

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WORK = os.path.join(ROOT, "scratch", "youtube_build_ch03_ch04")
OUT_VIDEO = os.path.join(ROOT, "videos", "youtube_highlight_ch03_ch04.mp4")
OUT_THUMB = os.path.join(ROOT, "videos", "youtube_thumbnail_ch03_ch04.png")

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


def draw_blueprint_background(w: int, h: int, accent=(240, 190, 94)) -> Image.Image:
    """Deep midnight architectural blueprint with subtle radial gradient, fine grid, and delicate Euclidean arcs."""
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    nx = (xx - w * 0.35) / (w * 0.85)
    ny = (yy - h * 0.42) / (h * 0.85)
    r2 = np.clip(nx * nx + ny * ny, 0.0, 1.8)
    r_ch = np.clip(18.0 - 11.0 * r2, 6, 26)
    g_ch = np.clip(29.0 - 17.0 * r2, 10, 38)
    b_ch = np.clip(58.0 - 30.0 * r2, 20, 74)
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

    step = int(64 * (w / 1920.0))
    grid_col = (130, 170, 240, 11)
    for x in range(0, w, step):
        d.line([(x, 0), (x, h)], fill=grid_col, width=1)
    for y in range(0, h, step):
        d.line([(0, y), (w, y)], fill=grid_col, width=1)

    sc = w / 1920.0
    arcs = [
        (int(1640 * sc), int(180 * sc), int(340 * sc), (accent[0], accent[1], accent[2], 22)),
        (int(1760 * sc), int(860 * sc), int(290 * sc), (130, 175, 255, 18)),
        (int(1420 * sc), int(540 * sc), int(480 * sc), (130, 175, 255, 13)),
        (int(220 * sc), int(920 * sc), int(360 * sc), (accent[0], accent[1], accent[2], 14)),
    ]
    for cx, cy, rad, col in arcs:
        d.ellipse([cx - rad, cy - rad, cx + rad, cy + rad], outline=col, width=max(1, int(1.5 * sc)))
        cr = max(4, int(6 * sc))
        d.line([(cx - cr, cy), (cx + cr, cy)], fill=col, width=1)
        d.line([(cx, cy - cr), (cx, cy + cr)], fill=col, width=1)

    return Image.alpha_composite(bg, overlay)


def draw_quad_emblem(draw: ImageDraw.ImageDraw, cx: int, cy: int, rad: int,
                     gold=(240, 190, 94), cyan=(86, 194, 246), mint=(79, 216, 164)):
    """Draw a classical Ch. III–IV emblem: cyclic quadrilateral, circumcircle, four nine-point circles meeting at anticenter M."""
    r_out = int(rad * 1.15)
    draw.ellipse([cx - r_out, cy - r_out, cx + r_out, cy + r_out], outline=(*gold, 55), width=2)
    draw.ellipse([cx - rad, cy - rad, cx + rad, cy + rad], outline=(*cyan, 180), width=4)

    angles = [-2.25, -0.78, 0.55, 2.52]
    pts = [(cx + rad * math.cos(a), cy + rad * math.sin(a)) for a in angles]
    A, B, C, D = pts

    # Diagonals (subtle)
    draw.line([A, C], fill=(148, 178, 230, 85), width=2)
    draw.line([B, D], fill=(148, 178, 230, 85), width=2)

    # Cyclic quad sides
    draw.line([A, B, C, D, A], fill=(248, 250, 252, 230), width=4)

    # Four nine-point circles of sub-triangles (all radius rad/2, concurrent at anticenter M!)
    O = (float(cx), float(cy))
    r9 = rad * 0.5
    M = (
        (A[0] + B[0] + C[0] + D[0]) / 2.0 - O[0],
        (A[1] + B[1] + C[1] + D[1]) / 2.0 - O[1],
    )
    subs = [(B, C, D), (C, D, A), (D, A, B), (A, B, C)]
    for i, (U, V, Wp) in enumerate(subs):
        N = ((U[0] + V[0] + Wp[0] - O[0]) / 2.0, (U[1] + V[1] + Wp[1] - O[1]) / 2.0)
        col = gold if i % 2 == 0 else mint
        draw.ellipse([N[0] - r9, N[1] - r9, N[0] + r9, N[1] + r9], outline=(*col, 130), width=3)
        draw.ellipse([N[0] - 6, N[1] - 6, N[0] + 6, N[1] + 6], fill=(*col, 255), outline=(8, 13, 27, 255), width=2)

    # Line O-J-M (Euler-like symmetry line of cyclic quad)
    J = ((O[0] + M[0]) / 2.0, (O[1] + M[1]) / 2.0)
    draw.line([O, M], fill=(*gold, 240), width=5)

    for px, py in pts:
        draw.ellipse([px - 7, py - 7, px + 7, py + 7], fill=(248, 250, 252, 255), outline=(14, 23, 46, 255), width=2)
    for (px, py), col in [(O, cyan), (J, mint), (M, (244, 140, 102))]:
        draw.ellipse([px - 9, py - 9, px + 9, py + 9], fill=(*col, 255), outline=(8, 13, 27, 255), width=2)


def pill_fill(accent: Tuple[int, int, int], strength: float = 0.22) -> Tuple[int, int, int, int]:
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

    draw_quad_emblem(d, int(sw * 0.76), int(sh * 0.49), int(sh * 0.30))

    lx = int(170 * 2)
    pill_f = sans_demi(24 * 2)
    pill_txt = "NATHAN ALTSHILLER-COURT  ·  CHAPTERS III & IV"
    pb = d.textbbox((0, 0), pill_txt, font=pill_f)
    pw, ph = pb[2] - pb[0], pb[3] - pb[1]
    d.rounded_rectangle([lx, 215 * 2, lx + pw + 44 * 2, 215 * 2 + ph + 24 * 2], radius=24 * 2,
                        fill=pill_fill((240, 190, 94), 0.18), outline=(240, 190, 94, 230), width=3)
    d.text((lx + 22 * 2, 215 * 2 + 10 * 2), pill_txt, font=pill_f, fill=(248, 218, 140, 255))

    d.text((lx, 295 * 2), "College", font=serif_bold(112 * 2), fill=(248, 250, 252, 255))
    d.text((lx, 412 * 2), "Geometry", font=serif_bold(112 * 2), fill=(240, 190, 94, 255))

    sub_f = serif_ital(34 * 2)
    d.text((lx, 560 * 2), "The Triangle & The Quadrilateral — Live in GSP 5.11", font=sub_f, fill=(203, 213, 225, 255))

    d.rounded_rectangle([lx, 636 * 2, lx + 140 * 2, 642 * 2], radius=3 * 2, fill=(240, 190, 94, 230))

    stats = [
        ("321", "Dynamic Constructions"),
        ("297 + 24", "Ch. III & Ch. IV"),
        ("100%", "Live-Drag Verified"),
    ]
    sx = lx
    for val, lbl in stats:
        d.text((sx, 678 * 2), val, font=sans_bold(48 * 2), fill=(248, 250, 252, 255))
        d.text((sx, 742 * 2), lbl, font=sans_reg(22 * 2), fill=(148, 163, 184, 255))
        sx += 310 * 2

    d.text((lx, 895 * 2), "Every exercise from pp. 53–139 constructed live via pure GUI straightedge, compass & custom tools.",
           font=sans_reg(22 * 2), fill=(120, 140, 175, 255))

    img.convert("RGB").resize((W, H), Image.LANCZOS).save(out_path)


def make_act_slate(act_num: int, roman: str, title: str, subtitle: str, detail: str, out_path: str):
    """Supersampled 2x -> 1920x1080 Act Transition Slate."""
    accent = ACT_COLORS[act_num]
    sw, sh = W * 2, H * 2
    img = draw_blueprint_background(sw, sh, accent=accent)
    d = ImageDraw.Draw(img)

    cx, cy = sw // 2, sh // 2
    r1, r2 = 380 * 2, 430 * 2
    d.ellipse([cx - r1, cy - r1, cx + r1, cy + r1], outline=(*accent, 34), width=3)
    d.ellipse([cx - r2, cy - r2, cx + r2, cy + r2], outline=(148, 185, 255, 20), width=2)

    f_pill = sans_demi(24 * 2)
    pill_txt = f"ACT {roman}"
    pb = d.textbbox((0, 0), pill_txt, font=f_pill)
    pw, ph = pb[2] - pb[0], pb[3] - pb[1]
    px0 = cx - (pw + 56 * 2) // 2
    py0 = 335 * 2
    d.rounded_rectangle([px0, py0, px0 + pw + 56 * 2, py0 + ph + 24 * 2], radius=24 * 2,
                        fill=pill_fill(accent, 0.20), outline=(*accent, 235), width=3)
    d.text((px0 + 28 * 2, py0 + 10 * 2), pill_txt, font=f_pill, fill=(*accent, 255))

    f_t = serif_bold(74 * 2)
    tb = d.textbbox((0, 0), title, font=f_t)
    d.text((cx - (tb[2] - tb[0]) // 2, 425 * 2), title, font=f_t, fill=(248, 250, 252, 255))

    f_s = serif_ital(34 * 2)
    sb = d.textbbox((0, 0), subtitle, font=f_s)
    d.text((cx - (sb[2] - sb[0]) // 2, 535 * 2), subtitle, font=f_s, fill=(203, 213, 225, 255))

    d.rounded_rectangle([cx - 70 * 2, 610 * 2, cx + 70 * 2, 616 * 2], radius=3 * 2, fill=(*accent, 235))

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
    draw_quad_emblem(d, cx, 265 * 2, 130 * 2)

    f_h = serif_bold(72 * 2)
    t1 = "Chapters III & IV — Complete"
    b1 = d.textbbox((0, 0), t1, font=f_h)
    d.text((cx - (b1[2] - b1[0]) // 2, 445 * 2), t1, font=f_h, fill=(248, 250, 252, 255))

    f_s = serif_ital(30 * 2)
    t2 = "Nathan Altshiller-Court  ·  College Geometry (2nd Ed., Dover)"
    b2 = d.textbbox((0, 0), t2, font=f_s)
    d.text((cx - (b2[2] - b2[0]) // 2, 540 * 2), t2, font=f_s, fill=(203, 213, 225, 255))

    cards = [
        ("297", "Chapter III Sketches", (86, 194, 246)),
        ("24", "Chapter IV Sketches", (79, 216, 164)),
        ("573", "Total Ch. I–IV Sketches", (240, 190, 94)),
        ("100%", "Live-Drag Verified", (244, 140, 102)),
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

    gh = "github.com/ashvin-swaminathan/college-geometry-gsp"
    f_gh = sans_demi(27 * 2)
    gb = d.textbbox((0, 0), gh, font=f_gh)
    gw, ghh = gb[2] - gb[0], gb[3] - gb[1]
    gx0 = cx - (gw + 70 * 2) // 2
    gy0 = 832 * 2
    d.rounded_rectangle([gx0, gy0, gx0 + gw + 70 * 2, gy0 + ghh + 30 * 2], radius=30 * 2,
                        fill=pill_fill((240, 190, 94), 0.18), outline=(240, 190, 94, 235), width=3)
    d.text((gx0 + 35 * 2, gy0 + 13 * 2), gh, font=f_gh, fill=(248, 224, 160, 255))

    ft = "All 573 .gsp sketches, 7 custom tools, synthetic proofs & full videos open-sourced."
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
    drag_t: Optional[float]
    end_t: float
    build_speed: float
    drag_speed: float = 0.85


CLIPS: List[ClipSpec] = [
    # ACT I: Chapter III — Circumcircle, Medians & Tritangent Circles
    ClipSpec(
        idx=1, act=1, act_tag="ACT I  ·  CHAPTER III  ·  §86",
        ref="Chapter III, Section B  ·  p. 65, Ex. 2",
        title="Triangle from Altitude, Bisector & Product bc",
        problem="Construct triangle ABC given altitude ha, angle bisector ta, and the rectangle bc = k^2.",
        method="Since 2R*ha = bc, construct circumdiameter 2R as a fourth proportional, locate the circumcenter O, and intersect the bisector circle.",
        video_rel="videos/ch03_s86_ex02_ha_ta_bc.mp4",
        start_t=0.5, drag_t=210.0, end_t=214.4, build_speed=28.0, drag_speed=1.0,
    ),
    ClipSpec(
        idx=2, act=1, act_tag="ACT I  ·  CHAPTER III  ·  §105",
        ref="Chapter III, Section C  ·  p. 69, Ex. 7",
        title="Dynamic Locus of the Centroid G",
        problem="Fixed base BC and constant opposite angle A; find the locus of centroid G as vertex A moves on the circumcircle.",
        method="Homothecy centered at midpoint A' of BC with ratio 1/3 maps the circumcircle directly onto the red circle locus of G.",
        video_rel="videos/ch03_s105_ex07_locus_centroid_fixed_base_circumcircle.mp4",
        start_t=0.5, drag_t=62.2, end_t=65.4, build_speed=8.5, drag_speed=0.80,
    ),
    ClipSpec(
        idx=3, act=1, act_tag="ACT I  ·  CHAPTER III  ·  §130",
        ref="Chapter III, Section D  ·  p. 78, Ex. 5",
        title="Reconstructing ABC from O, I & Excenter Ia",
        problem="Construct triangle ABC given in position its circumcenter O, incenter I, and A-excenter Ia.",
        method="Midpoint K of I-Ia lies on the circumcircle (O, OK); the Thales circle on diameter I-Ia meets (O) at B and C, and line I-Ia hits A.",
        video_rel="videos/ch03_s130_ex05_given_O_I_Ia.mp4",
        start_t=0.5, drag_t=57.8, end_t=61.1, build_speed=8.0, drag_speed=0.80,
    ),

    # ACT II: Chapter III — Altitudes, Nine-Point Circle & Orthocentric Systems
    ClipSpec(
        idx=4, act=2, act_tag="ACT II  ·  CHAPTER III  ·  §182",
        ref="Chapter III, Section E  ·  p. 96, Ex. 6",
        title="Concurrence of Isotomic Altitude Perpendiculars",
        problem="Reflect altitude feet D, E, F across the side midpoints to D', E', F'; prove the perpendiculars at D', E', F' concur.",
        method="Reflection across circumcenter O maps orthocenter H to a single point Q where all three red perpendiculars meet dynamically.",
        video_rel="videos/ch03_s182_ex06_isotomic_altitude_perps_concurrent.mp4",
        start_t=0.5, drag_t=97.6, end_t=100.8, build_speed=13.5, drag_speed=0.80,
    ),
    ClipSpec(
        idx=5, act=2, act_tag="ACT II  ·  CHAPTER III  ·  §219",
        ref="Chapter III, Section F  ·  p. 108, Ex. 6",
        title="Nine-Point Circle & Circumcircle Antipode",
        problem="Prove that line HA' from orthocenter H through midpoint A' of BC meets the circumcircle at the antipode A1 of A.",
        method="Invoke Circumcircle, Orthocenter, and Nine-Point Circle tools: A' bisects HA1 and lies on the nine-point circle under live dragging.",
        video_rel="videos/ch03_s219_ex06_HAp_antipode_A1.mp4",
        start_t=0.5, drag_t=68.4, end_t=71.5, build_speed=9.5, drag_speed=0.80,
    ),
    ClipSpec(
        idx=6, act=2, act_tag="ACT II  ·  CHAPTER III  ·  §228",
        ref="Chapter III, Section G  ·  p. 111, Ex. 4",
        title="Orthocentric Homothety of O-Quad & G-Quad",
        problem="In an orthocentric system A, B, C, H, compare the four sub-triangle circumcenters Oa, Ob, Oc, O and four centroids Ga, Gb, Gc, G.",
        method="Both quadruples share the nine-point center N and are homothetic from N with exact ratio -3 (verified by dragging A).",
        video_rel="videos/ch03_s228_ex04_circumcenters_centroids_homothety3.mp4",
        start_t=0.5, drag_t=234.2, end_t=237.5, build_speed=30.0, drag_speed=0.85,
    ),

    # ACT III: Chapter III Review — Olympiad Constructions & Loci
    ClipSpec(
        idx=7, act=3, act_tag="ACT III  ·  CH. III REVIEW",
        ref="Chapter III Review  ·  p. 122, Ex. 104",
        title="Triangle from Altitude, Bisector & Side Sum b+c",
        problem="Construct triangle ABC given altitude ha = AD, internal angle bisector ta = AU, and side sum s = b + c.",
        method="Project U onto AB, AC at P1, P2; the harmonic identity AP1 = (b+c)*cos(A/2) reduces to intersecting circle(A, w) with the Thales circle on AU.",
        video_rel="videos/ch03_rev_ex104_given_ha_ta_bplusc.mp4",
        start_t=0.5, drag_t=179.5, end_t=182.6, build_speed=24.0, drag_speed=0.80,
    ),
    ClipSpec(
        idx=8, act=3, act_tag="ACT III  ·  CH. III REVIEW",
        ref="Chapter III Review  ·  p. 122, Ex. 107",
        title="Triangle from Three Bisector-Incircle Points",
        problem="Construct triangle ABC given only the three points P, Q, R where its internal angle bisectors meet the incircle.",
        method="Circumcircle(PQR) recovers the incircle (I); orthic-of-excentral duality yields the exact side directions, then tangents to (I) recover A, B, C.",
        video_rel="videos/ch03_rev_ex107_given_three_bisector_incircle_pts.mp4",
        start_t=0.5, drag_t=141.5, end_t=146.2, build_speed=19.0, drag_speed=1.0,
    ),
    ClipSpec(
        idx=9, act=3, act_tag="ACT III  ·  CH. III REVIEW",
        ref="Chapter III Review  ·  p. 123, Ex. 111",
        title="Locus of Orthocenter & Nine-Point Center",
        problem="Vertex A is fixed on circle (O) while chord BC pivots through fixed point P; trace the loci of H and nine-point center N.",
        method="Since A' = mid(BC) sweeps the Thales circle on OP and AH = 2*OA', both H and N trace exact red circles as chord BC rotates.",
        video_rel="videos/ch03_rev_ex111_fixed_A_chord_through_P_locus_H_ninepoint.mp4",
        start_t=0.5, drag_t=127.8, end_t=131.0, build_speed=17.0, drag_speed=0.80,
    ),

    # ACT IV: Chapter IV — The Quadrilateral
    ClipSpec(
        idx=10, act=4, act_tag="ACT IV  ·  CHAPTER IV  ·  §251",
        ref="Chapter IV, Section A  ·  p. 127, Ex. 1",
        title="Angle Bisectors of Any Quadrilateral Are Cyclic",
        problem="Prove that the four internal angle bisectors of any convex quadrilateral ABCD enclose a cyclic quadrilateral PQRS.",
        method="Opposite angles of PQRS sum to 180 deg by interior angle chasing; dragging any vertex keeps P, Q, R, S locked on one red circle.",
        video_rel="videos/ch04_s251_ex01_quad_angle_bisectors_cyclic.mp4",
        start_t=0.5, drag_t=84.5, end_t=87.7, build_speed=11.5, drag_speed=0.80,
    ),
    ClipSpec(
        idx=11, act=4, act_tag="ACT IV  ·  CHAPTER IV  ·  §267",
        ref="Chapter IV, Section B  ·  p. 135, Ex. 7",
        title="Four Orthocenters of a Cyclic Quadrilateral",
        problem="Prove that the orthocenters Ha, Hb, Hc, Hd of the four triangles of a cyclic quadrilateral form a congruent reflected quad.",
        method="Point reflection across the anticenter M = 2J - O maps A, B, C, D directly onto Ha, Hb, Hc, Hd — verified dynamically under drag.",
        video_rel="videos/ch04_s267_ex07_orthocenters_symmetric_quad.mp4",
        start_t=0.5, drag_t=137.6, end_t=140.9, build_speed=18.5, drag_speed=0.80,
    ),
    ClipSpec(
        idx=12, act=4, act_tag="ACT IV  ·  CHAPTER IV  ·  §267",
        ref="Chapter IV, Section B  ·  p. 135, Ex. 10",
        title="Four Nine-Point Circles Concurrent at Anticenter",
        problem="Prove that the four nine-point circles of a cyclic quadrilateral ABCD all pass through a single point and have cyclic centers.",
        method="Invoke Nine-Point Circle four times: all four circles concur at anticenter M, and centers Na, Nb, Nc, Nd lie on a circle of radius R/2.",
        video_rel="videos/ch04_s267_ex10_four_ninepoint_centers_cyclic.mp4",
        start_t=0.5, drag_t=88.0, end_t=91.2, build_speed=12.0, drag_speed=0.80,
    ),
    ClipSpec(
        idx=13, act=4, act_tag="ACT IV  ·  CHAPTER IV  ·  SUPP",
        ref="Chapter IV Supplementary  ·  p. 139, Ex. 4",
        title="4:3 Rectangle Tangent to Four Given Circles",
        problem="Construct a rectangle similar to a given 4:3 rectangle whose four sides are tangent to four given circles (O1)...(O4).",
        method="Reduce the side-ratio equation H1 = (p/q)*H2 to a single tangent from auxiliary point V to circle(O1, rhs), determining all four sides.",
        video_rel="videos/ch04_supp_ex04_similar_rectangle_tangent_four_circles.mp4",
        start_t=0.5, drag_t=364.8, end_t=368.1, build_speed=44.0, drag_speed=0.80,
    ),
]


def make_clip_overlay(clip: ClipSpec, phase: str, speed_val: float, progress_frac: float, out_path: str):
    accent = ACT_COLORS[clip.act]
    bg = draw_blueprint_background(W, H, accent=accent)

    mask_hi = Image.new("L", (W * 2, H * 2), 255)
    md = ImageDraw.Draw(mask_hi)
    md.rounded_rectangle(
        [VP_X * 2, VP_Y * 2, (VP_X + VP_W) * 2, (VP_Y + VP_H) * 2],
        radius=VP_RADIUS * 2,
        fill=0,
    )
    mask = mask_hi.resize((W, H), Image.LANCZOS)

    shadow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    sd = ImageDraw.Draw(shadow)
    sd.rounded_rectangle(
        [VP_X - 4, VP_Y + 6, VP_X + VP_W + 4, VP_Y + VP_H + 14],
        radius=VP_RADIUS + 4,
        fill=(0, 0, 0, 175),
    )
    shadow = shadow.filter(ImageFilter.GaussianBlur(radius=16))
    bg = Image.alpha_composite(bg, shadow)

    bg_arr = np.array(bg)
    mask_arr = np.array(mask)
    bg_arr[:, :, 3] = np.minimum(bg_arr[:, :, 3], mask_arr)
    frame = Image.fromarray(bg_arr, mode="RGBA")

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

    d = ImageDraw.Draw(frame)
    sx = 1332
    sw = 544

    # 1. Top badge + Clip counter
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

    # 3. Problem Title
    f_title = serif_bold(34)
    title_lines = wrap_text(d, clip.title, f_title, sw)
    ty = 152
    for line in title_lines[:3]:
        d.text((sx, ty), line, font=f_title, fill=(248, 250, 252, 255))
        ty += 43

    ty += 10
    d.rounded_rectangle([sx, ty, sx + 74, ty + 4], radius=2, fill=(*accent, 240))
    ty += 24

    # 4. Card 1: THE PROBLEM
    f_lbl = sans_demi(14)
    f_body = sans_reg(19)
    prob_lines = wrap_text(d, clip.problem, f_body, sw - 44)
    c1_h = 44 + len(prob_lines) * 27 + 14
    d.rounded_rectangle([sx, ty, sx + sw, ty + c1_h], radius=14,
                        fill=(14, 23, 44, 220), outline=(36, 54, 94, 210), width=1)
    d.text((sx + 22, ty + 15), "THE PROBLEM", font=f_lbl, fill=(*accent, 255))
    py = ty + 40
    for line in prob_lines:
        d.text((sx + 22, py), line, font=f_body, fill=(226, 232, 240, 255))
        py += 27

    ty += c1_h + 16

    # 5. Card 2: SYNTHETIC METHOD
    meth_lines = wrap_text(d, clip.method, f_body, sw - 44)
    c2_h = 44 + len(meth_lines) * 27 + 14
    d.rounded_rectangle([sx, ty, sx + sw, ty + c2_h], radius=14,
                        fill=(14, 23, 44, 220), outline=(36, 54, 94, 210), width=1)
    d.text((sx + 22, ty + 15), "SYNTHETIC METHOD", font=f_lbl, fill=(240, 190, 94, 255))
    py = ty + 40
    for line in meth_lines:
        d.text((sx + 22, py), line, font=f_body, fill=(203, 213, 225, 255))
        py += 27

    # 6. Dynamic Live Phase Pill
    pill_y = 856
    pill_h = 68
    if phase == "drag":
        p_bg = (9, 44, 36, 240)
        p_bd = (52, 211, 153, 235)
        dot_c = (52, 211, 153, 255)
        main_txt = "LIVE DRAG VERIFICATION"
        sub_txt = "Invariants hold dynamically"
        spd_txt = "1.0x REAL-TIME" if abs(speed_val - 1.0) < 0.05 else f"{speed_val:.1f}x SLOW-MO"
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
    d.ellipse([sx + 20, pill_y + 25, sx + 36, pill_y + 41], fill=dot_c)
    d.text((sx + 50, pill_y + 13), main_txt, font=sans_bold(17), fill=(248, 250, 252, 255))
    d.text((sx + 50, pill_y + 37), sub_txt, font=sans_reg(15), fill=(168, 190, 218, 255))

    f_spd = sans_bold(15)
    sb = d.textbbox((0, 0), spd_txt, font=f_spd)
    sw_t = sb[2] - sb[0]
    spd_bg = (14, 58, 48, 255) if phase == "drag" else (18, 44, 78, 255)
    d.rounded_rectangle([sx + sw - sw_t - 34, pill_y + 18, sx + sw - 14, pill_y + 50], radius=10,
                        fill=spd_bg, outline=p_bd, width=1)
    d.text((sx + sw - sw_t - 24, pill_y + 24), spd_txt, font=f_spd, fill=spd_c)

    # 7. Software credit line
    d.text((sx + 4, 944), "The Geometer's Sketchpad 5.11  ·  Nathan Altshiller-Court",
           font=sans_reg(16), fill=(110, 128, 160, 255))

    # 8. Bottom Reel Timeline Bar
    bar_x0, bar_x1, bar_y = 44, 1876, 1026
    bar_w = bar_x1 - bar_x0
    d.rounded_rectangle([bar_x0, bar_y, bar_x1, bar_y + 5], radius=3, fill=(30, 44, 78, 220))
    fill_w = max(12, int(bar_w * progress_frac))
    d.rounded_rectangle([bar_x0, bar_y, bar_x0 + fill_w, bar_y + 5], radius=3, fill=(*accent, 240))
    hx = bar_x0 + fill_w
    d.ellipse([hx - 6, bar_y - 4, hx + 6, bar_y + 8], fill=(248, 250, 252, 255), outline=(*accent, 255), width=2)

    labels = [
        (0.00, "I. CIRCUMCIRCLE & TRITANGENTS", 1),
        (0.24, "II. NINE-POINT & ORTHOCENTRIC", 2),
        (0.49, "III. CH. III OLYMPIAD REVIEW", 3),
        (0.72, "IV. CH. IV QUADRILATERALS", 4),
        (0.93, "FINALE", 5),
    ]
    f_tl = sans_demi(13)
    for frac, txt, act_i in labels:
        lx = bar_x0 + int(bar_w * frac)
        col = (*ACT_COLORS[act_i], 255) if act_i == clip.act else (108, 126, 158, 220)
        d.text((lx, bar_y + 14), txt, font=f_tl, fill=col)

    frame.save(out_path)


def build_finale_mosaic(out_mp4: str, dur: float = 11.5):
    """Smooth 1080p scrolling gallery of 60 crisp cropped Ch. III & Ch. IV QA screenshots."""
    def is_single_sketch(p: str) -> bool:
        b = os.path.basename(p)
        return (not b.endswith("_qa.png")) and ("highlight" not in b) and ("sheet" not in b)

    ch3_qa = [p for p in sorted(glob.glob(os.path.join(ROOT, "scratch", "qa", "ch03_*.png"))) if is_single_sketch(p)]
    ch4_qa = [p for p in sorted(glob.glob(os.path.join(ROOT, "scratch", "qa", "ch04_*.png"))) if is_single_sketch(p)]

    # 44 evenly spaced from Ch. III + 16 evenly spaced from Ch. IV = 60 crisp tiles!
    c3 = [ch3_qa[i] for i in np.linspace(0, len(ch3_qa) - 1, min(44, len(ch3_qa)), dtype=int)]
    c4 = [ch4_qa[i] for i in np.linspace(0, len(ch4_qa) - 1, min(16, len(ch4_qa)), dtype=int)]
    chosen = (c3 + c4)[:60]

    cols, rows, gap = 6, 10, 12
    tile_w = (W - gap * (cols + 1)) // cols
    tile_h = int(tile_w * 0.75)
    wall_h = rows * (tile_h + gap) + gap

    wall = Image.new("RGB", (W, wall_h), (8, 13, 27))
    for i, p in enumerate(chosen):
        r, c = divmod(i, cols)
        try:
            im = Image.open(p).convert("RGB")
            iw, ih = im.size
            im = im.crop((int(iw * 0.065), int(ih * 0.075), int(iw * 0.965), int(ih * 0.945)))
            im = im.resize((tile_w, tile_h), Image.LANCZOS)
            tx = gap + c * (tile_w + gap)
            ty = gap + r * (tile_h + gap)
            wall.paste(im, (tx, ty))
        except Exception as e:
            print(f"Warn skipping QA tile {p}: {e}")

    wall_path = os.path.join(WORK, "finale_wall.png")
    wall.save(wall_path)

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
    cw, ch = 1140, 324
    cx0, cy0 = (W - cw) // 2, (H - ch) // 2
    d.rounded_rectangle([cx0, cy0, cx0 + cw, cy0 + ch], radius=24,
                        fill=(9, 16, 34, 234), outline=(240, 190, 94, 215), width=2)

    f_top = sans_demi(19)
    t_top = "EVERY EXERCISE IN CHAPTERS III & IV  ·  CONSTRUCTED & VERIFIED"
    tb = d.textbbox((0, 0), t_top, font=f_top)
    d.text((W // 2 - (tb[2] - tb[0]) // 2, cy0 + 38), t_top, font=f_top, fill=(240, 190, 94, 255))

    f_big = serif_bold(64)
    t_big = "321 Dynamic Constructions"
    bb = d.textbbox((0, 0), t_big, font=f_big)
    d.text((W // 2 - (bb[2] - bb[0]) // 2, cy0 + 86), t_big, font=f_big, fill=(248, 250, 252, 255))

    f_sub = serif_ital(28)
    t_sub = "Properties of the Triangle & The Quadrilateral — Live-Drag Verified in GSP 5.11"
    sb = d.textbbox((0, 0), t_sub, font=f_sub)
    d.text((W // 2 - (sb[2] - sb[0]) // 2, cy0 + 178), t_sub, font=f_sub, fill=(203, 213, 225, 255))

    f_meta = sans_med(20)
    t_meta = "297 Chapter III   ·   24 Chapter IV   ·   573 Total Ch. I–IV Sketches   ·   Open-Sourced"
    mb = d.textbbox((0, 0), t_meta, font=f_meta)
    d.text((W // 2 - (mb[2] - mb[0]) // 2, cy0 + 248), t_meta, font=f_meta, fill=(134, 200, 245, 255))

    ov_path = os.path.join(WORK, "finale_overlay.png")
    ov.save(ov_path)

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
    n_frames = int(round(dur * FPS))
    if zoom:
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
    src = os.path.join(ROOT, clip.video_rel)
    sw, sh = get_video_dims(src)
    crop_w = int(round(sw * 0.974))
    crop_h = int(round(sh * 0.966))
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

    chosen = [
        os.path.join(ROOT, "scratch", "qa", "ch03_s228_ex04.png"),   # Back-top: Orthocentric Homothety
        os.path.join(ROOT, "scratch", "qa", "ch04_s267_ex10.png"),  # Back-bottom: 4 Nine-Point Circles
        os.path.join(ROOT, "scratch", "qa", "ch04_supp_ex04.png"),  # Front-hero: 4:3 Rectangle Tangent to 4 Circles
    ]

    placements = [
        (1340, 96, 1080, 760, -2.5, (86, 194, 246)),
        (1460, 520, 1020, 720, 3.0, (79, 216, 164)),
        (1240, 290, 1140, 810, 0.0, (240, 190, 94)),
    ]
    for path, (px, py, cw, ch, rot, border_col) in zip(chosen, placements):
        im = Image.open(path).convert("RGB")
        iw, ih = im.size
        im = im.crop((int(iw * 0.08), int(ih * 0.08), int(iw * 0.95), int(ih * 0.93)))
        im = im.resize((cw, ch), Image.LANCZOS).convert("RGBA")

        card = Image.new("RGBA", (cw + 40, ch + 40), (0, 0, 0, 0))
        cd = ImageDraw.Draw(card)
        cd.rounded_rectangle([14, 20, cw + 26, ch + 32], radius=24, fill=(0, 0, 0, 170))
        card = card.filter(ImageFilter.GaussianBlur(radius=14))

        rmask = Image.new("L", (cw, ch), 0)
        ImageDraw.Draw(rmask).rounded_rectangle([0, 0, cw, ch], radius=20, fill=255)
        card.paste(im, (20, 16), rmask)
        ImageDraw.Draw(card).rounded_rectangle([20, 16, cw + 20, ch + 16], radius=20, outline=(*border_col, 245), width=6)

        if abs(rot) > 0.01:
            card = card.rotate(rot, resample=Image.BICUBIC, expand=True)
        img.alpha_composite(card, (px, py))

    d = ImageDraw.Draw(img)
    lx = 110
    f_b = sans_bold(36)
    btxt = "GEOMETER'S SKETCHPAD 5.11"
    bb = d.textbbox((0, 0), btxt, font=f_b)
    d.rounded_rectangle([lx, 120, lx + (bb[2] - bb[0]) + 56, 120 + (bb[3] - bb[1]) + 32], radius=26,
                        fill=pill_fill((240, 190, 94), 0.22), outline=(240, 190, 94, 240), width=4)
    d.text((lx + 28, 134), btxt, font=f_b, fill=(248, 222, 145, 255))

    d.text((lx, 240), "321 Live", font=serif_bold(172), fill=(248, 250, 252, 255))
    d.text((lx, 425), "Geometry", font=serif_bold(172), fill=(240, 190, 94, 255))
    d.text((lx, 610), "Proofs", font=serif_bold(172), fill=(248, 250, 252, 255))

    d.rounded_rectangle([lx, 835, lx + 210, 847], radius=6, fill=(86, 194, 246, 240))

    d.text((lx, 888), "Altshiller-Court's College Geometry", font=sans_demi(52), fill=(226, 232, 240, 255))
    d.text((lx, 962), "Chapters III & IV  ·  Triangles & Quadrilaterals",
           font=sans_reg(38), fill=(148, 178, 220, 255))

    f_p = sans_bold(36)
    ptxt = "ALL 573 SKETCHES OPEN-SOURCED"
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
        1: ("I", "Circumcircle, Medians & Tritangents", "Classical triangle centers and loci in motion",
            "Chapter III, Sections A–D (§67–§174)  ·  122 Dynamic Constructions"),
        2: ("II", "Altitudes, Nine-Point & Orthocentric", "Euler's nine-point circle and orthocentric homotheties",
            "Chapter III, Sections E–G (§182–§239)  ·  61 Dynamic Constructions"),
        3: ("III", "Chapter III Olympiad Review", "Hard triangle reconstructions and dynamic loci",
            "Chapter III Review & Miscellaneous Exercises (Ex. 1–114)  ·  114 Constructions"),
        4: ("IV", "Chapter IV: The Quadrilateral", "Cyclic quadrilaterals, anticenters & four-circle tangency",
            "Chapter IV (§251–§281 + Supplementary)  ·  24 Dynamic Constructions"),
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
    segments: List[Tuple[str, float, str]] = [(title_mp4, get_video_dur(title_mp4), "Intro — College Geometry Ch. III & IV in GSP 5.11")]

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
    segments.append((finale_mp4, get_video_dur(finale_mp4), "Grand Finale: 321 Dynamic Constructions Gallery"))
    segments.append((outro_mp4, get_video_dur(outro_mp4), "Outro & Open-Source Repository"))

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

    fc_parts = [f"[{k}:v]fps={FPS},settb=AVTB,format=yuv420p[s{k}]" for k in range(len(segments))]
    offset = 0.0
    prev_lbl = "[s0]"
    for k in range(1, len(segments)):
        prev_dur = segments[k - 1][1]
        offset = offset + prev_dur - XFADE if k > 1 else prev_dur - XFADE
        out_lbl = f"[v{k}]" if k < len(segments) - 1 else "[vx]"
        fc_parts.append(f"{prev_lbl}[s{k}]xfade=transition=fade:duration={XFADE:.3f}:offset={offset:.3f}{out_lbl}")
        prev_lbl = out_lbl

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

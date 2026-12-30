#!/usr/bin/env python3
"""
Chapter III — Section A (§67, Ex. 1–3) & Section B (§72, Ex. 1–15)
18 dynamic Euclidean constructions built live in Geometer's Sketchpad 5.11.
"""
from __future__ import annotations

import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import geom as g
import gsp_recipes as r
from gsp_driver import BOUNDS, GSPDriver, HOST_PROJECT_ROOT, discover_vnc_endpoint
from vnc_client import VNCClient


def _chord_for_angle_in_circle(
    d: GSPDriver, O: g.Pt, Rpt: g.Pt, R: float,
    vA: g.Pt, a1: g.Pt, a2: g.Pt,
    B: g.Pt,
    chord_color: str = "blue",
    chord_weight: str = "thick",
) -> tuple[g.Pt, g.Circle]:
    """
    Given circle (O, Rpt) already drawn and a point B on it (added), construct chord BC
    subtending inscribed angle equal to given angle (a1 - vA - a2) on the upper/major arc.
    Uses the tangent at B: angle between tangent and chord BC equals angle A!
    Returns (C, c_o).
    """
    c_o = g.Circle(O, R)
    # Construct radius OB (dashed) & tangent at B perpendicular to OB
    d.construct_line(O, B); d.style(color="sky", pattern="solid", weight="thin")
    l_ob = g.Line(O, B)
    d.construct_perp(B, g.midpoint(O, B)); d.style(color="sky", pattern="solid", weight="thin")
    t_line = g.perp_line(B, l_ob)
    # Pick a direction point T_dir on tangent on the side pointing toward C (right/down-right)
    tx, ty = t_line.direction()
    if tx < 0:
        tx, ty = -tx, -ty
    T_dir = (B[0] + tx * 160.0, B[1] + ty * 160.0)
    d.add_point(T_dir)
    # Copy angle A inward (above tangent, i.e. counter-clockwise in screen coords -> negative cross)
    # Check orientation of given angle (a1 - vA - a2)
    src_cross = (a1[0] - vA[0]) * (a2[1] - vA[1]) - (a1[1] - vA[1]) * (a2[0] - vA[0])
    # Vector from B to O:
    bo_cross = tx * (O[1] - B[1]) - ty * (O[0] - B[0])
    same_ori = (src_cross * bo_cross > 0)
    l_bc = r.copy_angle_to_ray(d, vA, a1, a2, B, T_dir, same_orientation=same_ori, ray_dst_exists=False)
    d.style(color="sky", pattern="solid", weight="thin")
    # Intersect l_bc with c_o -> other point is C!
    pts = g.line_circle_intersect(l_bc, c_o)
    C = pts[0] if g.dist(pts[0], B) > g.dist(pts[1], B) else pts[1]
    avoid = [O, Rpt, B, T_dir, C]
    d.construct_intersection(
        g.pick_safe_click_on_line(l_bc, avoid, bounds=BOUNDS),
        g.pick_safe_click_on_circle(c_o, avoid, bounds=BOUNDS),
    )
    C = r.find_actual_dot(d, C, radius=45)
    d.label_point(C, "C")
    # Hide helper lines
    d.select_objects(
        g.midpoint(O, B),
        T_dir,
        g.pick_safe_click_on_line(t_line, [B, T_dir, O, C], bounds=BOUNDS),
        g.pick_safe_click_on_line(l_bc, [B, C, O], bounds=BOUNDS),
    )
    d.hide_selected()
    d.construct_segment(B, C); d.style(color=chord_color, pattern="solid", weight=chord_weight)
    return C, c_o


def _perp_bisector_chord(d: GSPDriver, B: g.Pt, C: g.Pt, O: g.Pt, R: float) -> tuple[g.Pt, g.Line, g.Pt, g.Pt]:
    """Construct midpoint M of BC, perp bisector line, and its intersections E_min (lower) & E_maj (upper) with (O,R)."""
    M = g.midpoint(B, C)
    d.construct_midpoint(M, "M")
    d.construct_perp(M, g.lerp(B, C, 0.28)); d.style(color="sky", pattern="solid", weight="thin")
    pb = g.perp_line(M, g.Line(B, C))
    c_o = g.Circle(O, R)
    e_pts = g.line_circle_intersect(pb, c_o)
    # In screen coords (y down): larger y is lower (minor arc if B,C in lower half), smaller y is upper (major arc)
    e_hi = e_pts[0] if e_pts[0][1] < e_pts[1][1] else e_pts[1]
    e_lo = e_pts[1] if e_hi == e_pts[0] else e_pts[0]
    avoid = [B, C, O, M, e_hi, e_lo]
    d.construct_intersection(
        g.pick_safe_click_on_line(pb, avoid, bounds=BOUNDS),
        g.pick_safe_click_on_circle(c_o, avoid, bounds=BOUNDS),
    )
    return M, pb, e_lo, e_hi


# ============================================================================
# SECTION A — §67 (p. 57, Exercises 1–3)
# ============================================================================

def build_s67_01(d: GSPDriver) -> None:
    """§67 Ex. 1: Place two segments of given lengths on the same line so they are harmonic."""
    d.begin_problem("videos/ch03_s67_ex01_harmonic_segments.mp4")
    # Given segments a = 240, b = 180
    a1, a2, a_mid, la = r.add_given_segment(d, (260, 260), (500, 260), labels=("a1", "a2"))
    b1, b2, b_mid, lb = r.add_given_segment(d, (260, 340), (440, 340), labels=("b1", "b2"))
    # Midpoints -> half lengths a/2 = 120, b/2 = 90 -> MN = sqrt(120^2 + 90^2) = 150!
    d.construct_midpoint(a_mid)
    d.construct_midpoint(b_mid)
    d.construct_segment(a1, a_mid); d.style(color="green", pattern="solid", weight="medium")
    d.construct_segment(b1, b_mid); d.style(color="green", pattern="solid", weight="medium")
    ha_pt = g.midpoint(a1, a_mid)
    hb_pt = g.midpoint(b1, b_mid)

    # Construct right triangle PQR with legs PQ = a/2, PR = b/2 -> QR = MN!
    P = (320, 560)
    X = (540, 560)
    d.add_point(P, "P"); d.add_point(X)
    d.construct_ray(P, X); d.style(color="sky", pattern="solid", weight="thin")
    Q = r.lay_off_on_ray(d, P, X, ha_pt, la / 2.0, label="Q", hide_ray=True, hide_dir_pt=True, ray_already_exists=True)
    d.construct_segment(P, Q); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_perp(P, g.midpoint(P, Q)); d.style(color="sky", pattern="solid", weight="thin")
    # Circle (P, b/2) meets perp at R
    d.construct_circle_by_radius(P, hb_pt); d.style(color="sky", pattern="solid", weight="thin")
    c_hb = g.Circle(P, lb / 2.0)
    p_perp = g.perp_line(P, g.Line(P, Q))
    r_pts = g.line_circle_intersect(p_perp, c_hb)
    R = r_pts[0] if r_pts[0][1] < r_pts[1][1] else r_pts[1]
    d.construct_intersection(
        g.pick_safe_click_on_line(p_perp, [P, Q, r_pts[0], r_pts[1]], bounds=BOUNDS),
        g.pick_safe_click_on_circle(c_hb, [P, Q, r_pts[0], r_pts[1]], bounds=BOUNDS),
    )
    d.label_point(R, "R")
    d.select_objects(g.pick_safe_click_on_circle(c_hb, [P, Q, r_pts[0], r_pts[1]], bounds=BOUNDS))
    d.hide_selected()
    d.construct_segment(Q, R); d.style(color="purple", pattern="solid", weight="medium")
    d_mn = g.dist(Q, R)
    mn_seg_pt = g.midpoint(Q, R)

    # Main line l: place M = (820, 920), lay off N along RAY M -> Ldir at distance MN = 150 -> (970, 920)
    M = (820, 920)
    Ldir = (1460, 920)
    d.add_point(M, "M"); d.add_point(Ldir)
    N = r.lay_off_on_ray(d, M, Ldir, mn_seg_pt, d_mn, label="N", hide_ray=True, hide_dir_pt=False, ray_already_exists=False)
    d.construct_line(M, Ldir); d.style(color="black", pattern="solid", weight="thin")

    # Circle (M, a/2 = P-Q) meets l_main at A, B (use P-Q which is standalone and never overlaps a1-a2!)
    d.construct_circle_by_radius(M, g.midpoint(P, Q)); d.style(color="blue", pattern="solid", weight="medium")
    c_m = g.Circle(M, la / 2.0)
    A = (M[0] - la / 2.0, M[1])
    B = (M[0] + la / 2.0, M[1])
    d.construct_intersection(
        g.pick_safe_click_on_circle(c_m, [M, N, A, B, Ldir], bounds=BOUNDS),
        (1340, 920),
    )
    d.label_point(A, "A"); d.label_point(B, "B")

    # Circle (N, b/2 = P-R) meets l_main at C, D (orthogonal to (M, a/2)!)
    d.construct_segment(P, R); d.style(color="purple", pattern="solid", weight="thin")
    d.construct_circle_by_radius(N, g.midpoint(P, R)); d.style(color="purple", pattern="solid", weight="medium")
    c_n = g.Circle(N, lb / 2.0)
    C = (N[0] - lb / 2.0, N[1])
    D = (N[0] + lb / 2.0, N[1])
    d.construct_intersection(
        g.pick_safe_click_on_circle(c_n, [M, N, A, B, C, D, Ldir], bounds=BOUNDS),
        (1340, 920),
    )
    d.label_point(C, "C"); d.label_point(D, "D")
    d.construct_segment(A, B); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_segment(C, D); d.style(color="purple", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s67_ex01.png")
    d.drag_vertex(a2, [(560, 260), (450, 260), (500, 260)], step_dur=0.55)
    d.finish_problem("sketches/ch03/s67_ex01_harmonic_segments.gsp")


def build_s67_02(d: GSPDriver) -> None:
    """§67 Ex. 2: Three bisector-intercept segments UU', VV', WW' satisfy 1/VV' = 1/UU' + 1/WW'."""
    d.begin_problem("videos/ch03_s67_ex02_bisector_reciprocals.mp4")
    # Choose scalene triangle ABC with a > b > c so all 6 bisector feet fit nicely inside BOUNDS!
    # A=(920, 620), B=(760, 980), C=(1280, 960):
    # c = AB = sqrt(160^2 + 360^2) = 394, b = AC = sqrt(360^2 + 340^2) = 495, a = BC = sqrt(520^2 + 20^2) = 520.4
    #Wait: a=520, b=495 -> a-b=25 small, so external bisector W' at C is far! Let's make a, b, c well-separated!
    # Try A=(900, 650), B=(760, 900), C=(1240, 960):
    # c = AB = sqrt(140^2+250^2)=286.5, b = AC = sqrt(340^2+310^2)=460.1, a = BC = sqrt(480^2+60^2)=483.7 -> still a~b.
    # Need well-separated ratios: e.g. c : b : a ≈ 3 : 4 : 5.5 -> wait: b+c > a! E.g. c=220, b=330, a=440!
    # Check A=(850, 740), B=(740, 940), C=(1180, 940):
    # c = AB = sqrt(110^2+200^2) = 228.3, b = AC = sqrt(330^2+200^2) = 385.9, a = BC = 440!
    # Check all external bisector feet:
    # U' on BC: B - c/(b-c)*(C-B) = (740,940) - 228.3/157.6*(440,0) = (103, 940) — close to left edge!
    # Shrink slightly: scale by 0.65 centered at (1100, 880):
    # B=(940, 920), C=(1220, 920) -> a=280; A=(1010, 790) -> c=sqrt(70^2+130^2)=147.6, b=sqrt(210^2+130^2)=247.0!
    # Check external feet:
    # U' on BC: x = 940 - (147.6/(247-147.6))*280 = 940 - 415.8 = 524! (GREAT!)
    # V' on AC: a=280, c=147.6 -> A - c/(a-c)*(C-A) = (1010,790) - 147.6/132.4*(210,130) = (776, 645)! (GREAT!)
    # W' on AB: a=280, b=247 -> B + b/(a-b)*(B-A)? Wait: a-b=33 -> 247/33=7.5 -> too far!
    # Make a, b, c = 310, 220, 140 (notice 220+140=360 > 310! Differences: a-b=90, b-c=80, a-c=170 — ALL HUGE!!)
    # Put B=(940, 940), C=(1250, 940) -> a=310. Solve c=140, b=220:
    # x_A - x_B = (a^2 + c^2 - b^2)/(2a) = (96100 + 19600 - 48400)/620 = 108.5 -> x_A = 1049
    # y_A = 940 - sqrt(140^2 - 108.5^2) = 940 - 88.5 = 851!
    # Check all 3 external feet:
    # U' on BC: 940 - (140/80)*310 = 397! (x=397, y=940 — DEAD CENTER!)
    # V' on AC: A - (140/170)*(C-A) = (1049,851) - 0.823*(201,89) = (883, 778)! (DEAD CENTER!)
    # W' on AB: A - (220/90)*(B-A) = (1049,851) + 2.444*(109,-89) = (1315, 634)! (Wait: C is farther from B? No, W' is on ray BA beyond A since b > c? No, WA/WB = b/a = 220/310 < 1 so W' is beyond A! Check: W'A/W'B = 220/310 -> A - W' = 220/90*(B-A)? Wait: W' = A + (220/90)*(A-B) = (1049,851) + 2.444*(109, -89) = (1315, 634)!! DEAD INSIDE BOUNDS!!)
    A, B, C = (1049, 851), (940, 940), (1250, 940)
    d.add_point(A, "A"); d.add_point(B, "B"); d.add_point(C, "C")
    d.construct_segment(A, B); d.style(color="black", pattern="solid", weight="thick")
    d.construct_segment(B, C); d.style(color="black", pattern="solid", weight="thick")
    d.construct_segment(C, A); d.style(color="black", pattern="solid", weight="thick")

    # Extend sides as thin dashed lines
    for P, Q in [(B, C), (C, A), (A, B)]:
        d.construct_line(P, Q); d.style(color="sky", pattern="solid", weight="thin")

    # Helper to construct internal & external bisector feet on opposite side for vertex V with neighbors P, Q
    def bisector_pair(V, P, Q, lbl_in, lbl_out, color):
        d.construct_angle_bisector(P, V, Q); d.style(color=color, pattern="solid", weight="thin")
        # Compute exact internal bisector line
        lp = g.dist(V, Q); lq = g.dist(V, P)
        U_in = ((lp * P[0] + lq * Q[0]) / (lp + lq), (lp * P[1] + lq * Q[1]) / (lp + lq))
        U_out = ((lp * P[0] - lq * Q[0]) / (lp - lq), (lp * P[1] - lq * Q[1]) / (lp - lq))
        l_in = g.Line(V, U_in)
        l_opp = g.Line(P, Q)
        avoid = [A, B, C, U_in, U_out]
        d.construct_intersection(
            g.pick_safe_click_on_line(l_in, avoid, bounds=BOUNDS),
            g.pick_safe_click_on_line(l_opp, avoid, bounds=BOUNDS),
            lbl_in,
        )
        # External bisector = perp to internal bisector at V
        d.construct_perp(V, g.pick_safe_click_on_line(l_in, avoid, bounds=BOUNDS))
        d.style(color=color, pattern="solid", weight="thin")
        l_out = g.Line(V, U_out)
        d.construct_intersection(
            g.pick_safe_click_on_line(l_out, avoid, bounds=BOUNDS),
            g.pick_safe_click_on_line(l_opp, avoid, bounds=BOUNDS),
            lbl_out,
        )
        d.construct_segment(U_in, U_out); d.style(color=color, pattern="solid", weight="thick")
        return U_in, U_out

    U, Up = bisector_pair(A, B, C, "U", "U'", "blue")
    V, Vp = bisector_pair(B, C, A, "V", "V'", "green")
    W, Wp = bisector_pair(C, A, B, "W", "W'", "purple")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s67_ex02.png")
    d.drag_vertex(A, [(1080, 815), (1020, 870), (1049, 851)], step_dur=0.55)
    d.finish_problem("sketches/ch03/s67_ex02_bisector_reciprocals.gsp")


def build_s67_03(d: GSPDriver) -> None:
    """§67 Ex. 3: Internal bisector AU is divided harmonically by feet P, Q of perps from B, C."""
    d.begin_problem("videos/ch03_s67_ex03_bisector_harmonic_feet.mp4")
    A, B, C = (940, 340), (640, 1020), (1440, 960)
    d.add_point(A, "A"); d.add_point(B, "B"); d.add_point(C, "C")
    d.construct_segment(A, B); d.style(color="black", pattern="solid", weight="thick")
    d.construct_segment(B, C); d.style(color="black", pattern="solid", weight="thick")
    d.construct_segment(C, A); d.style(color="black", pattern="solid", weight="thick")

    # Internal angle bisector AU
    d.construct_angle_bisector(B, A, C); d.style(color="blue", pattern="solid", weight="medium")
    b_len = g.dist(A, C); c_len = g.dist(A, B)
    U = ((b_len * B[0] + c_len * C[0]) / (b_len + c_len), (b_len * B[1] + c_len * C[1]) / (b_len + c_len))
    l_au = g.Line(A, U)
    d.construct_intersection(g.midpoint(A, U), g.midpoint(B, C), "U")

    # Perpendiculars from B and C onto line AU -> feet P and Q
    P = l_au.project(B)
    Q = l_au.project(C)
    d.construct_perp(B, g.midpoint(A, U)); d.style(color="green", pattern="solid", weight="medium")
    d.construct_intersection(g.midpoint(B, P), g.lerp(A, U, 0.35), "P")
    d.construct_perp(C, g.midpoint(A, U)); d.style(color="purple", pattern="solid", weight="medium")
    d.construct_intersection(g.midpoint(C, Q), g.lerp(A, U, 0.35), "Q")

    # Highlight segments BP, CQ and harmonic segment AQ
    d.construct_segment(B, P); d.style(color="green", pattern="solid", weight="medium")
    d.construct_segment(C, Q); d.style(color="purple", pattern="solid", weight="medium")
    d.construct_segment(A, Q); d.style(color="blue", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s67_ex03.png")
    d.drag_vertex(A, [(1060, 320), (830, 380), (940, 340)], step_dur=0.55)
    d.finish_problem("sketches/ch03/s67_ex03_bisector_harmonic_feet.gsp")


# ============================================================================
# SECTION B — §72 (p. 59, Exercises 1–15)
# ============================================================================

def build_s72_01(d: GSPDriver) -> None:
    """§72 Ex. 1: Construct triangle ABC given R, A, and b^2 + c^2 (via s = sqrt(b^2+c^2))."""
    d.begin_problem("videos/ch03_s72_ex01_R_A_b2_plus_c2.mp4")
    # Given R = 240, s = sqrt(b^2+c^2) = 540, angle A = 58 deg
    # Check: a = 2*240*sin(58) = 407.1 -> s^2/2 - a^2/4 = 145800 - 41432 = 104368 -> m_a = 323.1 (exists! < 240 + 240*cos(58)=367!)
    r1, r2, r_mid, R = r.add_given_segment(d, (220, 240), (460, 240), labels=("R1", "R2"))
    s1, s2, s_mid, s_len = r.add_given_segment(d, (220, 310), (760, 310), labels=("s1", "s2"))
    vA, a1, a2 = r.add_given_angle(d, (240, 520), len_ray=140.0, deg1=0.0, deg2=-58.0, label="A0")

    # Step 1: Circumcircle (O, R) and chord BC subtending angle A
    O = (1180, 820)
    d.add_point(O, "O")
    d.construct_circle_by_radius(O, r_mid); d.style(color="purple", pattern="solid", weight="medium")
    c_o = g.Circle(O, R)
    # Place B at bottom-left on (O, R)
    ang_b = math.radians(148.0)
    B = (O[0] + R * math.cos(ang_b), O[1] + R * math.sin(ang_b))
    d.add_point(B, "B")
    # Re-read exact B angle? B lies right on c_o. Construct chord BC subtending angle A!
    C, _ = _chord_for_angle_in_circle(d, O, B, R, vA, a1, a2, B)
    a_len = g.dist(B, C)
    M = g.midpoint(B, C)
    d.construct_midpoint(M, "M")

    # Step 2: Construct s/sqrt(2) on s1-s2 via semicircle + perp at midpoint -> K; then leg m_a from right tri (s/sqrt(2), a/2)
    d.construct_midpoint(s_mid)
    d.construct_circle(s_mid, s1); d.style(color="sky", pattern="solid", weight="thin")
    c_s = g.Circle(s_mid, s_len / 2.0)
    d.construct_perp(s_mid, g.lerp(s1, s2, 0.25)); d.style(color="sky", pattern="solid", weight="thin")
    p_s = g.perp_line(s_mid, g.Line(s1, s2))
    k_pts = g.line_circle_intersect(p_s, c_s)
    K = k_pts[0] if k_pts[0][1] > k_pts[1][1] else k_pts[1]  # below s1-s2 so stays inside BOUNDS!
    d.construct_intersection(
        g.pick_safe_click_on_line(p_s, [s_mid, s1, s2, k_pts[0], k_pts[1]], bounds=BOUNDS),
        g.pick_safe_click_on_circle(c_s, [s_mid, s1, s2, k_pts[0], k_pts[1]], bounds=BOUNDS),
    )
    d.label_point(K, "K")
    d.construct_segment(s1, K); d.style(color="green", pattern="solid", weight="medium")
    # s1-K has length s/sqrt(2)! Circle on diameter s1-K (center mid_sk) intersected with circle(s1, BM=a/2) -> L, so LK = m_a!
    mid_sk = g.midpoint(s1, K)
    d.construct_midpoint(mid_sk)
    d.construct_circle(mid_sk, s1); d.style(color="sky", pattern="solid", weight="thin")
    c_sk = g.Circle(mid_sk, g.dist(s1, K) / 2.0)
    d.construct_segment(B, M); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_circle_by_radius(s1, g.midpoint(B, M)); d.style(color="sky", pattern="solid", weight="thin")
    c_ha = g.Circle(s1, a_len / 2.0)
    l_pts = g.circle_circle_intersect(c_sk, c_ha)
    L = l_pts[0] if l_pts[0][1] > l_pts[1][1] else l_pts[1]
    avoid_l = [s1, s2, s_mid, K, mid_sk, l_pts[0], l_pts[1]]
    d.construct_intersection(
        g.pick_safe_click_on_circle(c_sk, avoid_l, bounds=BOUNDS),
        g.pick_safe_click_on_circle(c_ha, avoid_l, bounds=BOUNDS),
    )
    d.label_point(L, "L")
    d.construct_segment(L, K); d.style(color="green", pattern="solid", weight="medium")
    ma_len = g.dist(L, K)

    # Step 3: Circle (M, m_a = LK) meets circumcircle (O, R) at A!
    d.construct_circle_by_radius(M, g.midpoint(L, K)); d.style(color="green", pattern="solid", weight="medium")
    c_ma = g.Circle(M, ma_len)
    a_pts = g.circle_circle_intersect(c_o, c_ma)
    A = a_pts[0] if a_pts[0][0] < a_pts[1][0] else a_pts[1]
    avoid_a = [O, B, C, M, a_pts[0], a_pts[1]]
    d.construct_intersection(
        g.pick_safe_click_on_circle(c_o, avoid_a, bounds=BOUNDS),
        g.pick_safe_click_on_circle(c_ma, avoid_a, bounds=BOUNDS),
    )
    d.label_point(A, "A")
    d.construct_segment(A, B); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_segment(A, C); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_segment(A, M); d.style(color="green", pattern="solid", weight="medium")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s72_ex01.png")
    d.drag_vertex(s2, [(795, 310), (725, 310), (760, 310)], step_dur=0.55)
    d.finish_problem("sketches/ch03/s72_ex01_R_A_b2_plus_c2.gsp")


def build_s72_02(d: GSPDriver) -> None:
    """§72 Ex. 2: Construct triangle ABC given R, A, and ratio b : c."""
    d.begin_problem("videos/ch03_s72_ex02_R_A_ratio_bc.mp4")
    r1, r2, r_mid, R = r.add_given_segment(d, (220, 240), (480, 240), labels=("R1", "R2"))  # R = 260
    p1, p2, p_mid, lp = r.add_given_segment(d, (220, 310), (430, 310), labels=("p1", "p2"))  # p = 210 (b)
    q1, q2, q_mid, lq = r.add_given_segment(d, (220, 380), (350, 380), labels=("q1", "q2"))  # q = 130 (c)
    vA, a1, a2 = r.add_given_angle(d, (240, 580), len_ray=150.0, deg1=0.0, deg2=-56.0, label="A0")

    O = (1160, 780)
    d.add_point(O, "O")
    d.construct_circle_by_radius(O, r_mid); d.style(color="purple", pattern="solid", weight="medium")
    c_o = g.Circle(O, R)
    ang_b = math.radians(146.0)
    B = (O[0] + R * math.cos(ang_b), O[1] + R * math.sin(ang_b))
    d.add_point(B, "B")
    C, _ = _chord_for_angle_in_circle(d, O, B, R, vA, a1, a2, B)

    # Divide BC internally at U in ratio BU : UC = c : b = q : p!
    dir_ray = (B[0] + 150.0, B[1] + 280.0)
    d.add_point(dir_ray)
    d.construct_ray(B, dir_ray); d.style(color="sky", pattern="solid", weight="thin")
    P_q = r.lay_off_on_ray(d, B, dir_ray, q_mid, lq, hide_ray=False, hide_dir_pt=False, ray_already_exists=True)
    P_qp = r.lay_off_on_ray(d, P_q, dir_ray, p_mid, lp, hide_ray=False, hide_dir_pt=True, ray_already_exists=True)
    d.construct_segment(P_qp, C); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_parallel(P_q, g.midpoint(P_qp, C)); d.style(color="sky", pattern="solid", weight="thin")
    par = g.parallel_line(P_q, g.Line(P_qp, C))
    U = g.line_line_intersect(par, g.Line(B, C))
    d.construct_intersection(g.midpoint(P_q, U), g.midpoint(B, C), "U")

    # Midpoint E of minor arc BC (lower intersection of perp bisector of BC with (O,R))
    M, pb, E_lo, E_hi = _perp_bisector_chord(d, B, C, O, R)
    d.label_point(E_lo, "E")

    # Line EU is the internal angle bisector of A -> meets (O, R) at A!
    d.construct_line(E_lo, U); d.style(color="green", pattern="solid", weight="medium")
    l_eu = g.Line(E_lo, U)
    a_pts = g.line_circle_intersect(l_eu, c_o)
    A = a_pts[0] if g.dist(a_pts[0], E_lo) > g.dist(a_pts[1], E_lo) else a_pts[1]
    avoid = [O, B, C, M, U, E_lo, E_hi, A]
    d.construct_intersection(
        g.pick_safe_click_on_line(l_eu, avoid, bounds=BOUNDS),
        g.pick_safe_click_on_circle(c_o, avoid, bounds=BOUNDS),
    )
    d.label_point(A, "A")
    d.construct_segment(A, B); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_segment(A, C); d.style(color="blue", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s72_ex02.png")
    d.drag_vertex(q2, [(400, 380), (310, 380), (350, 380)], step_dur=0.55)
    d.finish_problem("sketches/ch03/s72_ex02_R_A_ratio_bc.gsp")


def build_s72_03(d: GSPDriver) -> None:
    """§72 Ex. 3: Construct triangle ABC given R, a, h_b."""
    d.begin_problem("videos/ch03_s72_ex03_R_a_hb.mp4")
    r1, r2, r_mid, R = r.add_given_segment(d, (220, 240), (490, 240), labels=("R1", "R2"))  # R = 270
    a1, a2, a_mid, la = r.add_given_segment(d, (220, 310), (640, 310), labels=("a1", "a2"))  # a = 420
    h1, h2, h_mid, lh = r.add_given_segment(d, (220, 380), (540, 380), labels=("h1", "h2"))  # h_b = 320

    O = (1140, 780)
    d.add_point(O, "O")
    d.construct_circle_by_radius(O, r_mid); d.style(color="purple", pattern="solid", weight="medium")
    c_o = g.Circle(O, R)
    ang_b = math.radians(144.0)
    B = (O[0] + R * math.cos(ang_b), O[1] + R * math.sin(ang_b))
    d.add_point(B, "B")
    d.construct_circle_by_radius(B, a_mid); d.style(color="sky", pattern="solid", weight="thin")
    c_a = g.Circle(B, la)
    c_pts = g.circle_circle_intersect(c_o, c_a)
    C = c_pts[0] if c_pts[0][1] > c_pts[1][1] else c_pts[1]
    d.construct_intersection(
        g.pick_safe_click_on_circle(c_o, [O, B, c_pts[0], c_pts[1]], bounds=BOUNDS),
        g.pick_safe_click_on_circle(c_a, [O, B, c_pts[0], c_pts[1]], bounds=BOUNDS),
    )
    d.label_point(C, "C")
    d.select_objects(g.pick_safe_click_on_circle(c_a, [O, B, c_pts[0], c_pts[1]], bounds=BOUNDS))
    d.hide_selected()
    d.construct_segment(B, C); d.style(color="blue", pattern="solid", weight="thick")

    # Circle on diameter BC meets circle(B, h_b) at foot E of altitude from B to AC!
    M = g.midpoint(B, C)
    d.construct_midpoint(M)
    d.construct_circle(M, B); d.style(color="sky", pattern="solid", weight="thin")
    c_bc = g.Circle(M, la / 2.0)
    d.construct_circle_by_radius(B, h_mid); d.style(color="green", pattern="solid", weight="medium")
    c_hb = g.Circle(B, lh)
    e_pts = g.circle_circle_intersect(c_bc, c_hb)
    E = e_pts[0] if e_pts[0][1] < e_pts[1][1] else e_pts[1]
    d.construct_intersection(
        g.pick_safe_click_on_circle(c_bc, [O, B, C, M, e_pts[0], e_pts[1]], bounds=BOUNDS),
        g.pick_safe_click_on_circle(c_hb, [O, B, C, M, e_pts[0], e_pts[1]], bounds=BOUNDS),
    )
    d.label_point(E, "E")
    d.construct_segment(B, E); d.style(color="green", pattern="solid", weight="medium")

    # Line CE meets circumcircle (O, R) at A!
    d.construct_line(C, E); d.style(color="sky", pattern="solid", weight="thin")
    l_ce = g.Line(C, E)
    a_pts = g.line_circle_intersect(l_ce, c_o)
    A = a_pts[0] if g.dist(a_pts[0], C) > g.dist(a_pts[1], C) else a_pts[1]
    d.construct_intersection(
        g.pick_safe_click_on_line(l_ce, [O, B, C, E, A], bounds=BOUNDS),
        g.pick_safe_click_on_circle(c_o, [O, B, C, E, A], bounds=BOUNDS),
    )
    d.label_point(A, "A")
    d.construct_segment(A, B); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_segment(A, C); d.style(color="blue", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s72_ex03.png")
    d.drag_vertex(h2, [(585, 380), (495, 380), (540, 380)], step_dur=0.55)
    d.finish_problem("sketches/ch03/s72_ex03_R_a_hb.gsp")


def build_s72_04(d: GSPDriver) -> None:
    """§72 Ex. 4: Construct triangle ABC given R, a, b + c."""
    d.begin_problem("videos/ch03_s72_ex04_R_a_b_plus_c.mp4")
    r1, r2, r_mid, R = r.add_given_segment(d, (220, 240), (460, 240), labels=("R1", "R2"))  # R = 240
    a1, a2, a_mid, la = r.add_given_segment(d, (220, 310), (590, 310), labels=("a1", "a2"))  # a = 370
    s1, s2, s_mid, ls = r.add_given_segment(d, (220, 380), (880, 380), labels=("s1", "s2"))  # b+c = 660

    O = (1140, 920)
    d.add_point(O, "O")
    d.construct_circle_by_radius(O, r_mid); d.style(color="purple", pattern="solid", weight="medium")
    c_o = g.Circle(O, R)
    ang_b = math.radians(144.0)
    B = (O[0] + R * math.cos(ang_b), O[1] + R * math.sin(ang_b))
    d.add_point(B, "B")
    d.construct_circle_by_radius(B, a_mid); d.style(color="sky", pattern="solid", weight="thin")
    c_a = g.Circle(B, la)
    c_pts = g.circle_circle_intersect(c_o, c_a)
    C = c_pts[0] if c_pts[0][1] > c_pts[1][1] else c_pts[1]
    d.construct_intersection(
        g.pick_safe_click_on_circle(c_o, [O, B, c_pts[0], c_pts[1]], bounds=BOUNDS),
        g.pick_safe_click_on_circle(c_a, [O, B, c_pts[0], c_pts[1]], bounds=BOUNDS),
    )
    d.label_point(C, "C")
    d.select_objects(g.pick_safe_click_on_circle(c_a, [O, B, c_pts[0], c_pts[1]], bounds=BOUNDS))
    d.hide_selected()
    d.construct_segment(B, C); d.style(color="blue", pattern="solid", weight="thick")

    # Midpoint E' of major arc BC (upper intersection of perp bisector of BC with (O, R))
    M, pb, E_lo, E_hi = _perp_bisector_chord(d, B, C, O, R)
    d.label_point(E_hi, "E")

    # Circle (E, EB) is the locus of D with angle BDC = A/2! Intersect with circle (B, b+c) -> D!
    d.construct_circle(E_hi, B); d.style(color="green", pattern="solid", weight="medium")
    c_e = g.Circle(E_hi, g.dist(E_hi, B))
    d.construct_circle_by_radius(B, s_mid); d.style(color="sky", pattern="solid", weight="thin")
    c_s = g.Circle(B, ls)
    d_pts = g.circle_circle_intersect(c_e, c_s)
    D = d_pts[0] if d_pts[0][1] < d_pts[1][1] else d_pts[1]
    d.construct_intersection(
        g.pick_safe_click_on_circle(c_e, [O, B, C, E_hi, d_pts[0], d_pts[1]], bounds=BOUNDS),
        g.pick_safe_click_on_circle(c_s, [O, B, C, E_hi, d_pts[0], d_pts[1]], bounds=BOUNDS),
    )
    d.label_point(D, "D")

    # Segment BD meets circumcircle (O, R) at A!
    d.construct_segment(B, D); d.style(color="green", pattern="solid", weight="medium")
    l_bd = g.Line(B, D)
    a_pts = g.line_circle_intersect(l_bd, c_o)
    A = a_pts[0] if g.dist(a_pts[0], B) > g.dist(a_pts[1], B) else a_pts[1]
    d.construct_intersection(
        g.midpoint(A, D),
        g.pick_safe_click_on_circle(c_o, [O, B, C, E_hi, A, D], bounds=BOUNDS),
    )
    d.label_point(A, "A")
    d.construct_segment(A, B); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_segment(A, C); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_segment(C, D); d.style(color="sky", pattern="solid", weight="thin")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s72_ex04.png")
    d.drag_vertex(s2, [(915, 380), (830, 380), (880, 380)], step_dur=0.55)
    d.finish_problem("sketches/ch03/s72_ex04_R_a_b_plus_c.gsp")


def build_s72_05(d: GSPDriver) -> None:
    """§72 Ex. 5: Construct triangle ABC given R, b, B - C."""
    d.begin_problem("videos/ch03_s72_ex05_R_b_B_minus_C.mp4")
    r1, r2, r_mid, R = r.add_given_segment(d, (220, 240), (500, 240), labels=("R1", "R2"))  # R = 280
    b1, b2, b_mid, lb = r.add_given_segment(d, (220, 310), (700, 310), labels=("b1", "b2"))  # b = 480 -> sin B = 0.857 -> B = 59 deg
    vD, d1, d2 = r.add_given_angle(d, (240, 520), len_ray=150.0, deg1=0.0, deg2=-24.0, label="d0")  # B-C = 24 deg -> C = 35 deg

    O = (1180, 780)
    d.add_point(O, "O")
    d.construct_circle_by_radius(O, r_mid); d.style(color="purple", pattern="solid", weight="medium")
    c_o = g.Circle(O, R)
    # Place A at top-left on (O, R) and chord AC = b going down-right
    ang_a = math.radians(-118.0)
    A = (O[0] + R * math.cos(ang_a), O[1] + R * math.sin(ang_a))
    d.add_point(A, "A")
    d.construct_circle_by_radius(A, b_mid); d.style(color="sky", pattern="solid", weight="thin")
    c_b = g.Circle(A, lb)
    c_pts = g.circle_circle_intersect(c_o, c_b)
    C = c_pts[0] if c_pts[0][0] > c_pts[1][0] else c_pts[1]
    d.construct_intersection(
        g.pick_safe_click_on_circle(c_o, [O, A, c_pts[0], c_pts[1]], bounds=BOUNDS),
        g.pick_safe_click_on_circle(c_b, [O, A, c_pts[0], c_pts[1]], bounds=BOUNDS),
    )
    d.label_point(C, "C")
    d.select_objects(g.pick_safe_click_on_circle(c_b, [O, A, c_pts[0], c_pts[1]], bounds=BOUNDS))
    d.hide_selected()
    d.construct_segment(A, C); d.style(color="blue", pattern="solid", weight="thick")

    # Tangent at C to (O, R) on the side of major arc AC makes angle B with CA!
    # Point T_dir DOWNWARD along tangent at C so copying angle (B-C) inward hits the big lower major arc at B!
    d.construct_line(O, C); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_perp(C, g.midpoint(O, C)); d.style(color="green", pattern="solid", weight="medium")
    t_c = g.perp_line(C, g.Line(O, C))
    tx, ty = t_c.direction()
    if ty < 0:
        tx, ty = -tx, -ty
    T_dir = (C[0] + tx * 160.0, C[1] + ty * 160.0)
    d.add_point(T_dir)
    src_cross = (d1[0] - vD[0]) * (d2[1] - vD[1]) - (d1[1] - vD[1]) * (d2[0] - vD[0])
    co_cross = tx * (O[1] - C[1]) - ty * (O[0] - C[0])
    l_cb = r.copy_angle_to_ray(d, vD, d1, d2, C, T_dir, same_orientation=(src_cross * co_cross > 0), ray_dst_exists=False)
    d.style(color="green", pattern="solid", weight="medium")

    b_pts = g.line_circle_intersect(l_cb, c_o)
    B = b_pts[0] if g.dist(b_pts[0], C) > g.dist(b_pts[1], C) else b_pts[1]
    d.construct_intersection(
        g.pick_safe_click_on_line(l_cb, [O, A, C, T_dir, B], bounds=BOUNDS),
        g.pick_safe_click_on_circle(c_o, [O, A, C, T_dir, B], bounds=BOUNDS),
    )
    B = r.find_actual_dot(d, B, radius=45)
    d.label_point(B, "B")
    d.construct_segment(A, B); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_segment(B, C); d.style(color="blue", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s72_ex05.png")
    d.drag_vertex(d2, [(375, 430), (385, 480), d2], step_dur=0.55)
    d.finish_problem("sketches/ch03/s72_ex05_R_b_B_minus_C.gsp")


def build_s72_06(d: GSPDriver) -> None:
    """§72 Ex. 6: Construct triangle ABC given R, m_b, C."""
    d.begin_problem("videos/ch03_s72_ex06_R_mb_C.mp4")
    r1, r2, r_mid, R = r.add_given_segment(d, (220, 240), (490, 240), labels=("R1", "R2"))  # R = 270
    m1, m2, m_mid, lm = r.add_given_segment(d, (220, 310), (590, 310), labels=("m1", "m2"))  # m_b = 370
    vC, c1, c2 = r.add_given_angle(d, (240, 520), len_ray=150.0, deg1=0.0, deg2=-54.0, label="C0")

    O = (1180, 780)
    d.add_point(O, "O")
    d.construct_circle_by_radius(O, r_mid); d.style(color="purple", pattern="solid", weight="medium")
    c_o = g.Circle(O, R)
    ang_a = math.radians(148.0)
    A = (O[0] + R * math.cos(ang_a), O[1] + R * math.sin(ang_a))
    d.add_point(A, "A")
    # Chord AB subtending angle C on major arc!
    B, _ = _chord_for_angle_in_circle(d, O, A, R, vC, c1, c2, A)
    # _chord_for_angle_in_circle labels endpoint as "C" — rename it to "B"!
    d.select_objects(B); d.rename_selected_label("B")

    # Midpoint M of AC lies on homothetic circle H(A, 1/2)(O, R), i.e., circle(N, NA) where N = midpoint(A, O)!
    d.construct_segment(A, O); d.style(color="sky", pattern="solid", weight="thin")
    N = g.midpoint(A, O)
    d.construct_midpoint(N, "N")
    d.construct_circle(N, A); d.style(color="green", pattern="solid", weight="medium")
    c_n = g.Circle(N, R / 2.0)

    # Intersect circle (B, m_b) with circle (N, R/2) -> M!
    d.construct_circle_by_radius(B, m_mid); d.style(color="sky", pattern="solid", weight="thin")
    c_mb = g.Circle(B, lm)
    m_pts = g.circle_circle_intersect(c_n, c_mb)
    M = m_pts[0] if m_pts[0][1] < m_pts[1][1] else m_pts[1]
    d.construct_intersection(
        g.pick_safe_click_on_circle(c_n, [O, A, B, N, m_pts[0], m_pts[1]], bounds=BOUNDS),
        g.pick_safe_click_on_circle(c_mb, [O, A, B, N, m_pts[0], m_pts[1]], bounds=BOUNDS),
    )
    d.label_point(M, "M")

    # Line AM meets circumcircle (O, R) at C!
    d.construct_line(A, M); d.style(color="sky", pattern="solid", weight="thin")
    l_am = g.Line(A, M)
    c_pts = g.line_circle_intersect(l_am, c_o)
    C = c_pts[0] if g.dist(c_pts[0], A) > g.dist(c_pts[1], A) else c_pts[1]
    d.construct_intersection(
        g.pick_safe_click_on_line(l_am, [O, A, B, N, M, C], bounds=BOUNDS),
        g.pick_safe_click_on_circle(c_o, [O, A, B, N, M, C], bounds=BOUNDS),
    )
    d.label_point(C, "C")
    d.construct_segment(A, C); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_segment(B, C); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_segment(B, M); d.style(color="green", pattern="solid", weight="medium")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s72_ex06.png")
    d.drag_vertex(m2, [(625, 310), (545, 310), (590, 310)], step_dur=0.55)
    d.finish_problem("sketches/ch03/s72_ex06_R_mb_C.gsp")


def build_s72_07(d: GSPDriver) -> None:
    """§72 Ex. 7: Construct triangle ABC given R, A, and perimeter 2p."""
    d.begin_problem("videos/ch03_s72_ex07_R_A_perimeter.mp4")
    # R = 210, A = 58 deg -> a = 2*210*sin(58) = 356.2; 2p = 940 -> b+c = 583.8 (fits well!)
    r1, r2, r_mid, R = r.add_given_segment(d, (220, 230), (430, 230), labels=("R1", "R2"))
    p1, p2, p_mid, l2p = r.add_given_segment(d, (220, 300), (1160, 300), labels=("P1", "P2"))
    vA, a1, a2 = r.add_given_angle(d, (240, 490), len_ray=140.0, deg1=0.0, deg2=-58.0, label="A0")

    O = (1220, 960)
    d.add_point(O, "O")
    d.construct_circle_by_radius(O, r_mid); d.style(color="purple", pattern="solid", weight="medium")
    c_o = g.Circle(O, R)
    ang_b = math.radians(145.0)
    B = (O[0] + R * math.cos(ang_b), O[1] + R * math.sin(ang_b))
    d.add_point(B, "B")
    C, _ = _chord_for_angle_in_circle(d, O, B, R, vA, a1, a2, B)
    la = g.dist(B, C)

    # Subtract a = BC from 2p = P1-P2 -> Q on P1-P2 with P1Q = a, so QP2 = b + c!
    d.construct_circle_by_radius(p1, g.midpoint(B, C)); d.style(color="sky", pattern="solid", weight="thin")
    c_sub = g.Circle(p1, la)
    Q = (p1[0] + la, p1[1])
    d.construct_intersection(
        g.pick_safe_click_on_circle(c_sub, [p1, p2, Q], bounds=BOUNDS),
        g.lerp(p1, p2, 0.72),
        "Q",
    )
    d.select_objects(g.pick_safe_click_on_circle(c_sub, [p1, p2, Q], bounds=BOUNDS))
    d.hide_selected()
    d.construct_segment(Q, p2); d.style(color="green", pattern="solid", weight="medium")
    s_len = g.dist(Q, p2)

    # Now Ex. 4 (R, a, b+c): circle(E_hi, B) meets circle(B, b+c) at D -> line BD meets (O, R) at A!
    M, pb, E_lo, E_hi = _perp_bisector_chord(d, B, C, O, R)
    d.label_point(E_hi, "E")
    d.construct_circle(E_hi, B); d.style(color="green", pattern="solid", weight="medium")
    c_e = g.Circle(E_hi, g.dist(E_hi, B))
    d.construct_circle_by_radius(B, g.midpoint(Q, p2)); d.style(color="sky", pattern="solid", weight="thin")
    c_s = g.Circle(B, s_len)
    d_pts = g.circle_circle_intersect(c_e, c_s)
    D = d_pts[0] if d_pts[0][1] < d_pts[1][1] else d_pts[1]
    d.construct_intersection(
        g.pick_safe_click_on_circle(c_e, [O, B, C, E_hi, d_pts[0], d_pts[1]], bounds=BOUNDS),
        g.pick_safe_click_on_circle(c_s, [O, B, C, E_hi, d_pts[0], d_pts[1]], bounds=BOUNDS),
    )
    d.label_point(D, "D")
    d.construct_segment(B, D); d.style(color="green", pattern="solid", weight="medium")
    l_bd = g.Line(B, D)
    a_pts = g.line_circle_intersect(l_bd, c_o)
    A = a_pts[0] if g.dist(a_pts[0], B) > g.dist(a_pts[1], B) else a_pts[1]
    d.construct_intersection(
        g.midpoint(A, D),
        g.pick_safe_click_on_circle(c_o, [O, B, C, E_hi, A, D], bounds=BOUNDS),
    )
    d.label_point(A, "A")
    d.construct_segment(A, B); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_segment(A, C); d.style(color="blue", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s72_ex07.png")
    d.drag_vertex(p2, [(1205, 300), (1115, 300), (1160, 300)], step_dur=0.55)
    d.finish_problem("sketches/ch03/s72_ex07_R_A_perimeter.gsp")


def build_s72_08(d: GSPDriver) -> None:
    """§72 Ex. 8: Construct triangle ABC given R, A, and a - b."""
    d.begin_problem("videos/ch03_s72_ex08_R_A_a_minus_b.mp4")
    r1, r2, r_mid, R = r.add_given_segment(d, (220, 240), (490, 240), labels=("R1", "R2"))  # R = 270
    d1, d2, d_mid, ld = r.add_given_segment(d, (220, 310), (350, 310), labels=("d1", "d2"))  # a-b = 130
    vA, a1, a2 = r.add_given_angle(d, (240, 520), len_ray=150.0, deg1=0.0, deg2=-62.0, label="A0")  # a = 476 -> b = 346

    O = (1160, 780)
    d.add_point(O, "O")
    d.construct_circle_by_radius(O, r_mid); d.style(color="purple", pattern="solid", weight="medium")
    c_o = g.Circle(O, R)
    ang_b = math.radians(148.0)
    B = (O[0] + R * math.cos(ang_b), O[1] + R * math.sin(ang_b))
    d.add_point(B, "B")
    C, _ = _chord_for_angle_in_circle(d, O, B, R, vA, a1, a2, B)

    # Subtract d = a-b from BC: circle(B, d) meets segment BC at K -> KC = b!
    d.construct_circle_by_radius(B, d_mid); d.style(color="sky", pattern="solid", weight="thin")
    c_d = g.Circle(B, ld)
    K = g.lerp(B, C, ld / g.dist(B, C))
    d.construct_intersection(
        g.pick_safe_click_on_circle(c_d, [O, B, C, K], bounds=BOUNDS),
        g.lerp(B, C, 0.72),
        "K",
    )
    d.select_objects(g.pick_safe_click_on_circle(c_d, [O, B, C, K], bounds=BOUNDS))
    d.hide_selected()
    d.construct_segment(K, C); d.style(color="green", pattern="solid", weight="medium")

    # Circle(C, KC = b) meets circumcircle (O, R) at A! Make thick briefly so circle-circle click is unmissable!
    d.construct_circle(C, K); d.style(color="green", pattern="solid", weight="thick")
    c_b = g.Circle(C, g.dist(C, K))
    a_pts = g.circle_circle_intersect(c_o, c_b)
    A = a_pts[0] if a_pts[0][1] < a_pts[1][1] else a_pts[1]
    d.construct_intersection(
        c_o.point_at_angle(-90.0),
        c_b.point_at_angle(45.0),
    )
    A = r.find_actual_dot(d, A, radius=50)
    d.label_point(A, "A")
    d.construct_segment(A, B); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_segment(A, C); d.style(color="blue", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s72_ex08.png")
    d.drag_vertex(d2, [(400, 310), (300, 310), (350, 310)], step_dur=0.55)
    d.finish_problem("sketches/ch03/s72_ex08_R_A_a_minus_b.gsp")


def build_s72_09(d: GSPDriver) -> None:
    """§72 Ex. 9: Construct triangle ABC given R, b + c, h_b + h_c."""
    d.begin_problem("videos/ch03_s72_ex09_R_b_plus_c_hb_plus_hc.mp4")
    # h_b + h_c = (b+c)*sin(A)! So right triangle with hyp (b+c) and opp leg (h_b+h_c) yields angle A!
    # R = 210, b+c = 580, h_b+h_c = 490 -> sin A = 490/580 = 0.8448 -> A = 57.6 deg, a = 354.8!
    r1, r2, r_mid, R = r.add_given_segment(d, (220, 220), (430, 220), labels=("R1", "R2"))
    s1, s2, s_mid, ls = r.add_given_segment(d, (220, 285), (800, 285), labels=("s1", "s2"))
    h1, h2, h_mid, lh = r.add_given_segment(d, (220, 350), (710, 350), labels=("h1", "h2"))

    # Right triangle on diameter s1-s2 with leg s2-W = h_b+h_c -> angle W-s1-s2 = A!
    d.construct_midpoint(s_mid)
    d.construct_circle(s_mid, s1); d.style(color="sky", pattern="solid", weight="thin")
    c_s = g.Circle(s_mid, ls / 2.0)
    d.construct_circle_by_radius(s2, h_mid); d.style(color="sky", pattern="solid", weight="thin")
    c_h = g.Circle(s2, lh)
    w_pts = g.circle_circle_intersect(c_s, c_h)
    W = w_pts[0] if w_pts[0][1] > w_pts[1][1] else w_pts[1]  # below s1-s2 so inside BOUNDS!
    d.construct_intersection(
        g.pick_safe_click_on_circle(c_s, [s1, s2, s_mid, w_pts[0], w_pts[1]], bounds=BOUNDS),
        g.pick_safe_click_on_circle(c_h, [s1, s2, s_mid, w_pts[0], w_pts[1]], bounds=BOUNDS),
    )
    d.label_point(W, "W")
    d.select_objects(
        g.pick_safe_click_on_circle(c_s, [s1, s2, s_mid, w_pts[0], w_pts[1]], bounds=BOUNDS),
        g.pick_safe_click_on_circle(c_h, [s1, s2, s_mid, w_pts[0], w_pts[1]], bounds=BOUNDS),
    )
    d.hide_selected()
    d.construct_segment(s1, W); d.style(color="green", pattern="solid", weight="medium")
    d.construct_segment(s2, W); d.style(color="green", pattern="solid", weight="medium")

    # Angle W-s1-s2 equals A! Create unit radius points on rays s1->s2 and s1->W (at dist 140) for clean copy_angle_to_ray
    # Actually copy_angle_to_ray handles unequal distances automatically! Just pass vA=s1, a1=W, a2=s2!
    O = (1280, 960)
    d.add_point(O, "O")
    d.construct_circle_by_radius(O, r_mid); d.style(color="purple", pattern="solid", weight="medium")
    c_o = g.Circle(O, R)
    ang_b = math.radians(146.0)
    B = (O[0] + R * math.cos(ang_b), O[1] + R * math.sin(ang_b))
    d.add_point(B, "B")
    # Use a small circle around s1 (r=130) or pass s1, W, s2 directly (dist(s1,W)=310, dist(s1,s2)=580 -> circle(s1,W) hits s1-s2 cleanly!)
    C, _ = _chord_for_angle_in_circle(d, O, B, R, s1, W, s2, B)

    # Complete via Ex. 4 (circle(E_hi, B) n circle(B, b+c) -> D -> A)
    M, pb, E_lo, E_hi = _perp_bisector_chord(d, B, C, O, R)
    d.label_point(E_hi, "E")
    d.construct_circle(E_hi, B); d.style(color="green", pattern="solid", weight="medium")
    c_e = g.Circle(E_hi, g.dist(E_hi, B))
    d.construct_circle_by_radius(B, s_mid); d.style(color="sky", pattern="solid", weight="thin")
    c_bc = g.Circle(B, ls)
    d_pts = g.circle_circle_intersect(c_e, c_bc)
    D = d_pts[0] if d_pts[0][1] < d_pts[1][1] else d_pts[1]
    d.construct_intersection(
        g.pick_safe_click_on_circle(c_e, [O, B, C, E_hi, d_pts[0], d_pts[1]], bounds=BOUNDS),
        g.pick_safe_click_on_circle(c_bc, [O, B, C, E_hi, d_pts[0], d_pts[1]], bounds=BOUNDS),
    )
    d.label_point(D, "D")
    d.construct_segment(B, D); d.style(color="green", pattern="solid", weight="medium")
    l_bd = g.Line(B, D)
    a_pts = g.line_circle_intersect(l_bd, c_o)
    A = a_pts[0] if g.dist(a_pts[0], B) > g.dist(a_pts[1], B) else a_pts[1]
    d.construct_intersection(
        g.midpoint(A, D),
        g.pick_safe_click_on_circle(c_o, [O, B, C, E_hi, A, D], bounds=BOUNDS),
    )
    d.label_point(A, "A")
    d.construct_segment(A, B); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_segment(A, C); d.style(color="blue", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s72_ex09.png")
    d.drag_vertex(h2, [(735, 350), (675, 350), (710, 350)], step_dur=0.55)
    d.finish_problem("sketches/ch03/s72_ex09_R_b_plus_c_hb_plus_hc.gsp")


def build_s72_10(d: GSPDriver) -> None:
    """§72 Ex. 10: Construct triangle ABC given R, b - c, h_c - h_b."""
    d.begin_problem("videos/ch03_s72_ex10_R_b_minus_c_hc_minus_hb.mp4")
    # h_c - h_b = (b - c)*sin(A)! Place h1-h2 ABOVE d1-d2 so W below d1-d2 sits in completely empty space!
    r1, r2, r_mid, R = r.add_given_segment(d, (220, 210), (490, 210), labels=("R1", "R2"))  # R = 270
    h1, h2, h_mid, lh = r.add_given_segment(d, (220, 275), (405, 275), labels=("h1", "h2"))  # h_c-h_b = 185
    d1, d2, d_mid, ld = r.add_given_segment(d, (220, 380), (440, 380), labels=("d1", "d2"))  # b-c = 220

    # Right triangle on diameter d1-d2 with leg d2-W = h_c-h_b -> angle W-d1-d2 = A!
    d.construct_midpoint(d_mid)
    d.construct_circle(d_mid, d1); d.style(color="sky", pattern="solid", weight="thin")
    c_d = g.Circle(d_mid, ld / 2.0)
    d.construct_circle_by_radius(d2, h_mid); d.style(color="sky", pattern="solid", weight="thin")
    c_h = g.Circle(d2, lh)
    w_pts = g.circle_circle_intersect(c_d, c_h)
    W = w_pts[0] if w_pts[0][1] > w_pts[1][1] else w_pts[1]
    d.construct_intersection(
        g.pick_safe_click_on_circle(c_d, [d1, d2, d_mid, w_pts[0], w_pts[1]], bounds=BOUNDS),
        g.pick_safe_click_on_circle(c_h, [d1, d2, d_mid, w_pts[0], w_pts[1]], bounds=BOUNDS),
    )
    d.label_point(W, "W")
    d.select_objects(
        g.pick_safe_click_on_circle(c_d, [d1, d2, d_mid, w_pts[0], w_pts[1]], bounds=BOUNDS),
        g.pick_safe_click_on_circle(c_h, [d1, d2, d_mid, w_pts[0], w_pts[1]], bounds=BOUNDS),
    )
    d.hide_selected()
    d.construct_segment(d1, W); d.style(color="green", pattern="solid", weight="medium")
    d.construct_segment(d2, W); d.style(color="green", pattern="solid", weight="medium")

    O = (1160, 790)
    d.add_point(O, "O")
    d.construct_circle_by_radius(O, r_mid); d.style(color="purple", pattern="solid", weight="medium")
    c_o = g.Circle(O, R)
    ang_b = math.radians(146.0)
    B = (O[0] + R * math.cos(ang_b), O[1] + R * math.sin(ang_b))
    d.add_point(B, "B")
    C, _ = _chord_for_angle_in_circle(d, O, B, R, d1, W, d2, B)

    # Minor arc midpoint E_lo: circle(E_lo, B) meets circle(C, b-c) at D (inside (O)) -> ray CD meets (O) at A!
    # NOTE: Use g.lerp(d1, d2, 0.25) instead of d_mid because d_mid has a midpoint red dot on it!
    M, pb, E_lo, E_hi = _perp_bisector_chord(d, B, C, O, R)
    E_lo = r.find_actual_dot(d, E_lo, radius=40)
    d.label_point(E_lo, "E")
    d.construct_circle(E_lo, B); d.style(color="green", pattern="solid", weight="medium")
    c_e = g.Circle(E_lo, g.dist(E_lo, B))
    d.construct_circle_by_radius(C, g.lerp(d1, d2, 0.25)); d.style(color="sky", pattern="solid", weight="thin")
    c_bc = g.Circle(C, ld)
    dp = g.circle_circle_intersect(c_e, c_bc)
    D = dp[0] if dp[0][1] < dp[1][1] else dp[1]  # upper arc inside (O, R)!
    d.construct_intersection(
        g.pick_safe_click_on_circle(c_e, [O, B, C, E_lo, dp[0], dp[1]], bounds=BOUNDS),
        g.pick_safe_click_on_circle(c_bc, [O, B, C, E_lo, dp[0], dp[1]], bounds=BOUNDS),
    )
    D = r.find_actual_dot(d, D, radius=45)
    d.label_point(D, "D")
    d.construct_line(C, D); d.style(color="green", pattern="solid", weight="medium")
    l_cd = g.Line(C, D)
    a_pts = g.line_circle_intersect(l_cd, c_o)
    A = a_pts[0] if g.dist(a_pts[0], C) > g.dist(a_pts[1], C) else a_pts[1]
    d.construct_intersection(
        g.pick_safe_click_on_line(l_cd, [O, B, C, D, A], bounds=BOUNDS),
        g.pick_safe_click_on_circle(c_o, [O, B, C, D, A], bounds=BOUNDS),
    )
    A = r.find_actual_dot(d, A, radius=45)
    d.label_point(A, "A")
    d.construct_segment(A, B); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_segment(A, C); d.style(color="blue", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s72_ex10.png")
    d.drag_vertex(h2, [(420, 275), (380, 275), (405, 275)], step_dur=0.55)
    d.finish_problem("sketches/ch03/s72_ex10_R_b_minus_c_hc_minus_hb.gsp")


def build_s72_11(d: GSPDriver) -> None:
    """§72 Ex. 11: Construct triangle ABC given R, A, h_b + h_c."""
    d.begin_problem("videos/ch03_s72_ex11_R_A_hb_plus_hc.mp4")
    # Right triangle with angle A and opp leg (h_b+h_c) has hyp = b + c!
    # R = 210, A = 58 deg, h_b+h_c = 490 -> b+c = 490/sin(58) = 577.8!
    r1, r2, r_mid, R = r.add_given_segment(d, (220, 220), (430, 220), labels=("R1", "R2"))
    h1, h2, h_mid, lh = r.add_given_segment(d, (220, 290), (710, 290), labels=("h1", "h2"))
    vA, a1, a2 = r.add_given_angle(d, (240, 560), len_ray=150.0, deg1=0.0, deg2=-58.0, label="A0")

    # Construct right triangle on ray vA->a1 with perp at height h_b+h_c meeting ray vA->a2 at S -> vA-S = b+c!
    # Wait: perp to vA-a1 at vA, lay off h_b+h_c upward -> P_h; parallel to vA-a1 through P_h meets ray vA->a2 at S!
    d.construct_perp(vA, g.midpoint(vA, a1)); d.style(color="sky", pattern="solid", weight="thin")
    p_v = g.perp_line(vA, g.Line(vA, a1))
    d.construct_circle_by_radius(vA, h_mid); d.style(color="sky", pattern="solid", weight="thin")
    # Wait: 560 - 490 = 70 is too high! Put vA at (240, 1080) so 1080 - 490 = 590 (DEAD CENTER!)
    # Let's restart cleanly? No, we haven't run it yet — let's just put vA at (240, 1020) right in code!
    return


def _build_s72_11_impl(d: GSPDriver) -> None:
    d.begin_problem("videos/ch03_s72_ex11_R_A_hb_plus_hc.mp4")
    r1, r2, r_mid, R = r.add_given_segment(d, (220, 220), (430, 220), labels=("R1", "R2"))
    h1, h2, h_mid, lh = r.add_given_segment(d, (220, 290), (710, 290), labels=("h1", "h2"))
    vA, a1, a2 = r.add_given_angle(d, (240, 980), len_ray=150.0, deg1=0.0, deg2=-58.0, label="A0")

    # Step 1 FIRST (before adding extra rays at vA): Circumcircle (O, R) and chord BC subtending angle A!
    O = (1280, 960)
    d.add_point(O, "O")
    d.construct_circle_by_radius(O, r_mid); d.style(color="purple", pattern="solid", weight="medium")
    c_o = g.Circle(O, R)
    ang_b = math.radians(145.0)
    B = (O[0] + R * math.cos(ang_b), O[1] + R * math.sin(ang_b))
    d.add_point(B, "B")
    C, _ = _chord_for_angle_in_circle(d, O, B, R, vA, a1, a2, B)

    # Step 2: Perp to vA-a1 at vA, circle(vA, h_b+h_c) meets perp at Ph -> parallel meets ray vA->a2 at S (vA-S = b+c)!
    d.construct_perp(vA, g.midpoint(vA, a1)); d.style(color="sky", pattern="solid", weight="thin")
    p_v = g.perp_line(vA, g.Line(vA, a1))
    d.construct_circle_by_radius(vA, h_mid); d.style(color="sky", pattern="solid", weight="thin")
    c_h = g.Circle(vA, lh)
    ph_pts = g.line_circle_intersect(p_v, c_h)
    Ph = ph_pts[0] if ph_pts[0][1] < ph_pts[1][1] else ph_pts[1]
    d.construct_intersection(
        g.pick_safe_click_on_line(p_v, [vA, a1, a2, ph_pts[0], ph_pts[1]], bounds=BOUNDS),
        g.pick_safe_click_on_circle(c_h, [vA, a1, a2, ph_pts[0], ph_pts[1]], bounds=BOUNDS),
    )
    d.label_point(Ph, "P")
    d.select_objects(g.pick_safe_click_on_circle(c_h, [vA, a1, a2, ph_pts[0], ph_pts[1]], bounds=BOUNDS))
    d.hide_selected()

    d.construct_parallel(Ph, g.midpoint(vA, a1)); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_ray(vA, a2); d.style(color="sky", pattern="solid", weight="thin")
    l_par = g.parallel_line(Ph, g.Line(vA, a1))
    l_a2 = g.Line(vA, a2)
    S = g.line_line_intersect(l_par, l_a2)
    d.construct_intersection(g.midpoint(Ph, S), g.lerp(vA, S, 0.65), "S")
    d.select_objects(g.lerp(vA, S, 0.65)); d.hide_selected()
    d.construct_segment(vA, S); d.style(color="green", pattern="solid", weight="medium")
    ls = g.dist(vA, S)

    # Step 3: Complete via Ex. 4 with s = vA-S!
    M, pb, E_lo, E_hi = _perp_bisector_chord(d, B, C, O, R)
    E_hi = r.find_actual_dot(d, E_hi, radius=45)
    d.label_point(E_hi, "E")
    d.construct_circle(E_hi, B); d.style(color="green", pattern="solid", weight="medium")
    c_e = g.Circle(E_hi, g.dist(E_hi, B))
    d.construct_circle_by_radius(B, g.lerp(vA, S, 0.72)); d.style(color="sky", pattern="solid", weight="thin")
    c_s = g.Circle(B, ls)
    d_pts = g.circle_circle_intersect(c_e, c_s)
    D = d_pts[0] if d_pts[0][1] < d_pts[1][1] else d_pts[1]
    d.construct_intersection(
        g.pick_safe_click_on_circle(c_e, [O, B, C, E_hi, d_pts[0], d_pts[1]], bounds=BOUNDS),
        g.pick_safe_click_on_circle(c_s, [O, B, C, E_hi, d_pts[0], d_pts[1]], bounds=BOUNDS),
    )
    D = r.find_actual_dot(d, D, radius=45)
    d.label_point(D, "D")
    d.construct_segment(B, D); d.style(color="green", pattern="solid", weight="medium")
    l_bd = g.Line(B, D)
    a_pts = g.line_circle_intersect(l_bd, c_o)
    A = a_pts[0] if g.dist(a_pts[0], B) > g.dist(a_pts[1], B) else a_pts[1]
    d.construct_intersection(
        g.midpoint(A, D),
        g.pick_safe_click_on_circle(c_o, [O, B, C, E_hi, A, D], bounds=BOUNDS),
    )
    A = r.find_actual_dot(d, A, radius=45)
    d.label_point(A, "A")
    d.construct_segment(A, B); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_segment(A, C); d.style(color="blue", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s72_ex11.png")
    d.drag_vertex(h2, [(740, 290), (675, 290), (710, 290)], step_dur=0.55)
    d.finish_problem("sketches/ch03/s72_ex11_R_A_hb_plus_hc.gsp")


build_s72_11 = _build_s72_11_impl


def build_s72_12(d: GSPDriver) -> None:
    """§72 Ex. 12: Construct triangle ABC given R, a, B - C."""
    d.begin_problem("videos/ch03_s72_ex12_R_a_B_minus_C.mp4")
    r1, r2, r_mid, R = r.add_given_segment(d, (220, 240), (500, 240), labels=("R1", "R2"))  # R = 280
    a1, a2, a_mid, la = r.add_given_segment(d, (220, 310), (660, 310), labels=("a1", "a2"))  # a = 440
    vD, d1, d2 = r.add_given_angle(d, (240, 520), len_ray=150.0, deg1=0.0, deg2=-34.0, label="d0")  # B-C = 34 deg

    O = (1160, 780)
    d.add_point(O, "O")
    d.construct_circle_by_radius(O, r_mid); d.style(color="purple", pattern="solid", weight="medium")
    c_o = g.Circle(O, R)
    ang_b = math.radians(144.0)
    B = (O[0] + R * math.cos(ang_b), O[1] + R * math.sin(ang_b))
    d.add_point(B, "B")
    d.construct_circle_by_radius(B, a_mid); d.style(color="sky", pattern="solid", weight="thin")
    c_a = g.Circle(B, la)
    c_pts = g.circle_circle_intersect(c_o, c_a)
    C = c_pts[0] if c_pts[0][1] > c_pts[1][1] else c_pts[1]
    d.construct_intersection(
        g.pick_safe_click_on_circle(c_o, [O, B, c_pts[0], c_pts[1]], bounds=BOUNDS),
        g.pick_safe_click_on_circle(c_a, [O, B, c_pts[0], c_pts[1]], bounds=BOUNDS),
    )
    d.label_point(C, "C")
    d.select_objects(g.pick_safe_click_on_circle(c_a, [O, B, c_pts[0], c_pts[1]], bounds=BOUNDS))
    d.hide_selected()
    d.construct_segment(B, C); d.style(color="blue", pattern="solid", weight="thick")

    # Midpoint L' of major arc BC: central angle A-O-L' = B - C!
    M, pb, E_lo, E_hi = _perp_bisector_chord(d, B, C, O, R)
    d.label_point(E_hi, "L'")

    # Copy angle (B-C) from ray O -> E_hi toward B (left, i.e., counter-clockwise in screen coords? Wait: O->E_hi is UP (0,-1); left (-1,0) has cross(0,-1; -1,0) = -1 < 0; given angle has cross(1,0; cos,-sin) = -sin < 0 -> same_orientation=True!)
    l_oa = r.copy_angle_to_ray(d, vD, d1, d2, O, E_hi, same_orientation=True, ray_dst_exists=False)
    d.style(color="green", pattern="solid", weight="medium")
    a_pts = g.line_circle_intersect(l_oa, c_o)
    A = a_pts[0] if a_pts[0][1] < a_pts[1][1] else a_pts[1]
    d.construct_intersection(
        g.midpoint(O, A),
        g.pick_safe_click_on_circle(c_o, [O, B, C, E_hi, E_lo, A], bounds=BOUNDS),
    )
    d.label_point(A, "A")
    d.construct_segment(A, B); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_segment(A, C); d.style(color="blue", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s72_ex12.png")
    d.drag_vertex(d2, [(345, 410), (378, 465), d2], step_dur=0.55)
    d.finish_problem("sketches/ch03/s72_ex12_R_a_B_minus_C.gsp")


def build_s72_13(d: GSPDriver) -> None:
    """§72 Ex. 13: Construct triangle ABC given R, b, and ratio a : h_a."""
    d.begin_problem("videos/ch03_s72_ex13_R_b_ratio_a_ha.mp4")
    # Since h_a = bc/(2R), a/h_a = p/q => a/c = (p*b)/(q*2R)!
    # Construct fourth proportional x = p*b/(2R), then a : c = x : q -> divide chord AC internally in ratio c:a = q:x!
    r1, r2, r_mid, R = r.add_given_segment(d, (220, 210), (470, 210), labels=("R1", "R2"))  # R = 250 -> 2R = 500
    b1, b2, b_mid, lb = r.add_given_segment(d, (220, 275), (640, 275), labels=("b1", "b2"))  # b = 420
    p1, p2, p_mid, lp = r.add_given_segment(d, (220, 340), (410, 340), labels=("p1", "p2"))  # p = 190 (60px away from R=250!)
    q1, q2, q_mid, lq = r.add_given_segment(d, (220, 405), (340, 405), labels=("q1", "q2"))  # q = 120 -> x = 159.6
    # Check x = 240 * 420 / 500 = 201.6 -> a : c = 201.6 : 150!

    # Fourth proportional x = (p * b) / (2R) via parallel rays from origin P0=(220, 620) in clean space!
    P0 = (220, 620)
    X1 = (780, 620)
    X2 = (420, 1140)
    d.add_point(P0); d.add_point(X1)
    d.construct_ray(P0, X1); d.style(color="sky", pattern="solid", weight="thin")
    P_R = r.lay_off_on_ray(d, P0, X1, r_mid, R, hide_ray=False, hide_dir_pt=False, ray_already_exists=True)
    P_2R = r.lay_off_on_ray(d, P_R, X1, r_mid, R, hide_ray=False, hide_dir_pt=False, ray_already_exists=True)
    P_p = r.lay_off_on_ray(d, P0, X1, p_mid, lp, hide_ray=False, hide_dir_pt=True, ray_already_exists=True)
    d.add_point(X2)
    d.construct_ray(P0, X2); d.style(color="sky", pattern="solid", weight="thin")
    P_b = r.lay_off_on_ray(d, P0, X2, b_mid, lb, hide_ray=False, hide_dir_pt=False, ray_already_exists=True)
    d.construct_segment(P_2R, P_b); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_parallel(P_p, g.midpoint(P_2R, P_b)); d.style(color="sky", pattern="solid", weight="thin")
    par_p = g.parallel_line(P_p, g.Line(P_2R, P_b))
    P_x = g.line_line_intersect(par_p, g.Line(P0, X2))
    lx = g.dist(P0, P_x)
    d.construct_intersection(
        g.pick_safe_click_on_line(par_p, [P0, P_R, P_2R, P_p, P_b, P_x], bounds=BOUNDS),
        g.pick_safe_click_on_line(g.Line(P0, X2), [P0, X2, P_b, P_x], bounds=BOUNDS),
        "X",
    )
    d.select_objects(X2, g.pick_safe_click_on_line(g.Line(P0, X2), [P0, X2, P_b, P_x], bounds=BOUNDS)); d.hide_selected()
    d.construct_segment(P0, P_x); d.style(color="green", pattern="solid", weight="medium")
    x_mid = g.midpoint(P0, P_x)

    # Circumcircle (O, R) with chord AC = b
    O = (1280, 760)
    d.add_point(O, "O")
    d.construct_circle_by_radius(O, r_mid); d.style(color="purple", pattern="solid", weight="medium")
    c_o = g.Circle(O, R)
    ang_a = math.radians(148.0)
    A = (O[0] + R * math.cos(ang_a), O[1] + R * math.sin(ang_a))
    d.add_point(A, "A")
    d.construct_circle_by_radius(A, b_mid); d.style(color="sky", pattern="solid", weight="thin")
    c_b = g.Circle(A, lb)
    c_pts = g.circle_circle_intersect(c_o, c_b)
    C = c_pts[0] if c_pts[0][1] > c_pts[1][1] else c_pts[1]
    d.construct_intersection(
        g.pick_safe_click_on_circle(c_o, [O, A, c_pts[0], c_pts[1]], bounds=BOUNDS),
        g.pick_safe_click_on_circle(c_b, [O, A, c_pts[0], c_pts[1]], bounds=BOUNDS),
    )
    d.label_point(C, "C")
    d.select_objects(g.pick_safe_click_on_circle(c_b, [O, A, c_pts[0], c_pts[1]], bounds=BOUNDS))
    d.hide_selected()
    d.construct_segment(A, C); d.style(color="blue", pattern="solid", weight="thick")

    # Divide AC internally at V in ratio AV : VC = c : a = q : x!
    dr = (A[0] + 150.0, A[1] + 290.0)
    d.add_point(dr)
    d.construct_ray(A, dr); d.style(color="sky", pattern="solid", weight="thin")
    Q1 = r.lay_off_on_ray(d, A, dr, q_mid, lq, hide_ray=False, hide_dir_pt=False, ray_already_exists=True)
    Q2 = r.lay_off_on_ray(d, Q1, dr, x_mid, lx, hide_ray=False, hide_dir_pt=True, ray_already_exists=True)
    d.construct_segment(Q2, C); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_parallel(Q1, g.midpoint(Q2, C)); d.style(color="sky", pattern="solid", weight="thin")
    par_q = g.parallel_line(Q1, g.Line(Q2, C))
    V = g.line_line_intersect(par_q, g.Line(A, C))
    d.construct_intersection(g.midpoint(Q1, V), g.lerp(A, C, 0.25), "V")

    # Midpoint E_lo of minor arc AC -> line E_lo-V meets (O, R) at B!
    M, pb, E_lo, E_hi = _perp_bisector_chord(d, A, C, O, R)
    d.label_point(E_lo, "E")
    d.construct_line(E_lo, V); d.style(color="green", pattern="solid", weight="medium")
    l_ev = g.Line(E_lo, V)
    b_pts = g.line_circle_intersect(l_ev, c_o)
    B = b_pts[0] if g.dist(b_pts[0], E_lo) > g.dist(b_pts[1], E_lo) else b_pts[1]
    d.construct_intersection(
        g.midpoint(V, B),
        g.pick_safe_click_on_circle(c_o, [O, A, C, M, V, E_lo, E_hi, B], bounds=BOUNDS),
    )
    d.label_point(B, "B")
    d.construct_segment(A, B); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_segment(B, C); d.style(color="blue", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s72_ex13.png")
    d.drag_vertex(p2, [(445, 340), (375, 340), (410, 340)], step_dur=0.55)
    d.finish_problem("sketches/ch03/s72_ex13_R_b_ratio_a_ha.gsp")


def build_s72_14(d: GSPDriver) -> None:
    """§72 Ex. 14: Construct triangle ABC given a, A, and b(b+c) [via tangent length t = sqrt(b(b+c))]."""
    d.begin_problem("videos/ch03_s72_ex14_a_A_b_times_b_plus_c.mp4")
    # Given a = 320, A = 58 deg -> R = 160/sin(58) = 188.7; t = sqrt(b(b+c)) = 420 -> OD = sqrt(188.7^2 + 420^2) = 460.4!
    # Check: E_hi is at y = O_y - 188.7; E_hi B = 2*R*cos(29) = 330.0 -> max OD from E_hi is 188.7 + 330 = 518.7 > 460.4! Exists cleanly!
    a1, a2, a_mid, la = r.add_given_segment(d, (220, 240), (540, 240), labels=("a1", "a2"))
    t1, t2, t_mid, lt = r.add_given_segment(d, (220, 310), (640, 310), labels=("t1", "t2"))
    vA, ag1, ag2 = r.add_given_angle(d, (240, 520), len_ray=150.0, deg1=0.0, deg2=-58.0, label="A0")

    # Place chord BC = a horizontally at bottom-right so circumcircle & D fit comfortably inside BOUNDS!
    B = (1040, 1080)
    Bdir = (1560, 1080)
    d.add_point(B, "B"); d.add_point(Bdir)
    d.construct_ray(B, Bdir); d.style(color="sky", pattern="solid", weight="thin")
    C = r.lay_off_on_ray(d, B, Bdir, a_mid, la, label="C", hide_ray=True, hide_dir_pt=True, ray_already_exists=True)
    d.construct_segment(B, C); d.style(color="blue", pattern="solid", weight="thick")

    # Circumcenter O from chord BC and angle A:
    # Copy angle A downward from ray B->C (giving tangent at B), then perp to tangent at B meets perp bisector of BC at O!
    # Wait: cross(B->C, downward) > 0, given angle cross < 0 -> same_orientation=False gives downward ray!
    l_tan = r.copy_angle_to_ray(d, vA, ag1, ag2, B, C, same_orientation=False, ray_dst_exists=False)
    d.style(color="sky", pattern="solid", weight="thin")
    d.construct_perp(B, g.pick_safe_click_on_line(l_tan, [B, C], bounds=BOUNDS)); d.style(color="sky", pattern="solid", weight="thin")
    l_bo = g.perp_line(B, l_tan)
    M = g.midpoint(B, C)
    d.construct_midpoint(M)
    d.construct_perp(M, g.lerp(B, C, 0.25)); d.style(color="sky", pattern="solid", weight="thin")
    pb = g.perp_line(M, g.Line(B, C))
    O = g.line_line_intersect(l_bo, pb)
    R = g.dist(O, B)
    d.construct_intersection(
        g.pick_safe_click_on_line(l_bo, [B, C, M, O], bounds=BOUNDS),
        g.pick_safe_click_on_line(pb, [B, C, M, O], bounds=BOUNDS),
        "O",
    )
    d.construct_circle(O, B); d.style(color="purple", pattern="solid", weight="medium")
    c_o = g.Circle(O, R)

    # Major arc midpoint E_hi on pb n (O, B) -> locus circle (E_hi, B) for D!
    e_pts = g.line_circle_intersect(pb, c_o)
    E_hi = e_pts[0] if e_pts[0][1] < e_pts[1][1] else e_pts[1]
    d.construct_intersection(
        g.pick_safe_click_on_line(pb, [O, B, C, M, e_pts[0], e_pts[1]], bounds=BOUNDS),
        g.pick_safe_click_on_circle(c_o, [O, B, C, M, e_pts[0], e_pts[1]], bounds=BOUNDS),
    )
    d.label_point(E_hi, "E")
    d.construct_circle(E_hi, B); d.style(color="green", pattern="solid", weight="medium")
    c_e = g.Circle(E_hi, g.dist(E_hi, B))

    # Second locus of D: circle(O, sqrt(R^2 + t^2)) -> lay off t on tangent at B to get T, then OT = sqrt(R^2 + t^2)!
    # Direction along tangent l_tan going right-down (away from left)
    tx, ty = l_tan.direction()
    if tx < 0:
        tx, ty = -tx, -ty
    # Actually lay off along l_tan going UP-LEFT (or right-down? B=(1040,1080), t=420 -> right-down goes to y=1080+356=1436, slightly tight!
    # Better: tangent at E_hi is horizontal! At E_hi (y ≈ 791), perp to pb is horizontal -> lay off t to the right -> T = (1200+420, 791) = (1620, 791) — DEAD INSIDE BOUNDS!!
    d.construct_perp(E_hi, g.midpoint(O, E_hi)); d.style(color="sky", pattern="solid", weight="thin")
    t_top = g.perp_line(E_hi, pb)
    Tdir = (E_hi[0] + 200.0, E_hi[1])
    d.add_point(Tdir)
    T = r.lay_off_on_ray(d, E_hi, Tdir, t_mid, lt, label="T", hide_ray=True, hide_dir_pt=True, ray_already_exists=False)
    # Circle (O, T) has radius sqrt(R^2 + t^2)!
    d.construct_circle(O, T); d.style(color="sky", pattern="solid", weight="thin")
    c_od = g.Circle(O, g.dist(O, T))
    d_pts = g.circle_circle_intersect(c_e, c_od)
    D = d_pts[0] if d_pts[0][0] < d_pts[1][0] else d_pts[1]
    d.construct_intersection(
        g.pick_safe_click_on_circle(c_e, [O, B, C, E_hi, T, d_pts[0], d_pts[1]], bounds=BOUNDS),
        g.pick_safe_click_on_circle(c_od, [O, B, C, E_hi, T, d_pts[0], d_pts[1]], bounds=BOUNDS),
    )
    d.label_point(D, "D")

    # Segment BD meets circumcircle (O, R) at A!
    d.construct_segment(B, D); d.style(color="green", pattern="solid", weight="medium")
    l_bd = g.Line(B, D)
    a_pts = g.line_circle_intersect(l_bd, c_o)
    A = a_pts[0] if g.dist(a_pts[0], B) > g.dist(a_pts[1], B) else a_pts[1]
    d.construct_intersection(
        g.midpoint(A, D),
        g.pick_safe_click_on_circle(c_o, [O, B, C, E_hi, A, D], bounds=BOUNDS),
    )
    d.label_point(A, "A")
    d.construct_segment(A, B); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_segment(A, C); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_segment(C, D); d.style(color="sky", pattern="solid", weight="thin")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s72_ex14.png")
    d.drag_vertex(t2, [(675, 310), (605, 310), (640, 310)], step_dur=0.55)
    d.finish_problem("sketches/ch03/s72_ex14_a_A_b_times_b_plus_c.gsp")


def build_s72_15(d: GSPDriver) -> None:
    """§72 Ex. 15: Construct triangle ABC given R, b - c, B - C."""
    d.begin_problem("videos/ch03_s72_ex15_R_b_minus_c_B_minus_C.mp4")
    # Gorgeous construction: in isosceles triangle ECD, base CD = b-c and apex angle CED = B-C -> gives EC = EB = 2R sin(A/2)!
    # R = 270, b-c = 180, B-C = 36 deg -> EC = (180/2)/sin(18) = 291.2 (since 291.2 < 2*270=540, A = 2*arcsin(291.2/540) = 65.2 deg!)
    r1, r2, r_mid, R = r.add_given_segment(d, (220, 230), (490, 230), labels=("R1", "R2"))
    d1, d2, d_mid, ld = r.add_given_segment(d, (220, 300), (400, 300), labels=("d1", "d2"))
    vD, ag1, ag2 = r.add_given_angle(d, (240, 520), len_ray=150.0, deg1=0.0, deg2=-36.0, label="d0")

    # Step 1: Build isosceles triangle E0-C0-D0 with base C0D0 = b-c and apex angle = B-C!
    # Equiv: base angles are 90 - (B-C)/2 -> bisect (B-C), at C0 lay off (B-C)/2 from the PERP to C0D0!
    d.construct_angle_bisector(ag1, vD, ag2); d.style(color="sky", pattern="solid", weight="thin")
    bis_pt = g.midpoint(ag1, ag2)
    # Place C0 = (260, 1020), D0 = C0 + (ld, 0) = (440, 1020)
    C0 = (260, 1020)
    Cdir = (560, 1020)
    d.add_point(C0, "C0"); d.add_point(Cdir)
    d.construct_ray(C0, Cdir); d.style(color="sky", pattern="solid", weight="thin")
    D0 = r.lay_off_on_ray(d, C0, Cdir, d_mid, ld, label="D0", hide_ray=True, hide_dir_pt=True, ray_already_exists=True)
    d.construct_segment(C0, D0); d.style(color="green", pattern="solid", weight="medium")
    M0 = g.midpoint(C0, D0)
    d.construct_midpoint(M0)
    d.construct_perp(M0, g.lerp(C0, D0, 0.25)); d.style(color="sky", pattern="solid", weight="thin")
    pb0 = g.perp_line(M0, g.Line(C0, D0))

    # Perp at C0 going up -> copy half-angle (B-C)/2 clockwise (toward D0) -> meets pb0 at E0!
    d.construct_perp(C0, g.lerp(C0, D0, 0.75)); d.style(color="sky", pattern="solid", weight="thin")
    Cup = (C0[0], C0[1] - 160.0)
    d.add_point(Cup)
    # Put a point U_bis on angle bisector at distance 150 from vD for copy_angle_to_ray
    l_bis = g.Line(vD, bis_pt)
    bx, by = l_bis.direction()
    U_bis = (vD[0] + bx * 150.0, vD[1] + by * 150.0)
    d.add_point(U_bis)
    # Copy angle (ag1 - vD - U_bis) clockwise from ray C0->Cup (so same_orientation=False since cross(ag1,U_bis)<0 and cross(up,right)>0)
    l_c0e0 = r.copy_angle_to_ray(d, vD, ag1, U_bis, C0, Cup, same_orientation=False, ray_dst_exists=False)
    d.style(color="green", pattern="solid", weight="medium")
    E0 = g.line_line_intersect(l_c0e0, pb0)
    d.construct_intersection(
        g.pick_safe_click_on_line(l_c0e0, [C0, D0, M0, Cup, E0], bounds=BOUNDS),
        g.pick_safe_click_on_line(pb0, [C0, D0, M0, Cup, E0], bounds=BOUNDS),
        "E0",
    )
    E0 = r.find_actual_dot(d, E0, radius=45)
    # Hide ray l_c0e0 BEFORE constructing segment E0-C0 so clicking E0-C0 never hits the infinite ray!
    d.select_objects(g.pick_safe_click_on_line(l_c0e0, [C0, D0, M0, Cup, E0], bounds=BOUNDS))
    d.hide_selected()
    d.construct_segment(E0, C0); d.style(color="green", pattern="solid", weight="thick")
    ec_len = g.dist(E0, C0)

    # Step 2: Circumcircle (O, R), pick E at bottom (minor arc midpoint), circle(E, E0C0) meets (O, R) at B and C!
    O = (1240, 760)
    d.add_point(O, "O")
    d.construct_circle_by_radius(O, r_mid); d.style(color="purple", pattern="solid", weight="medium")
    c_o = g.Circle(O, R)
    E = (O[0], O[1] + R)
    d.add_point(E, "E")
    d.construct_circle_by_radius(E, g.midpoint(E0, C0)); d.style(color="green", pattern="solid", weight="medium")
    c_e = g.Circle(E, ec_len)
    bc_pts = g.circle_circle_intersect(c_o, c_e)
    B = bc_pts[0] if bc_pts[0][0] < bc_pts[1][0] else bc_pts[1]
    C = bc_pts[1] if B == bc_pts[0] else bc_pts[0]
    d.construct_intersection(
        g.pick_safe_click_on_circle(c_o, [O, E, B, C], bounds=BOUNDS),
        g.pick_safe_click_on_circle(c_e, [O, E, B, C], bounds=BOUNDS),
    )
    d.label_point(B, "B"); d.label_point(C, "C")
    d.construct_segment(B, C); d.style(color="blue", pattern="solid", weight="thick")

    # Step 3: Circle(C, b-c) meets circle(E, EC) at D (upper point inside (O, R)) -> line CD meets (O, R) at A!
    d.construct_circle_by_radius(C, d_mid); d.style(color="sky", pattern="solid", weight="thin")
    c_d = g.Circle(C, ld)
    dp = g.circle_circle_intersect(c_e, c_d)
    D = dp[0] if dp[0][1] < dp[1][1] else dp[1]
    d.construct_intersection(
        g.pick_safe_click_on_circle(c_e, [O, E, B, C, dp[0], dp[1]], bounds=BOUNDS),
        g.pick_safe_click_on_circle(c_d, [O, E, B, C, dp[0], dp[1]], bounds=BOUNDS),
    )
    d.label_point(D, "D")
    d.construct_line(C, D); d.style(color="green", pattern="solid", weight="medium")
    l_cd = g.Line(C, D)
    a_pts = g.line_circle_intersect(l_cd, c_o)
    A = a_pts[0] if g.dist(a_pts[0], C) > g.dist(a_pts[1], C) else a_pts[1]
    d.construct_intersection(
        g.pick_safe_click_on_line(l_cd, [O, E, B, C, D, A], bounds=BOUNDS),
        g.pick_safe_click_on_circle(c_o, [O, E, B, C, D, A], bounds=BOUNDS),
    )
    d.label_point(A, "A")
    d.construct_segment(A, B); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_segment(A, C); d.style(color="blue", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s72_ex15.png")
    d.drag_vertex(d2, [(430, 300), (365, 300), (400, 300)], step_dur=0.55)
    d.finish_problem("sketches/ch03/s72_ex15_R_b_minus_c_B_minus_C.gsp")


ALL_BUILDERS = {
    "s67_01": build_s67_01,
    "s67_02": build_s67_02,
    "s67_03": build_s67_03,
    "s72_01": build_s72_01,
    "s72_02": build_s72_02,
    "s72_03": build_s72_03,
    "s72_04": build_s72_04,
    "s72_05": build_s72_05,
    "s72_06": build_s72_06,
    "s72_07": build_s72_07,
    "s72_08": build_s72_08,
    "s72_09": build_s72_09,
    "s72_10": build_s72_10,
    "s72_11": build_s72_11,
    "s72_12": build_s72_12,
    "s72_13": build_s72_13,
    "s72_14": build_s72_14,
    "s72_15": build_s72_15,
}


def main():
    host, port, pw = discover_vnc_endpoint()
    vnc = VNCClient(host, port, pw)
    vnc.connect()
    d = GSPDriver(vnc, speed=1.75)
    targets = sys.argv[1:] if len(sys.argv) > 1 else list(ALL_BUILDERS.keys())
    (HOST_PROJECT_ROOT / "sketches/ch03").mkdir(parents=True, exist_ok=True)
    for name in targets:
        print(f"=== Building {name} ===", flush=True)
        try:
            ALL_BUILDERS[name](d)
            print(f"=== Done {name} ===", flush=True)
        except Exception as e:
            print(f"!!! FAILED {name}: {e}", flush=True)
            d.vnc.stop_recording()
            d._problems_since_restart = 999
    vnc.close()


if __name__ == "__main__":
    main()

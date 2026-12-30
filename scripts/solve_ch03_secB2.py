#!/usr/bin/env python3
"""
Chapter III — Section B Part 2: §78 (Ex. 1–6), §84 (Ex. 1–10), & §86 (Ex. 1–4)
20 dynamic Euclidean constructions completing 100% of Section B (The Circumcircle)!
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


def _fourth_prop(
    d: GSPDriver, origin: g.Pt,
    seg_a: g.Pt, la: float,
    seg_b: g.Pt, lb: float,
    seg_c: g.Pt, lc: float,
    dx1: float = 480.0, dx2: float = 180.0, dy2: float = 340.0,
) -> tuple[g.Pt, g.Pt, float]:
    """Construct x = (b * c) / a from origin along second ray. Returns (origin, X, lx)."""
    X1 = (origin[0] + dx1, origin[1])
    X2 = (origin[0] + dx2, origin[1] + dy2)
    d.add_point(origin); d.add_point(X1)
    d.construct_ray(origin, X1); d.style(color="sky", pattern="solid", weight="thin")
    A = r.lay_off_on_ray(d, origin, X1, seg_a, la, hide_ray=False, hide_dir_pt=False, ray_already_exists=True)
    B = r.lay_off_on_ray(d, origin, X1, seg_b, lb, hide_ray=False, hide_dir_pt=True, ray_already_exists=True)
    d.add_point(X2)
    d.construct_ray(origin, X2); d.style(color="sky", pattern="solid", weight="thin")
    C = r.lay_off_on_ray(d, origin, X2, seg_c, lc, hide_ray=False, hide_dir_pt=False, ray_already_exists=True)
    d.construct_segment(A, C); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_parallel(B, g.midpoint(A, C)); d.style(color="sky", pattern="solid", weight="thin")
    par = g.parallel_line(B, g.Line(A, C))
    X = g.line_line_intersect(par, g.Line(origin, X2))
    lx = g.dist(origin, X)
    # Pick safe click strictly on positive ray origin->X2 far from A, B, C, X
    avoid = [origin, X2, A, B, C, X]
    ray2_click = g.pick_safe_click_on_ray(origin, X2, avoid, bounds=BOUNDS)
    par_click = g.pick_safe_click_on_line(par, avoid, bounds=BOUNDS)
    d.construct_intersection(par_click, ray2_click)
    X = r.find_actual_dot(d, X, radius=24)
    lx = g.dist(origin, X)
    # Hide ALL auxiliary rays/lines/points of this fourth proportional so multiple calls NEVER collide!
    ray1_click = g.pick_safe_click_on_ray(origin, X1, avoid, bounds=BOUNDS)
    d.select_objects(X2, ray2_click, ray1_click, par_click, g.midpoint(A, C), A, B, C)
    d.hide_selected()
    d.construct_segment(origin, X); d.style(color="green", pattern="solid", weight="medium")
    return (origin, X, lx)


def _complete_from_right_tri_UAUp(
    d: GSPDriver,
    A: g.Pt, U: g.Pt, Up: g.Pt,
    p_mid: g.Pt, lp: float,
    q_mid: g.Pt, lq: float,
    fp_origin: g.Pt,
    l_bc_hide_pt: g.Pt | None = None,
) -> tuple[g.Pt, g.Pt]:
    """
    Given constructed right triangle U-A-U' (with U and U' on horizontal line BC and U' to the left of U,
    so M = midpoint(U, U') is to the left of U and MA = MU = MU'), and ratio b : c = p : q (p > q),
    construct B, C on line UU' using MB = MA * (q/p) and MC = MA * (p/q) along ray M -> U!
    """
    # Hide the pre-existing full line l_bc FIRST so segment UU' and ray M->U have zero collinear overlap!
    if l_bc_hide_pt is not None:
        d.select_objects(l_bc_hide_pt)
        d.hide_selected()
    d.construct_segment(U, Up); d.style(color="sky", pattern="solid", weight="thin")
    M = g.midpoint(U, Up)
    # Segment U-Up is ALREADY selected right after style() -> Construct -> Midpoint directly!
    d.construct("midpoint")
    d.show_labels(); d.rename_selected_label("M")
    # Hide segment UU' immediately so ray M->U is the SOLE curve through M and U!
    seg_hide_pt = g.lerp(Up, M, 0.45)
    d.select_objects(seg_hide_pt)
    d.hide_selected()
    d.construct_segment(M, A); d.style(color="purple", pattern="solid", weight="thin")
    ma_len = g.dist(M, A)
    ma_mid = g.midpoint(M, A)

    # MB = MA * q / p
    o1, Xb, lmb = _fourth_prop(d, fp_origin, p_mid, lp, q_mid, lq, ma_mid, ma_len, dx1=360, dx2=120, dy2=260)
    # MC = MA * p / q
    o2 = (fp_origin[0], fp_origin[1] + 290)
    o2, Xc, lmc = _fourth_prop(d, o2, q_mid, lq, p_mid, lp, ma_mid, ma_len, dx1=360, dx2=120, dy2=260)

    # Lay off MB and MC along the unique clean ray M -> U (strictly to the right of M!)
    B = r.lay_off_on_ray(d, M, U, g.midpoint(o1, Xb), lmb, label="B", hide_ray=False, hide_dir_pt=False, ray_already_exists=False)
    B = r.find_actual_dot(d, B, radius=24)
    C = r.lay_off_on_ray(d, M, U, g.midpoint(o2, Xc), lmc, label="C", hide_ray=True, hide_dir_pt=False, ray_already_exists=True)
    C = r.find_actual_dot(d, C, radius=24)

    d.construct_segment(A, B); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_segment(B, C); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_segment(C, A); d.style(color="blue", pattern="solid", weight="thick")
    return B, C


# ============================================================================
# §78 (p. 61, Exercises 1–6)
# ============================================================================

def build_s78_01(d: GSPDriver) -> None:
    """§78 Ex. 1: Construct triangle ABC given R, h_a, B - C."""
    d.begin_problem("videos/ch03_s78_ex01_R_ha_B_minus_C.mp4")
    r1, r2, r_mid, R = r.add_given_segment(d, (220, 230), (490, 230), labels=("R1", "R2"))  # R = 270
    h1, h2, h_mid, lh = r.add_given_segment(d, (220, 300), (580, 300), labels=("h1", "h2"))  # h_a = 360
    vD, d1, d2 = r.add_given_angle(d, (240, 520), len_ray=150.0, deg1=0.0, deg2=-28.0, label="d0")

    O = (1160, 760)
    d.add_point(O, "O")
    d.construct_circle_by_radius(O, r_mid); d.style(color="purple", pattern="solid", weight="medium")
    c_o = g.Circle(O, R)
    A = (O[0], O[1] - R)
    d.add_point(A, "A")
    d.construct_segment(A, O); d.style(color="sky", pattern="solid", weight="thin")

    # Copy angle B-C from segment A -> O (downward) to get altitude ray AD!
    l_ad = r.copy_angle_to_ray(d, vD, d1, d2, A, O, same_orientation=False, ray_dst_exists=True)
    d.style(color="green", pattern="solid", weight="medium")
    # Lay off AD = h_a along l_ad (downward)
    ux, uy = l_ad.direction()
    if uy < 0:
        ux, uy = -ux, -uy
    D = (A[0] + ux * lh, A[1] + uy * lh)
    f_b_h = d.vnc.get_frame() if hasattr(d.vnc, "get_frame") else None
    d.construct_circle_by_radius(A, h_mid); d.style(color="sky", pattern="solid", weight="thin")
    c_h = g.Circle(A, lh)
    ch_click = r.pick_clean_click_on_circle(d, c_h, [A, O, D], f_before=f_b_h)
    d.construct_intersection(
        g.pick_safe_click_on_ray(A, D, [A, O, D], bounds=BOUNDS),
        ch_click,
    )
    D = r.find_actual_dot(d, D, radius=24)
    d.label_point(D, "D")
    d.select_objects(ch_click)
    d.hide_selected()

    # Perp to AD at D meets circumcircle (O, R) at B and C!
    d.construct_perp(D, g.midpoint(A, D)); d.style(color="sky", pattern="solid", weight="thin")
    l_bc = g.perp_line(D, g.Line(A, D))
    bc = g.line_circle_intersect(l_bc, c_o)
    B = bc[0] if bc[0][0] < bc[1][0] else bc[1]
    C = bc[1] if B == bc[0] else bc[0]
    d.construct_intersection(
        g.pick_safe_click_on_line(l_bc, [O, A, D, B, C], bounds=BOUNDS),
        g.pick_safe_click_on_circle(c_o, [O, A, D, B, C], bounds=BOUNDS),
    )
    B = r.find_actual_dot(d, B, radius=24); C = r.find_actual_dot(d, C, radius=24)
    d.label_point(B, "B"); d.label_point(C, "C")
    d.construct_segment(A, B); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_segment(B, C); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_segment(C, A); d.style(color="blue", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s78_ex01.png")
    d.drag_vertex(h2, [(625, 300), (530, 300), (580, 300)], step_dur=0.55)
    d.finish_problem("sketches/ch03/s78_ex01_R_ha_B_minus_C.gsp")


def build_s78_02(d: GSPDriver) -> None:
    """§78 Ex. 2: Construct triangle ABC given R, t_a, B - C."""
    d.begin_problem("videos/ch03_s78_ex02_R_ta_B_minus_C.mp4")
    r1, r2, r_mid, R = r.add_given_segment(d, (220, 230), (490, 230), labels=("R1", "R2"))  # R = 270
    t1, t2, t_mid, lt = r.add_given_segment(d, (220, 300), (600, 300), labels=("t1", "t2"))  # t_a = 380
    vD, d1, d2 = r.add_given_angle(d, (240, 520), len_ray=150.0, deg1=0.0, deg2=-30.0, label="d0")

    O = (1160, 760)
    d.add_point(O, "O")
    d.construct_circle_by_radius(O, r_mid); d.style(color="purple", pattern="solid", weight="medium")
    c_o = g.Circle(O, R)
    A = (O[0], O[1] - R)
    d.add_point(A, "A")
    d.construct_segment(A, O); d.style(color="sky", pattern="solid", weight="thin")

    # Copy angle B-C from segment A->O to get altitude line AD, then bisect angle OAD to get bisector AU!
    l_ad = r.copy_angle_to_ray(d, vD, d1, d2, A, O, same_orientation=False, ray_dst_exists=True)
    d.style(color="sky", pattern="solid", weight="thin")
    ux, uy = l_ad.direction()
    if uy < 0:
        ux, uy = -ux, -uy
    Ad_pt = (A[0] + ux * 220.0, A[1] + uy * 220.0)
    d.add_point(Ad_pt)
    d.construct_angle_bisector(O, A, Ad_pt); d.style(color="green", pattern="solid", weight="medium")
    # Bisector direction (midpoint of unit vectors of AO=(0,1) and (ux,uy))
    bx, by = ux, uy + 1.0
    bn = math.hypot(bx, by)
    bx, by = bx / bn, by / bn
    l_au = g.Line(A, (A[0] + bx * 200.0, A[1] + by * 200.0))

    # Lay off AU = t_a on bisector line l_au
    U = (A[0] + bx * lt, A[1] + by * lt)
    f_b_t = d.vnc.get_frame() if hasattr(d.vnc, "get_frame") else None
    d.construct_circle_by_radius(A, t_mid); d.style(color="sky", pattern="solid", weight="thin")
    c_t = g.Circle(A, lt)
    ct_click = r.pick_clean_click_on_circle(d, c_t, [A, O, Ad_pt, U], f_before=f_b_t)
    d.construct_intersection(
        g.pick_safe_click_on_ray(A, U, [A, O, Ad_pt, U], bounds=BOUNDS),
        ct_click,
    )
    U = r.find_actual_dot(d, U, radius=24)
    d.label_point(U, "U")
    d.select_objects(ct_click)
    d.hide_selected()

    # Line through U perpendicular to altitude line l_ad IS line BC! Meets (O, R) at B and C!
    d.construct_perp(U, g.midpoint(A, Ad_pt)); d.style(color="sky", pattern="solid", weight="thin")
    l_bc = g.perp_line(U, l_ad)
    bc = g.line_circle_intersect(l_bc, c_o)
    B = bc[0] if bc[0][0] < bc[1][0] else bc[1]
    C = bc[1] if B == bc[0] else bc[0]
    d.construct_intersection(
        g.pick_safe_click_on_line(l_bc, [O, A, U, Ad_pt, B, C], bounds=BOUNDS),
        g.pick_safe_click_on_circle(c_o, [O, A, U, Ad_pt, B, C], bounds=BOUNDS),
    )
    B = r.find_actual_dot(d, B, radius=24); C = r.find_actual_dot(d, C, radius=24)
    d.label_point(B, "B"); d.label_point(C, "C")
    d.construct_segment(A, B); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_segment(B, C); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_segment(C, A); d.style(color="blue", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s78_ex02.png")
    d.drag_vertex(t2, [(645, 300), (555, 300), (600, 300)], step_dur=0.55)
    d.finish_problem("sketches/ch03/s78_ex02_R_ta_B_minus_C.gsp")


def build_s78_03(d: GSPDriver) -> None:
    """§78 Ex. 3: Construct triangle ABC given A, h_a, t_a."""
    d.begin_problem("videos/ch03_s78_ex03_A_ha_ta.mp4")
    h1, h2, h_mid, lh = r.add_given_segment(d, (220, 230), (560, 230), labels=("h1", "h2"))  # h_a = 340
    t1, t2, t_mid, lt = r.add_given_segment(d, (220, 300), (610, 300), labels=("t1", "t2"))  # t_a = 390
    vA, a1, a2 = r.add_given_angle(d, (240, 540), len_ray=150.0, deg1=0.0, deg2=-62.0, label="A0")

    # Bisect given angle A -> half-angle A/2 (point Ub on bisector at distance 150)
    d.construct_angle_bisector(a1, vA, a2); d.style(color="sky", pattern="solid", weight="thin")
    l_bis = g.Line(vA, g.midpoint(a1, a2))
    bx, by = l_bis.direction()
    Ub = (vA[0] + bx * 150.0, vA[1] + by * 150.0)
    d.add_point(Ub)

    # Construct right triangle ADU with vertical leg AD = h_a and hypotenuse AU = t_a on horizontal line BC!
    D = (960, 1020)
    Ddir = (1560, 1020)
    d.add_point(D, "D"); d.add_point(Ddir)
    d.construct_line(D, Ddir); d.style(color="sky", pattern="solid", weight="thin")
    l_bc = g.Line(D, Ddir)
    d.construct_perp(D, g.midpoint(D, Ddir)); d.style(color="sky", pattern="solid", weight="thin")
    l_ad = g.perp_line(D, l_bc)
    A = (D[0], D[1] - lh)
    d.construct_circle_by_radius(D, h_mid); d.style(color="sky", pattern="solid", weight="thin")
    c_h = g.Circle(D, lh)
    d.construct_intersection(
        g.pick_safe_click_on_line(l_ad, [D, Ddir, A], bounds=BOUNDS),
        g.pick_safe_click_on_circle(c_h, [D, Ddir, A], bounds=BOUNDS),
    )
    d.label_point(A, "A")
    d.select_objects(g.pick_safe_click_on_circle(c_h, [D, Ddir, A], bounds=BOUNDS))
    d.hide_selected()

    # Circle(A, t_a) meets line l_bc at U (right of D)
    d.construct_circle_by_radius(A, t_mid); d.style(color="sky", pattern="solid", weight="thin")
    c_t = g.Circle(A, lt)
    u_pts = g.line_circle_intersect(l_bc, c_t)
    U = u_pts[0] if u_pts[0][0] > u_pts[1][0] else u_pts[1]
    d.construct_intersection(
        g.pick_safe_click_on_line(l_bc, [D, Ddir, u_pts[0], u_pts[1]], bounds=BOUNDS),
        g.pick_safe_click_on_circle(c_t, [A, D, u_pts[0], u_pts[1]], bounds=BOUNDS),
    )
    d.label_point(U, "U")
    d.select_objects(g.pick_safe_click_on_circle(c_t, [A, D, u_pts[0], u_pts[1]], bounds=BOUNDS))
    d.hide_selected()
    d.construct_segment(A, U); d.style(color="green", pattern="solid", weight="medium")

    # Copy half-angle (a1 - vA - Ub) onto BOTH sides of ray A -> U -> rays AB and AC meet l_bc at B and C!
    l_ac = r.copy_angle_to_ray(d, vA, a1, Ub, A, U, same_orientation=True, ray_dst_exists=False)
    d.style(color="sky", pattern="solid", weight="thin")
    l_ab = r.copy_angle_to_ray(d, vA, a1, Ub, A, U, same_orientation=False, ray_dst_exists=False)
    d.style(color="sky", pattern="solid", weight="thin")

    B = g.line_line_intersect(l_ab, l_bc)
    C = g.line_line_intersect(l_ac, l_bc)
    avoid = [A, D, Ddir, U, B, C]
    d.construct_intersection(g.pick_safe_click_on_line(l_ab, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_line(l_bc, avoid, bounds=BOUNDS), "B")
    d.construct_intersection(g.pick_safe_click_on_line(l_ac, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_line(l_bc, avoid, bounds=BOUNDS), "C")
    d.construct_segment(A, B); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_segment(B, C); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_segment(C, A); d.style(color="blue", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s78_ex03.png")
    d.drag_vertex(t2, [(650, 300), (585, 300), (610, 300)], step_dur=0.55)
    d.finish_problem("sketches/ch03/s78_ex03_A_ha_ta.gsp")


def build_s78_04(d: GSPDriver) -> None:
    """§78 Ex. 4: Construct triangle ABC given a, A, and ratio h_a : t_a."""
    d.begin_problem("videos/ch03_s78_ex04_a_A_ratio_ha_ta.mp4")
    # Given a = 420, A = 58 deg, ratio h_a : t_a = p : q (210 : 250 -> cos((B-C)/2) = 0.84 -> (B-C)/2 = 32.86 deg, B-C = 65.7 deg -> wait: B+C = 122 deg > 65.7 deg! Better p=235, q=250 -> half=20 deg -> B-C=40 deg!)
    a1, a2, a_mid, la = r.add_given_segment(d, (220, 220), (640, 220), labels=("a1", "a2"))
    p1, p2, p_mid, lp = r.add_given_segment(d, (220, 285), (455, 285), labels=("p1", "p2"))  # p = 235
    q1, q2, q_mid, lq = r.add_given_segment(d, (220, 350), (470, 350), labels=("q1", "q2"))  # q = 250
    vA, ag1, ag2 = r.add_given_angle(d, (240, 560), len_ray=150.0, deg1=0.0, deg2=-58.0, label="A0")

    # Step 1: Right triangle on diameter q1-q2 with leg q1-W = p -> angle W-q1-q2 = (B-C)/2!
    d.construct_midpoint(q_mid)
    d.construct_circle(q_mid, q1); d.style(color="sky", pattern="solid", weight="thin")
    c_q = g.Circle(q_mid, lq / 2.0)
    d.construct_circle_by_radius(q1, p_mid); d.style(color="sky", pattern="solid", weight="thin")
    c_p = g.Circle(q1, lp)
    w_pts = g.circle_circle_intersect(c_q, c_p)
    W = w_pts[0] if w_pts[0][1] > w_pts[1][1] else w_pts[1]
    d.construct_intersection(
        g.pick_safe_click_on_circle(c_q, [q1, q2, q_mid, w_pts[0], w_pts[1]], bounds=BOUNDS),
        g.pick_safe_click_on_circle(c_p, [q1, q2, q_mid, w_pts[0], w_pts[1]], bounds=BOUNDS),
    )
    d.label_point(W, "W")
    d.select_objects(
        g.pick_safe_click_on_circle(c_q, [q1, q2, q_mid, w_pts[0], w_pts[1]], bounds=BOUNDS),
        g.pick_safe_click_on_circle(c_p, [q1, q2, q_mid, w_pts[0], w_pts[1]], bounds=BOUNDS),
    )
    d.hide_selected()
    d.construct_segment(q1, W); d.style(color="green", pattern="solid", weight="medium")

    # Step 2: Place chord BC = a and circumcircle (O, R) subtending angle A!
    B = (940, 1020)
    Bdir = (1580, 1020)
    d.add_point(B, "B"); d.add_point(Bdir)
    d.construct_ray(B, Bdir); d.style(color="sky", pattern="solid", weight="thin")
    C = r.lay_off_on_ray(d, B, Bdir, a_mid, la, label="C", hide_ray=True, hide_dir_pt=True, ray_already_exists=True)
    d.construct_segment(B, C); d.style(color="blue", pattern="solid", weight="thick")

    l_tan = r.copy_angle_to_ray(d, vA, ag1, ag2, B, C, same_orientation=False, ray_dst_exists=True)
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

    # Major arc midpoint L' on pb n (O, B): copy (B-C)/2 TWICE from ray O -> L' -> ray OA meets (O, R) at A!
    e_pts = g.line_circle_intersect(pb, c_o)
    L_hi = e_pts[0] if e_pts[0][1] < e_pts[1][1] else e_pts[1]
    d.construct_intersection(
        g.pick_safe_click_on_line(pb, [O, B, C, M, e_pts[0], e_pts[1]], bounds=BOUNDS),
        g.pick_safe_click_on_circle(c_o, [O, B, C, M, e_pts[0], e_pts[1]], bounds=BOUNDS),
    )
    d.label_point(L_hi, "L'")
    # Copy half-angle (q2 - q1 - W) once counter-clockwise (left) from O->L' -> mid ray -> reflect L' across mid ray -> A!
    # Wait: cross(q2-q1, W-q1) > 0 (W is below q1-q2). We want O->L' (0,-1) rotated left (-1,0): cross = -1 < 0 -> same_orientation=False!
    l_half = r.copy_angle_to_ray(d, q1, q2, W, O, L_hi, same_orientation=False, ray_dst_exists=False)
    d.style(color="green", pattern="solid", weight="thin")
    # Reflect L_hi across l_half -> A lies RIGHT ON circle (O, R) at angle 2*(B-C)/2 = B-C from O->L'!! GENIUS!!
    d.select_objects(g.pick_safe_click_on_line(l_half, [O, L_hi, B, C], bounds=BOUNDS))
    d.transform("mark_mirror")
    d.select_objects(L_hi)
    d.transform("reflect")
    d.show_labels(); d.rename_selected_label("A")
    # Compute exact reflected A
    proj = l_half.project(L_hi)
    A = (2.0 * proj[0] - L_hi[0], 2.0 * proj[1] - L_hi[1])

    d.construct_segment(A, B); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_segment(A, C); d.style(color="blue", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s78_ex04.png")
    d.drag_vertex(p2, [(440, 285), (464, 285), (455, 285)], step_dur=0.55)
    d.finish_problem("sketches/ch03/s78_ex04_a_A_ratio_ha_ta.gsp")


def build_s78_05(d: GSPDriver) -> None:
    """§78 Ex. 5: Construct triangle ABC given R, h_a, t_a."""
    d.begin_problem("videos/ch03_s78_ex05_R_ha_ta.mp4")
    r1, r2, r_mid, R = r.add_given_segment(d, (220, 230), (490, 230), labels=("R1", "R2"))  # R = 270
    h1, h2, h_mid, lh = r.add_given_segment(d, (220, 300), (570, 300), labels=("h1", "h2"))  # h_a = 350
    t1, t2, t_mid, lt = r.add_given_segment(d, (220, 370), (600, 370), labels=("t1", "t2"))  # t_a = 380

    # Right triangle ADU with AD = h_a (vertical), AU = t_a, line BC = DU (horizontal)!
    D = (880, 980)
    Ddir = (1540, 980)
    d.add_point(D, "D"); d.add_point(Ddir)
    d.construct_line(D, Ddir); d.style(color="sky", pattern="solid", weight="thin")
    l_bc = g.Line(D, Ddir)
    d.construct_perp(D, g.midpoint(D, Ddir)); d.style(color="sky", pattern="solid", weight="thin")
    l_ad = g.perp_line(D, l_bc)
    A = (D[0], D[1] - lh)
    d.construct_circle_by_radius(D, h_mid); d.style(color="sky", pattern="solid", weight="thin")
    c_h = g.Circle(D, lh)
    d.construct_intersection(
        g.pick_safe_click_on_line(l_ad, [D, Ddir, A], bounds=BOUNDS),
        g.pick_safe_click_on_circle(c_h, [D, Ddir, A], bounds=BOUNDS),
    )
    d.label_point(A, "A")
    d.select_objects(g.pick_safe_click_on_circle(c_h, [D, Ddir, A], bounds=BOUNDS))
    d.hide_selected()

    d.construct_circle_by_radius(A, t_mid); d.style(color="sky", pattern="solid", weight="thin")
    c_t = g.Circle(A, lt)
    u_pts = g.line_circle_intersect(l_bc, c_t)
    U = u_pts[0] if u_pts[0][0] > u_pts[1][0] else u_pts[1]
    d.construct_intersection(
        g.pick_safe_click_on_line(l_bc, [D, Ddir, u_pts[0], u_pts[1]], bounds=BOUNDS),
        g.pick_safe_click_on_circle(c_t, [A, D, u_pts[0], u_pts[1]], bounds=BOUNDS),
    )
    d.label_point(U, "U")
    d.select_objects(g.pick_safe_click_on_circle(c_t, [A, D, u_pts[0], u_pts[1]], bounds=BOUNDS))
    d.hide_selected()
    d.construct_line(A, U); d.style(color="green", pattern="solid", weight="medium")
    l_au = g.Line(A, U)

    # Reflect D across line AU -> D' so ray A->D' IS circumdiameter AO (§73b)!
    d.select_objects(g.midpoint(A, U))
    d.transform("mark_mirror")
    d.select_objects(D)
    d.transform("reflect")
    proj = l_au.project(D)
    Dp = (2.0 * proj[0] - D[0], 2.0 * proj[1] - D[1])
    d.construct_ray(A, Dp); d.style(color="purple", pattern="solid", weight="thin")
    O = r.lay_off_on_ray(d, A, Dp, r_mid, R, label="O", hide_ray=True, hide_dir_pt=True, ray_already_exists=True)

    # Circumcircle (O, A) meets line l_bc at B and C!
    d.construct_circle(O, A); d.style(color="purple", pattern="solid", weight="medium")
    c_o = g.Circle(O, R)
    bc = g.line_circle_intersect(l_bc, c_o)
    B = bc[0] if bc[0][0] < bc[1][0] else bc[1]
    C = bc[1] if B == bc[0] else bc[0]
    d.construct_intersection(
        g.pick_safe_click_on_line(l_bc, [D, Ddir, U, O, B, C], bounds=BOUNDS),
        g.pick_safe_click_on_circle(c_o, [A, D, U, O, B, C], bounds=BOUNDS),
    )
    d.label_point(B, "B"); d.label_point(C, "C")
    d.construct_segment(A, B); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_segment(B, C); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_segment(C, A); d.style(color="blue", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s78_ex05.png")
    d.drag_vertex(t2, [(640, 370), (580, 370), (600, 370)], step_dur=0.55)
    d.finish_problem("sketches/ch03/s78_ex05_R_ha_ta.gsp")


def build_s78_06(d: GSPDriver) -> None:
    """§78 Ex. 6: Construct triangle ABC given R, m_a, B - C."""
    d.begin_problem("videos/ch03_s78_ex06_R_ma_B_minus_C.mp4")
    r1, r2, r_mid, R = r.add_given_segment(d, (220, 230), (490, 230), labels=("R1", "R2"))  # R = 270
    m1, m2, m_mid, lm = r.add_given_segment(d, (220, 300), (610, 300), labels=("m1", "m2"))  # m_a = 390
    vD, d1, d2 = r.add_given_angle(d, (240, 520), len_ray=150.0, deg1=0.0, deg2=-28.0, label="d0")

    O = (1160, 760)
    d.add_point(O, "O")
    d.construct_circle_by_radius(O, r_mid); d.style(color="purple", pattern="solid", weight="medium")
    c_o = g.Circle(O, R)
    A = (O[0], O[1] - R)
    K = (O[0], O[1] + R)
    d.add_point(A, "A")
    d.construct_line(A, O); d.style(color="sky", pattern="solid", weight="thin")
    l_ao = g.Line(A, O)
    d.construct_intersection(
        g.pick_safe_click_on_line(l_ao, [A, O, K], bounds=BOUNDS),
        g.pick_safe_click_on_circle(c_o, [A, O, K], bounds=BOUNDS),
    )
    d.label_point(K, "K")

    # By §78: angle K-O-A' = B - C! Copy angle (B-C) from ray O->K -> ray OA' meets circle(A, m_a) at A'!
    l_oap = r.copy_angle_to_ray(d, vD, d1, d2, O, K, same_orientation=False, ray_dst_exists=False)
    d.style(color="green", pattern="solid", weight="medium")
    d.construct_circle_by_radius(A, m_mid); d.style(color="sky", pattern="solid", weight="thin")
    c_m = g.Circle(A, lm)
    ap_pts = g.line_circle_intersect(l_oap, c_m)
    Ap = ap_pts[0] if ap_pts[0][1] > ap_pts[1][1] else ap_pts[1]
    d.construct_intersection(
        g.pick_safe_click_on_line(l_oap, [O, K, A, ap_pts[0], ap_pts[1]], bounds=BOUNDS),
        g.pick_safe_click_on_circle(c_m, [O, K, A, ap_pts[0], ap_pts[1]], bounds=BOUNDS),
    )
    d.label_point(Ap, "A'")
    d.select_objects(g.pick_safe_click_on_circle(c_m, [O, K, A, ap_pts[0], ap_pts[1]], bounds=BOUNDS))
    d.hide_selected()

    # Perp to OA' at A' meets circumcircle (O, R) at B and C!
    d.construct_perp(Ap, g.midpoint(O, Ap)); d.style(color="sky", pattern="solid", weight="thin")
    l_bc = g.perp_line(Ap, l_oap)
    bc = g.line_circle_intersect(l_bc, c_o)
    B = bc[0] if bc[0][0] < bc[1][0] else bc[1]
    C = bc[1] if B == bc[0] else bc[0]
    d.construct_intersection(
        g.pick_safe_click_on_line(l_bc, [O, A, K, Ap, B, C], bounds=BOUNDS),
        g.pick_safe_click_on_circle(c_o, [O, A, K, Ap, B, C], bounds=BOUNDS),
    )
    d.label_point(B, "B"); d.label_point(C, "C")
    d.construct_segment(A, B); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_segment(B, C); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_segment(C, A); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_segment(A, Ap); d.style(color="green", pattern="solid", weight="medium")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s78_ex06.png")
    d.drag_vertex(m2, [(650, 300), (570, 300), (610, 300)], step_dur=0.55)
    d.finish_problem("sketches/ch03/s78_ex06_R_ma_B_minus_C.gsp")


# ============================================================================
# §84 (p. 64, Exercises 1–10)
# ============================================================================

def build_s84_01(d: GSPDriver) -> None:
    """§84 Ex. 1: Construct triangle ABC given h_a, t_a, b : c."""
    d.begin_problem("videos/ch03_s84_ex01_ha_ta_ratio_bc.mp4")
    # h_a = 240, t_a = 295 -> DU = 171, DU' = 336 -> UU' = 507, M = mid(U,U'), MU = 253.5!
    # Ratio b : c = p : q = 220 : 165 (4:3) -> MB = 190, MC = 338 -> fits cleanly in x=[640..1760]!
    h1, h2, h_mid, lh = r.add_given_segment(d, (210, 210), (450, 210), labels=("h1", "h2"))
    t1, t2, t_mid, lt = r.add_given_segment(d, (210, 275), (505, 275), labels=("t1", "t2"))
    p1, p2, p_mid, lp = r.add_given_segment(d, (210, 340), (430, 340), labels=("p1", "p2"))
    q1, q2, q_mid, lq = r.add_given_segment(d, (210, 405), (375, 405), labels=("q1", "q2"))

    # Construct right triangle U-A-U' with altitude AD = h_a and leg AU = t_a on horizontal line y=920
    D = (1180, 920)
    Ddir = (1760, 920)
    d.add_point(D, "D"); d.add_point(Ddir)
    d.construct_line(D, Ddir); d.style(color="sky", pattern="solid", weight="thin")
    l_bc = g.Line(D, Ddir)
    d.construct_perp(D, g.midpoint(D, Ddir)); d.style(color="sky", pattern="solid", weight="thin")
    l_ad = g.perp_line(D, l_bc)
    A = (D[0], D[1] - lh)
    d.construct_circle_by_radius(D, h_mid); d.style(color="sky", pattern="solid", weight="thin")
    c_h = g.Circle(D, lh)
    d.construct_intersection(g.pick_safe_click_on_line(l_ad, [D, Ddir, A], bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_h, [D, Ddir, A], bounds=BOUNDS))
    d.label_point(A, "A")
    d.select_objects(g.pick_safe_click_on_circle(c_h, [D, Ddir, A], bounds=BOUNDS)); d.hide_selected()

    d.construct_circle_by_radius(A, t_mid); d.style(color="sky", pattern="solid", weight="thin")
    c_t = g.Circle(A, lt)
    u_pts = g.line_circle_intersect(l_bc, c_t)
    U = u_pts[0] if u_pts[0][0] > u_pts[1][0] else u_pts[1]
    d.construct_intersection(g.pick_safe_click_on_line(l_bc, [D, Ddir, u_pts[0], u_pts[1]], bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_t, [A, D, u_pts[0], u_pts[1]], bounds=BOUNDS))
    d.label_point(U, "U")
    d.select_objects(g.pick_safe_click_on_circle(c_t, [A, D, u_pts[0], u_pts[1]], bounds=BOUNDS)); d.hide_selected()
    d.construct_segment(A, U); d.style(color="green", pattern="solid", weight="medium")

    # External bisector AU' perp to AU at A -> meets l_bc at U'!
    d.construct_perp(A, g.midpoint(A, U)); d.style(color="green", pattern="solid", weight="thin")
    l_aup = g.perp_line(A, g.Line(A, U))
    Up = g.line_line_intersect(l_aup, l_bc)
    d.construct_intersection(
        g.midpoint(A, Up),
        g.pick_safe_click_on_line(l_bc, [D, Ddir, U, Up, u_pts[0], u_pts[1]], bounds=BOUNDS),
        "U'",
    )

    _complete_from_right_tri_UAUp(d, A, U, Up, p_mid, lp, q_mid, lq, fp_origin=(210, 560),
                                  l_bc_hide_pt=(Up[0] - 110.0, Up[1]))

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s84_ex01.png")
    d.drag_vertex(q2, [(400, 405), (345, 405), (375, 405)], step_dur=0.55)
    d.finish_problem("sketches/ch03/s84_ex01_ha_ta_ratio_bc.gsp")


def build_s84_02(d: GSPDriver) -> None:
    """§84 Ex. 2: Construct triangle ABC given t_a, B - C, b : c."""
    d.begin_problem("videos/ch03_s84_ex02_ta_B_minus_C_ratio_bc.mp4")
    t1, t2, t_mid, lt = r.add_given_segment(d, (210, 210), (500, 210), labels=("t1", "t2"))  # t_a = 290
    p1, p2, p_mid, lp = r.add_given_segment(d, (210, 275), (430, 275), labels=("p1", "p2"))  # p = 220
    q1, q2, q_mid, lq = r.add_given_segment(d, (210, 340), (375, 340), labels=("q1", "q2"))  # q = 165
    vD, ag1, ag2 = r.add_given_angle(d, (220, 510), len_ray=140.0, deg1=0.0, deg2=-52.0, label="d0")  # B-C = 52 -> half = 26 deg

    # Bisect angle (B-C) to get half-angle (B-C)/2!
    d.construct_angle_bisector(ag1, vD, ag2); d.style(color="sky", pattern="solid", weight="thin")
    l_bis = g.Line(vD, g.midpoint(ag1, ag2))
    bx, by = l_bis.direction()
    Ub = (vD[0] + bx * 140.0, vD[1] + by * 140.0)
    d.add_point(Ub)

    # At A = (1180, 680), vertical downward segment AD, copy (B-C)/2 to the right -> ray AU; lay off AU = t_a -> U!
    A = (1180, 680)
    Adown = (1180, 960)
    d.add_point(A, "A"); d.add_point(Adown)
    d.construct_segment(A, Adown); d.style(color="sky", pattern="solid", weight="thin")
    l_au = r.copy_angle_to_ray(d, vD, ag1, Ub, A, Adown, same_orientation=True, ray_dst_exists=True)
    d.style(color="green", pattern="solid", weight="medium")
    ux, uy = l_au.direction()
    if uy < 0:
        ux, uy = -ux, -uy
    U = (A[0] + ux * lt, A[1] + uy * lt)
    f_b_t = d.vnc.get_frame() if hasattr(d.vnc, "get_frame") else None
    d.construct_circle_by_radius(A, t_mid); d.style(color="sky", pattern="solid", weight="thin")
    c_t = g.Circle(A, lt)
    ct_click = r.pick_clean_click_on_circle(d, c_t, [A, Adown, U], f_before=f_b_t)
    d.construct_intersection(g.pick_safe_click_on_ray(A, U, [A, Adown, U], bounds=BOUNDS), ct_click)
    U = r.find_actual_dot(d, U, radius=24)
    d.label_point(U, "U")
    d.select_objects(ct_click); d.hide_selected()

    # Horizontal line through U perp to A-Adown IS line BC! Perp to AU at A meets line BC at U'!
    d.construct_perp(U, g.midpoint(A, Adown)); d.style(color="sky", pattern="solid", weight="thin")
    l_bc = g.perp_line(U, g.Line(A, Adown))
    d.construct_perp(A, g.midpoint(A, U)); d.style(color="green", pattern="solid", weight="thin")
    l_aup = g.perp_line(A, g.Line(A, U))
    Up = g.line_line_intersect(l_aup, l_bc)
    d.construct_intersection(g.midpoint(A, Up), g.pick_safe_click_on_line(l_bc, [A, U, Up, Adown], bounds=BOUNDS), "U'")
    Up = r.find_actual_dot(d, Up, radius=24)

    _complete_from_right_tri_UAUp(d, A, U, Up, p_mid, lp, q_mid, lq, fp_origin=(210, 620),
                                  l_bc_hide_pt=(Up[0] - 110.0, Up[1]))

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s84_ex02.png")
    d.drag_vertex(t2, [(535, 210), (465, 210), (500, 210)], step_dur=0.55)
    d.finish_problem("sketches/ch03/s84_ex02_ta_B_minus_C_ratio_bc.gsp")


def build_s84_03(d: GSPDriver) -> None:
    """§84 Ex. 3: Construct triangle ABC given h_a, B - C, b : c."""
    d.begin_problem("videos/ch03_s84_ex03_ha_B_minus_C_ratio_bc.mp4")
    h1, h2, h_mid, lh = r.add_given_segment(d, (210, 210), (450, 210), labels=("h1", "h2"))  # h_a = 240
    p1, p2, p_mid, lp = r.add_given_segment(d, (210, 275), (430, 275), labels=("p1", "p2"))  # p = 220
    q1, q2, q_mid, lq = r.add_given_segment(d, (210, 340), (375, 340), labels=("q1", "q2"))  # q = 165
    vD, ag1, ag2 = r.add_given_angle(d, (220, 510), len_ray=140.0, deg1=0.0, deg2=-56.0, label="d0")

    d.construct_angle_bisector(ag1, vD, ag2); d.style(color="sky", pattern="solid", weight="thin")
    l_bis = g.Line(vD, g.midpoint(ag1, ag2))
    bx, by = l_bis.direction()
    Ub = (vD[0] + bx * 140.0, vD[1] + by * 140.0)
    d.add_point(Ub)

    D = (1180, 920)
    Ddir = (1760, 920)
    d.add_point(D, "D"); d.add_point(Ddir)
    d.construct_line(D, Ddir); d.style(color="sky", pattern="solid", weight="thin")
    l_bc = g.Line(D, Ddir)
    d.construct_perp(D, g.midpoint(D, Ddir)); d.style(color="sky", pattern="solid", weight="thin")
    l_ad = g.perp_line(D, l_bc)
    A = (D[0], D[1] - lh)
    d.construct_circle_by_radius(D, h_mid); d.style(color="sky", pattern="solid", weight="thin")
    c_h = g.Circle(D, lh)
    d.construct_intersection(g.pick_safe_click_on_line(l_ad, [D, Ddir, A], bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_h, [D, Ddir, A], bounds=BOUNDS))
    d.label_point(A, "A")
    d.select_objects(g.pick_safe_click_on_circle(c_h, [D, Ddir, A], bounds=BOUNDS)); d.hide_selected()

    # Copy (B-C)/2 from ray A -> D to the right -> ray AU meets l_bc at U; perp at A meets l_bc at U'!
    l_au = r.copy_angle_to_ray(d, vD, ag1, Ub, A, D, same_orientation=True, ray_dst_exists=False)
    d.style(color="green", pattern="solid", weight="medium")
    U = g.line_line_intersect(l_au, l_bc)
    d.construct_intersection(g.midpoint(A, U), g.pick_safe_click_on_line(l_bc, [D, Ddir, U], bounds=BOUNDS), "U")
    d.construct_perp(A, g.midpoint(A, U)); d.style(color="green", pattern="solid", weight="thin")
    l_aup = g.perp_line(A, l_au)
    Up = g.line_line_intersect(l_aup, l_bc)
    d.construct_intersection(g.midpoint(A, Up), g.lerp(Up, D, 0.5), "U'")

    _complete_from_right_tri_UAUp(d, A, U, Up, p_mid, lp, q_mid, lq, fp_origin=(210, 620),
                                  l_bc_hide_pt=(Up[0] - 110.0, Up[1]))

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s84_ex03.png")
    d.drag_vertex(h2, [(485, 210), (415, 210), (450, 210)], step_dur=0.55)
    d.finish_problem("sketches/ch03/s84_ex03_ha_B_minus_C_ratio_bc.gsp")


def build_s84_04(d: GSPDriver) -> None:
    """§84 Ex. 4: Construct triangle ABC given h_a, t'_a, b : c."""
    d.begin_problem("videos/ch03_s84_ex04_ha_tprime_ratio_bc.mp4")
    # h_a = 230, t'_a = 410 -> DU' = 339.4, DU = 155.9 -> UU' = 495.3 -> M = mid(U,U') -> fits cleanly!
    h1, h2, h_mid, lh = r.add_given_segment(d, (210, 210), (440, 210), labels=("h1", "h2"))
    t1, t2, t_mid, ltp = r.add_given_segment(d, (210, 275), (620, 275), labels=("t'1", "t'2"))
    p1, p2, p_mid, lp = r.add_given_segment(d, (210, 340), (430, 340), labels=("p1", "p2"))
    q1, q2, q_mid, lq = r.add_given_segment(d, (210, 405), (375, 405), labels=("q1", "q2"))

    D = (1180, 920)
    Ddir = (1760, 920)
    d.add_point(D, "D"); d.add_point(Ddir)
    d.construct_line(D, Ddir); d.style(color="sky", pattern="solid", weight="thin")
    l_bc = g.Line(D, Ddir)
    d.construct_perp(D, g.midpoint(D, Ddir)); d.style(color="sky", pattern="solid", weight="thin")
    l_ad = g.perp_line(D, l_bc)
    A = (D[0], D[1] - lh)
    d.construct_circle_by_radius(D, h_mid); d.style(color="sky", pattern="solid", weight="thin")
    c_h = g.Circle(D, lh)
    d.construct_intersection(g.pick_safe_click_on_line(l_ad, [D, Ddir, A], bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_h, [D, Ddir, A], bounds=BOUNDS))
    d.label_point(A, "A")
    d.select_objects(g.pick_safe_click_on_circle(c_h, [D, Ddir, A], bounds=BOUNDS)); d.hide_selected()

    # Circle(A, t'_a) meets line l_bc on the LEFT at U'!
    d.construct_circle_by_radius(A, t_mid); d.style(color="sky", pattern="solid", weight="thin")
    c_tp = g.Circle(A, ltp)
    up_pts = g.line_circle_intersect(l_bc, c_tp)
    Up = up_pts[0] if up_pts[0][0] < up_pts[1][0] else up_pts[1]
    d.construct_intersection(g.pick_safe_click_on_line(l_bc, [D, Ddir, up_pts[0], up_pts[1]], bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_tp, [A, D, up_pts[0], up_pts[1]], bounds=BOUNDS))
    d.label_point(Up, "U'")
    d.select_objects(g.pick_safe_click_on_circle(c_tp, [A, D, up_pts[0], up_pts[1]], bounds=BOUNDS)); d.hide_selected()
    d.construct_segment(A, Up); d.style(color="green", pattern="solid", weight="medium")

    # Perp to AU' at A meets l_bc at U!
    d.construct_perp(A, g.midpoint(A, Up)); d.style(color="green", pattern="solid", weight="thin")
    l_au = g.perp_line(A, g.Line(A, Up))
    U = g.line_line_intersect(l_au, l_bc)
    d.construct_intersection(g.midpoint(A, U), g.pick_safe_click_on_line(l_bc, [D, Ddir, Up, U], bounds=BOUNDS), "U")

    _complete_from_right_tri_UAUp(d, A, U, Up, p_mid, lp, q_mid, lq, fp_origin=(210, 560),
                                  l_bc_hide_pt=(Up[0] - 110.0, Up[1]))

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s84_ex04.png")
    d.drag_vertex(t2, [(660, 275), (580, 275), (620, 275)], step_dur=0.55)
    d.finish_problem("sketches/ch03/s84_ex04_ha_tprime_ratio_bc.gsp")


def build_s84_05(d: GSPDriver) -> None:
    """§84 Ex. 5: Construct triangle ABC given t'_a, B - C, b : c."""
    d.begin_problem("videos/ch03_s84_ex05_tprime_B_minus_C_ratio_bc.mp4")
    t1, t2, t_mid, ltp = r.add_given_segment(d, (210, 210), (620, 210), labels=("t'1", "t'2"))  # t'_a = 410
    p1, p2, p_mid, lp = r.add_given_segment(d, (210, 275), (430, 275), labels=("p1", "p2"))
    q1, q2, q_mid, lq = r.add_given_segment(d, (210, 340), (375, 340), labels=("q1", "q2"))
    vD, ag1, ag2 = r.add_given_angle(d, (220, 510), len_ray=140.0, deg1=0.0, deg2=-64.0, label="d0")  # B-C=64 -> half=32 deg!

    # Bisect angle (B-C) -> half-angle (B-C)/2 = angle AU'B (§80)!
    d.construct_angle_bisector(ag1, vD, ag2); d.style(color="sky", pattern="solid", weight="thin")
    l_bis = g.Line(vD, g.midpoint(ag1, ag2))
    bx, by = l_bis.direction()
    Ub = (vD[0] + bx * 140.0, vD[1] + by * 140.0)
    d.add_point(Ub)

    # Place U' = (860, 920), horizontal line BC going right, copy (B-C)/2 UPWARD from U'->right -> ray U'A!
    Up = (860, 920)
    Udir = (1680, 920)
    d.add_point(Up, "U'"); d.add_point(Udir)
    d.construct_line(Up, Udir); d.style(color="sky", pattern="solid", weight="thin")
    l_bc = g.Line(Up, Udir)
    l_upa = r.copy_angle_to_ray(d, vD, ag1, Ub, Up, Udir, same_orientation=True, ray_dst_exists=False)
    d.style(color="green", pattern="solid", weight="medium")
    ux, uy = l_upa.direction()
    if uy > 0:
        ux, uy = -ux, -uy
    A = (Up[0] + ux * ltp, Up[1] + uy * ltp)
    d.construct_circle_by_radius(Up, t_mid); d.style(color="sky", pattern="solid", weight="thin")
    c_tp = g.Circle(Up, ltp)
    d.construct_intersection(g.pick_safe_click_on_line(l_upa, [Up, Udir, A], bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_tp, [Up, Udir, A], bounds=BOUNDS))
    d.label_point(A, "A")
    d.select_objects(g.pick_safe_click_on_circle(c_tp, [Up, Udir, A], bounds=BOUNDS)); d.hide_selected()

    # Perp to U'A at A meets line BC at U!
    d.construct_perp(A, g.midpoint(Up, A)); d.style(color="green", pattern="solid", weight="thin")
    l_au = g.perp_line(A, l_upa)
    U = g.line_line_intersect(l_au, l_bc)
    d.construct_intersection(g.midpoint(A, U), g.pick_safe_click_on_line(l_bc, [Up, Udir, U], bounds=BOUNDS), "U")

    _complete_from_right_tri_UAUp(d, A, U, Up, p_mid, lp, q_mid, lq, fp_origin=(210, 620),
                                  l_bc_hide_pt=(Up[0] - 110.0, Up[1]))

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s84_ex05.png")
    d.drag_vertex(t2, [(660, 210), (575, 210), (620, 210)], step_dur=0.55)
    d.finish_problem("sketches/ch03/s84_ex05_tprime_B_minus_C_ratio_bc.gsp")


def build_s84_06(d: GSPDriver) -> None:
    """§84 Ex. 6: Construct triangle ABC given b, c, t_a."""
    d.begin_problem("videos/ch03_s84_ex06_b_c_ta.mp4")
    # EC = (b+c)*t_a / c! Build isosceles triangle AEC (AE=AC=b, base EC), then extend EA past A by c -> B!
    b1, b2, b_mid, lb = r.add_given_segment(d, (220, 220), (580, 220), labels=("b1", "b2"))  # b = 360
    c1, c2, c_mid, lc = r.add_given_segment(d, (220, 290), (490, 290), labels=("c1", "c2"))  # c = 270
    t1, t2, t_mid, lt = r.add_given_segment(d, (220, 360), (475, 360), labels=("t1", "t2"))  # t_a = 255 -> EC = 630*255/270 = 595 < 720!

    # Construct segment b + c and fourth proportional EC = (b+c)*t_a / c!
    P0 = (220, 500)
    X1 = (940, 500)
    X2 = (460, 1196)
    d.add_point(P0); d.add_point(X1)
    d.construct_ray(P0, X1); d.style(color="sky", pattern="solid", weight="thin")
    Pc = r.lay_off_on_ray(d, P0, X1, c_mid, lc, hide_ray=False, hide_dir_pt=False, ray_already_exists=True)
    Pbc = r.lay_off_on_ray(d, Pc, X1, b_mid, lb, hide_ray=False, hide_dir_pt=True, ray_already_exists=True)
    d.add_point(X2)
    d.construct_ray(P0, X2); d.style(color="sky", pattern="solid", weight="thin")
    Pt = r.lay_off_on_ray(d, P0, X2, t_mid, lt, hide_ray=False, hide_dir_pt=False, ray_already_exists=True)
    d.construct_segment(Pc, Pt); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_parallel(Pbc, g.midpoint(Pc, Pt)); d.style(color="sky", pattern="solid", weight="thin")
    par = g.parallel_line(Pbc, g.Line(Pc, Pt))
    Pec = g.line_line_intersect(par, g.Line(P0, X2))
    ray2_click = g.pick_safe_click_on_ray(P0, X2, [P0, X2, Pt, Pec], bounds=BOUNDS)
    d.construct_intersection(
        g.pick_safe_click_on_line(par, [P0, Pc, Pbc, Pt, Pec], bounds=BOUNDS),
        ray2_click,
    )
    Pec = r.find_actual_dot(d, Pec, radius=24)
    lec = g.dist(P0, Pec)
    d.select_objects(X2, ray2_click)
    d.hide_selected()
    d.construct_segment(P0, Pec); d.style(color="green", pattern="solid", weight="medium")
    ec_mid = g.midpoint(P0, Pec)

    # Construct isosceles triangle AEC with AE = AC = b and base EC = lec!
    E = (1180, 420)
    Edir = (1760, 740)
    d.add_point(E, "E"); d.add_point(Edir)
    d.construct_ray(E, Edir); d.style(color="sky", pattern="solid", weight="thin")
    C = r.lay_off_on_ray(d, E, Edir, ec_mid, lec, label="C", hide_ray=True, hide_dir_pt=True, ray_already_exists=True)
    d.construct_segment(E, C); d.style(color="green", pattern="solid", weight="medium")

    d.construct_circle_by_radius(E, b_mid); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_circle_by_radius(C, b_mid); d.style(color="sky", pattern="solid", weight="thin")
    ce, cc = g.Circle(E, lb), g.Circle(C, lb)
    a_pts = g.circle_circle_intersect(ce, cc)
    A = a_pts[0] if a_pts[0][0] < a_pts[1][0] else a_pts[1]
    d.construct_intersection(
        g.pick_safe_click_on_circle(ce, [E, C, a_pts[0], a_pts[1]], bounds=BOUNDS),
        g.pick_safe_click_on_circle(cc, [E, C, a_pts[0], a_pts[1]], bounds=BOUNDS),
    )
    d.label_point(A, "A")
    d.select_objects(
        g.pick_safe_click_on_circle(ce, [E, C, a_pts[0], a_pts[1]], bounds=BOUNDS),
        g.pick_safe_click_on_circle(cc, [E, C, a_pts[0], a_pts[1]], bounds=BOUNDS),
    )
    d.hide_selected()

    # Extend ray E -> A past A by length c -> B!
    d.construct_ray(E, A); d.style(color="sky", pattern="solid", weight="thin")
    l_ea = g.Line(E, A)
    ux, uy = l_ea.direction()
    if (A[0] - E[0]) * ux + (A[1] - E[1]) * uy < 0:
        ux, uy = -ux, -uy
    B = (A[0] + ux * lc, A[1] + uy * lc)
    d.construct_circle_by_radius(A, c_mid); d.style(color="sky", pattern="solid", weight="thin")
    c_c = g.Circle(A, lc)
    d.construct_intersection(
        g.midpoint(A, B),
        g.pick_safe_click_on_circle(c_c, [E, A, C, B], bounds=BOUNDS),
    )
    d.label_point(B, "B")
    d.select_objects(g.pick_safe_click_on_circle(c_c, [E, A, C, B], bounds=BOUNDS)); d.hide_selected()

    d.construct_segment(A, B); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_segment(B, C); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_segment(C, A); d.style(color="blue", pattern="solid", weight="thick")
    # Show parallel angle bisector AU || EC!
    d.construct_parallel(A, g.midpoint(E, C)); d.style(color="green", pattern="solid", weight="medium")
    U = g.line_line_intersect(g.parallel_line(A, g.Line(E, C)), g.Line(B, C))
    d.construct_intersection(g.midpoint(A, U), g.midpoint(B, C), "U")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s84_ex06.png")
    d.drag_vertex(t2, [(500, 360), (445, 360), (475, 360)], step_dur=0.55)
    d.finish_problem("sketches/ch03/s84_ex06_b_c_ta.gsp")


def build_s84_07(d: GSPDriver) -> None:
    """§84 Ex. 7: Construct triangle ABC given t_a, m_b, b : c."""
    d.begin_problem("videos/ch03_s84_ex07_ta_mb_ratio_bc.mp4")
    # Identity: (p + 2q)^2 * k^2 = 4*m_b^2 + 2*((p+q)^2/(pq)) * t_a^2 where b = pk, c = qk!
    # Choose t_a = 175, m_b = 185, p = 180, q = 120 (3:2):
    # g = sqrt(pq) = 146.97, u = (300/146.97)*175 = 357.2, v = u*sqrt(2) = 505.2, 2*m_b = 370 -> w = sqrt(370^2+505.2^2) = 626.2!
    # p+2q = 420 -> k = 1.491 -> b = 268.4, c = 178.9 -> EC = (b+c)*t_a/c = 447.3*175/178.9 = 437.5 < 2b = 536.8! SUPER CLEAN!
    t1, t2, t_mid, lt = r.add_given_segment(d, (190, 200), (365, 200), labels=("t1", "t2"))
    m1, m2, m_mid, lm = r.add_given_segment(d, (190, 260), (375, 260), labels=("m1", "m2"))
    p1, p2, p_mid, lp = r.add_given_segment(d, (190, 320), (370, 320), labels=("p1", "p2"))
    q1, q2, q_mid, lq = r.add_given_segment(d, (190, 380), (310, 380), labels=("q1", "q2"))

    # Step 1: On horizontal ray from S0=(190, 520), lay off p, then q (giving p+q at S2), then q again (giving p+2q at S3)!
    # Mean proportional g = sqrt(p*q) via semicircle on S0-S2 + perp at S1!
    S0 = (190, 520)
    Sdir = (760, 520)
    d.add_point(S0); d.add_point(Sdir)
    d.construct_ray(S0, Sdir); d.style(color="sky", pattern="solid", weight="thin")
    S1 = r.lay_off_on_ray(d, S0, Sdir, p_mid, lp, hide_ray=False, hide_dir_pt=False, ray_already_exists=True)
    S2 = r.lay_off_on_ray(d, S1, Sdir, q_mid, lq, hide_ray=False, hide_dir_pt=False, ray_already_exists=True)
    S3 = r.lay_off_on_ray(d, S2, Sdir, q_mid, lq, hide_ray=True, hide_dir_pt=True, ray_already_exists=True)
    d.construct_segment(S0, S2); d.style(color="sky", pattern="solid", weight="thin")
    mid_pq = g.midpoint(S0, S2)
    d.construct_midpoint(g.lerp(S1, S2, 0.5))
    f_b_pq = d.vnc.get_frame() if hasattr(d.vnc, "get_frame") else None
    d.construct_circle(mid_pq, S0); d.style(color="sky", pattern="solid", weight="thin")
    c_pq = g.Circle(mid_pq, (lp + lq) / 2.0)
    cpq_click = r.pick_clean_click_on_circle(d, c_pq, [S0, S1, S2, mid_pq], f_before=f_b_pq)
    d.construct_perp(S1, g.lerp(S1, S2, 0.5)); d.style(color="sky", pattern="solid", weight="thin")
    p_s1 = g.perp_line(S1, g.Line(S0, S2))
    g_pts = g.line_circle_intersect(p_s1, c_pq)
    Gpt = g_pts[0] if g_pts[0][1] < g_pts[1][1] else g_pts[1]
    d.construct_intersection(
        g.pick_safe_click_on_line(p_s1, [S0, S1, S2, mid_pq, g_pts[0], g_pts[1]], bounds=BOUNDS),
        cpq_click,
    )
    Gpt = r.find_actual_dot(d, Gpt, radius=24)
    d.select_objects(cpq_click); d.hide_selected()
    d.construct_segment(S1, Gpt); d.style(color="green", pattern="solid", weight="medium")
    lg = g.dist(S1, Gpt)
    g_mid = g.midpoint(S1, Gpt)
    s2_mid = g.lerp(S1, S2, 0.5)

    # Step 2: u = (p+q)*t_a / g, and EC = (p+q)*t_a / q (both use clean segment S0-S2 before S0-S3 is drawn!)
    o_u, Xu, lu = _fourth_prop(d, (190, 680), g_mid, lg, s2_mid, lp + lq, t_mid, lt, dx1=380, dx2=120, dy2=390)
    u_mid = g.lerp(o_u, Xu, 0.72)
    o_e, Xe, lec = _fourth_prop(d, (1320, 210), q_mid, lq, s2_mid, lp + lq, t_mid, lt, dx1=360, dx2=90, dy2=460)
    # Now draw segment S0-S3 (click strictly between S2 and S3 -> zero overlap!)
    d.construct_segment(S0, S3); d.style(color="sky", pattern="solid", weight="thin")

    # Step 3: Right triangle with legs u, u -> hyp v = u*sqrt(2); then right triangle with legs v and 2*m_b -> hyp w = (p+2q)*k!
    # At o_u, perp to o_u-Xu -> circle(o_u, Xu) gives U2 so Xu-U2 = v!
    d.construct_perp(o_u, u_mid); d.style(color="sky", pattern="solid", weight="thin")
    p_u = g.perp_line(o_u, g.Line(o_u, Xu))
    d.construct_circle(o_u, Xu); d.style(color="sky", pattern="solid", weight="thin")
    c_u = g.Circle(o_u, lu)
    u2_pts = g.line_circle_intersect(p_u, c_u)
    U2 = u2_pts[0] if u2_pts[0][0] > u2_pts[1][0] else u2_pts[1]
    d.construct_intersection(
        g.pick_safe_click_on_line(p_u, [o_u, Xu, u2_pts[0], u2_pts[1]], bounds=BOUNDS),
        g.pick_safe_click_on_circle(c_u, [o_u, Xu, u2_pts[0], u2_pts[1]], bounds=BOUNDS),
    )
    d.select_objects(g.pick_safe_click_on_circle(c_u, [o_u, Xu, u2_pts[0], u2_pts[1]], bounds=BOUNDS))
    d.hide_selected()
    d.construct_segment(Xu, U2); d.style(color="green", pattern="solid", weight="medium")
    lv = g.dist(Xu, U2)

    # Perp to Xu-U2 at U2 -> lay off 2*m_b (m_b twice) DOWN-RIGHT -> Wpt so Xu-Wpt = w!
    d.construct_perp(U2, g.midpoint(Xu, U2)); d.style(color="sky", pattern="solid", weight="thin")
    p_v = g.perp_line(U2, g.Line(Xu, U2))
    vx, vy = p_v.direction()
    if vx < 0:
        vx, vy = -vx, -vy  # go down-right cleanly inside wide-open center canvas!
    Vdir = (U2[0] + vx * 460.0, U2[1] + vy * 460.0)
    d.add_point(Vdir)
    # Hide full line p_v before constructing clean ray U2 -> Vdir so W1 (185px) and Wpt (370px) have ZERO overlap!
    d.select_objects((U2[0] + vx * 90.0, U2[1] + vy * 90.0))
    d.hide_selected()
    W1 = r.lay_off_on_ray(d, U2, Vdir, m_mid, lm, hide_ray=False, hide_dir_pt=False, ray_already_exists=False)
    W1 = r.find_actual_dot(d, W1, radius=24)
    Wpt = r.lay_off_on_ray(d, W1, Vdir, m_mid, lm, hide_ray=True, hide_dir_pt=True, ray_already_exists=True)
    Wpt = r.find_actual_dot(d, Wpt, radius=24)
    d.construct_segment(Xu, Wpt); d.style(color="purple", pattern="solid", weight="medium")
    lw = g.dist(Xu, Wpt)
    w_mid = g.midpoint(Xu, Wpt)

    # Step 4: b = w * p / (p+2q), c = w * q / (p+2q) (EC already computed above!)
    s3_mid = g.lerp(S2, S3, 0.5)
    o_b, Xb, lb = _fourth_prop(d, (880, 210), s3_mid, lp + 2 * lq, p_mid, lp, w_mid, lw, dx1=480, dx2=120, dy2=300)
    o_c, Xc, lc = _fourth_prop(d, (880, 540), s3_mid, lp + 2 * lq, q_mid, lq, w_mid, lw, dx1=480, dx2=120, dy2=220)
    b_mid_c = g.midpoint(o_b, Xb)
    c_mid_c = g.midpoint(o_c, Xc)
    ec_mid_c = g.midpoint(o_e, Xe)

    # Step 5: Construct triangle ABC from (b, c, EC) just like Ex. 6!
    E = (1160, 820)
    Edir = (1760, 920)
    d.add_point(E, "E"); d.add_point(Edir)
    d.construct_ray(E, Edir); d.style(color="sky", pattern="solid", weight="thin")
    C = r.lay_off_on_ray(d, E, Edir, ec_mid_c, lec, label="C", hide_ray=True, hide_dir_pt=True, ray_already_exists=True)
    d.construct_segment(E, C); d.style(color="green", pattern="solid", weight="thin")

    d.construct_circle_by_radius(E, b_mid_c); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_circle_by_radius(C, b_mid_c); d.style(color="sky", pattern="solid", weight="thin")
    ce, cc = g.Circle(E, lb), g.Circle(C, lb)
    a_pts = g.circle_circle_intersect(ce, cc)
    A = a_pts[0] if a_pts[0][1] > a_pts[1][1] else a_pts[1]
    d.construct_intersection(
        g.pick_safe_click_on_circle(ce, [E, C, a_pts[0], a_pts[1]], bounds=BOUNDS),
        g.pick_safe_click_on_circle(cc, [E, C, a_pts[0], a_pts[1]], bounds=BOUNDS),
    )
    d.label_point(A, "A")
    d.select_objects(
        g.pick_safe_click_on_circle(ce, [E, C, a_pts[0], a_pts[1]], bounds=BOUNDS),
        g.pick_safe_click_on_circle(cc, [E, C, a_pts[0], a_pts[1]], bounds=BOUNDS),
    )
    d.hide_selected()

    d.construct_ray(E, A); d.style(color="sky", pattern="solid", weight="thin")
    ux, uy = g.Line(E, A).direction()
    if (A[0] - E[0]) * ux + (A[1] - E[1]) * uy < 0:
        ux, uy = -ux, -uy
    B = (A[0] + ux * lc, A[1] + uy * lc)
    d.construct_circle_by_radius(A, c_mid_c); d.style(color="sky", pattern="solid", weight="thin")
    c_c = g.Circle(A, lc)
    d.construct_intersection(g.midpoint(A, B), g.pick_safe_click_on_circle(c_c, [E, A, C, B], bounds=BOUNDS))
    d.label_point(B, "B")
    d.select_objects(g.pick_safe_click_on_circle(c_c, [E, A, C, B], bounds=BOUNDS)); d.hide_selected()

    d.construct_segment(A, B); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_segment(B, C); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_segment(C, A); d.style(color="blue", pattern="solid", weight="thick")
    Mb = g.midpoint(A, C)
    d.construct_midpoint(Mb, "Mb")
    d.construct_segment(B, Mb); d.style(color="purple", pattern="solid", weight="medium")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s84_ex07.png")
    d.drag_vertex(m2, [(400, 260), (355, 260), (375, 260)], step_dur=0.55)
    d.finish_problem("sketches/ch03/s84_ex07_ta_mb_ratio_bc.gsp")


def build_s84_08(d: GSPDriver) -> None:
    """§84 Ex. 8: If AO || BC, the internal and external bisectors AU, AU' of angle A are equal."""
    d.begin_problem("videos/ch03_s84_ex08_AO_parallel_BC_equal_bisectors.mp4")
    O = (1020, 740)
    R = 300.0
    Rpt = (O[0] + R, O[1])
    d.add_point(O, "O"); d.add_point(Rpt)
    d.construct_circle(O, Rpt); d.style(color="purple", pattern="solid", weight="medium")
    c_o = g.Circle(O, R)

    # Horizontal chord BC in lower half of circle (y = 940 -> x = O_x ± sqrt(300^2 - 200^2) = O_x ± 223.6)
    dx = math.sqrt(R * R - 200.0 * 200.0)
    B = (O[0] - dx, O[1] + 200.0)
    C = (O[0] + dx, O[1] + 200.0)
    d.add_point(B, "B"); d.add_point(C, "C")
    d.construct_line(B, C); d.style(color="sky", pattern="solid", weight="thin")
    l_bc = g.Line(B, C)

    # Line through O parallel to BC meets circle (O, R) at A (left side -> AO || BC)!
    d.construct_parallel(O, g.midpoint(B, C)); d.style(color="green", pattern="solid", weight="medium")
    l_ao = g.parallel_line(O, l_bc)
    A = (O[0] - R, O[1])
    d.construct_intersection(
        g.pick_safe_click_on_line(l_ao, [O, Rpt, A], bounds=BOUNDS),
        g.pick_safe_click_on_circle(c_o, [O, Rpt, B, C, A], bounds=BOUNDS),
    )
    d.label_point(A, "A")

    d.construct_segment(A, B); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_segment(B, C); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_segment(C, A); d.style(color="blue", pattern="solid", weight="thick")

    # Internal bisector AU and external bisector AU' perp to AU at A -> both meet line BC!
    d.construct_angle_bisector(B, A, C); d.style(color="red", pattern="solid", weight="medium")
    lb = g.dist(A, C); lc = g.dist(A, B)
    U = ((lb * B[0] + lc * C[0]) / (lb + lc), (lb * B[1] + lc * C[1]) / (lb + lc))
    l_au = g.Line(A, U)
    d.construct_intersection(g.midpoint(A, U), g.midpoint(B, C), "U")

    d.construct_perp(A, g.midpoint(A, U)); d.style(color="red", pattern="solid", weight="medium")
    l_aup = g.perp_line(A, l_au)
    Up = g.line_line_intersect(l_aup, l_bc)
    d.construct_intersection(g.midpoint(A, Up), g.lerp(Up, B, 0.5), "U'")
    # Circle (A, U) passes right through U' proving AU = AU'!
    d.construct_circle(A, U); d.style(color="green", pattern="solid", weight="thin")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s84_ex08.png")
    d.drag_vertex(B, [(850, 995), (760, 890), B], step_dur=0.55)
    d.finish_problem("sketches/ch03/s84_ex08_AO_parallel_BC_equal_bisectors.gsp")


def build_s84_09(d: GSPDriver) -> None:
    """§84 Ex. 9: Construct triangle ABC given side AB and angle A so the two bisectors of A are equal."""
    d.begin_problem("videos/ch03_s84_ex09_side_angle_equal_bisectors.mp4")
    # Given AB (length 420) and angle A = 48 deg:
    # Bisect angle A -> AU, perp at A -> AU'; bisect right angle U-A-U' -> line at 45 deg;
    # Line through B parallel to that 45 deg line meets ray AC at C, AU at U, AU' at U' with AU = AU'!
    c1, c2, c_mid, lc = r.add_given_segment(d, (220, 230), (640, 230), labels=("c1", "c2"))
    vA, a1, a2 = r.add_given_angle(d, (240, 480), len_ray=150.0, deg1=0.0, deg2=-48.0, label="A0")

    A = (660, 620)
    Adir = (1460, 620)
    d.add_point(A, "A"); d.add_point(Adir)
    d.construct_ray(A, Adir); d.style(color="sky", pattern="solid", weight="thin")
    # Copy angle A downward-right from ray A->Adir to place ray AB!
    l_ab = r.copy_angle_to_ray(d, vA, a1, a2, A, Adir, same_orientation=False, ray_dst_exists=False)
    d.style(color="sky", pattern="solid", weight="thin")
    ux, uy = l_ab.direction()
    if uy < 0:
        ux, uy = -ux, -uy
    B = (A[0] + ux * lc, A[1] + uy * lc)
    d.construct_circle_by_radius(A, c_mid); d.style(color="sky", pattern="solid", weight="thin")
    c_c = g.Circle(A, lc)
    d.construct_intersection(g.pick_safe_click_on_line(l_ab, [A, Adir, B], bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_c, [A, Adir, B], bounds=BOUNDS))
    d.label_point(B, "B")
    d.select_objects(g.pick_safe_click_on_circle(c_c, [A, Adir, B], bounds=BOUNDS)); d.hide_selected()

    # Internal bisector AU & external bisector AU' (perp to AU at A)
    d.construct_angle_bisector(Adir, A, B); d.style(color="green", pattern="solid", weight="medium")
    # Point U0 on internal bisector at dist 220 from A
    ang_bis = math.radians(24.0)
    U0 = (A[0] + 220.0 * math.cos(ang_bis), A[1] + 220.0 * math.sin(ang_bis))
    d.add_point(U0)
    d.construct_perp(A, U0); d.style(color="green", pattern="solid", weight="medium")
    # Point Up0 on external bisector (angle 24 + 90 = 114 deg) at dist 220 from A
    ang_ext = math.radians(114.0)
    Up0 = (A[0] + 220.0 * math.cos(ang_ext), A[1] + 220.0 * math.sin(ang_ext))
    d.add_point(Up0)

    # Bisect right angle U0-A-Up0 -> 45 deg line l45!
    d.construct_angle_bisector(U0, A, Up0); d.style(color="purple", pattern="solid", weight="thin")
    ang_45 = math.radians(69.0)
    P45 = (A[0] + 260.0 * math.cos(ang_45), A[1] + 260.0 * math.sin(ang_45))

    # Parallel to l45 through B meets ray A->Adir at C, internal bisector at U, external bisector at U'!
    # Wait: BC should go UP-RIGHT from B=(941, 932) toward ray A->Adir (y=620)!
    # Angle 69 deg goes down-right! The OTHER bisector of the right angle (angle 24 - 45 = -21 deg!) goes UP-RIGHT!!
    # Let's use Up0 at angle 24 - 90 = -66 deg (above ray AC)! Then bisector of U0(24)-A-Up0(-66) is at -21 deg (UP-RIGHT)!!
    # Even better, bisect U0-A-Up0_top AND draw parallel through B -> hits ray A->Adir cleanly at C!
    Up0_top = (A[0] + 220.0 * math.cos(math.radians(-66.0)), A[1] + 220.0 * math.sin(math.radians(-66.0)))
    d.add_point(Up0_top)
    d.construct_angle_bisector(U0, A, Up0_top); d.style(color="purple", pattern="solid", weight="thin")
    l_m21 = g.Line(A, (A[0] + 260.0 * math.cos(math.radians(-21.0)), A[1] + 260.0 * math.sin(math.radians(-21.0))))
    d.construct_parallel(B, g.pick_safe_click_on_line(l_m21, [A, Adir, B, U0, Up0, Up0_top], bounds=BOUNDS))
    d.style(color="sky", pattern="solid", weight="thin")
    l_bc = g.parallel_line(B, l_m21)
    C = g.line_line_intersect(l_bc, g.Line(A, Adir))
    U = g.line_line_intersect(l_bc, g.Line(A, U0))
    Up = g.line_line_intersect(l_bc, g.Line(A, Up0))
    avoid = [A, Adir, B, C, U, Up, U0, Up0, Up0_top]
    d.construct_intersection(g.pick_safe_click_on_line(l_bc, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_line(g.Line(A, Adir), avoid, bounds=BOUNDS), "C")
    d.construct_intersection(g.pick_safe_click_on_line(l_bc, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_line(g.Line(A, U0), avoid, bounds=BOUNDS), "U")
    d.construct_intersection(g.pick_safe_click_on_line(l_bc, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_line(g.Line(A, Up0), avoid, bounds=BOUNDS), "U'")
    # Circle (A, U) passes through U' verifying AU = AU'!
    d.construct_circle(A, U); d.style(color="purple", pattern="solid", weight="thin")
    d.construct_segment(A, B); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_segment(B, C); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_segment(C, A); d.style(color="blue", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s84_ex09.png")
    d.drag_vertex(c2, [(685, 230), (595, 230), (640, 230)], step_dur=0.55)
    d.finish_problem("sketches/ch03/s84_ex09_side_angle_equal_bisectors.gsp")


def build_s84_10(d: GSPDriver) -> None:
    """§84 Ex. 10: Construct triangle ABC given side BC and altitude foot D so the two bisectors of B are equal."""
    d.begin_problem("videos/ch03_s84_ex10_side_alt_foot_equal_bisectors.mp4")
    # Given BC (B=(560, 980), C=(1220, 980), BC=660) and altitude foot D=(1020, 980) (CD=200):
    # Circle on diameter BC meets circle(C, CD) at P! Line BP meets perp to BC at D in vertex A!
    # Then angle A - angle C = 90 deg, so the two bisectors of angle B are equal (BU = BU')!
    B, C, D = (560, 980), (1220, 980), (1020, 980)
    d.add_point(B, "B"); d.add_point(C, "C")
    d.construct_segment(B, C); d.style(color="blue", pattern="solid", weight="thick")
    d.add_point(D, "D")  # snaps right onto segment BC!

    # Circle on diameter BC & circle(C, D) intersect at P!
    M = g.midpoint(B, C)
    d.construct_midpoint(M, "M")
    d.construct_circle(M, B); d.style(color="purple", pattern="solid", weight="thin")
    d.construct_circle(C, D); d.style(color="green", pattern="solid", weight="medium")
    c_bc = g.Circle(M, g.dist(M, B))
    c_cd = g.Circle(C, g.dist(C, D))
    p_pts = g.circle_circle_intersect(c_bc, c_cd)
    P = p_pts[0] if p_pts[0][1] < p_pts[1][1] else p_pts[1]
    d.construct_intersection(
        g.pick_safe_click_on_circle(c_bc, [B, C, D, M, p_pts[0], p_pts[1]], bounds=BOUNDS),
        g.pick_safe_click_on_circle(c_cd, [B, C, D, M, p_pts[0], p_pts[1]], bounds=BOUNDS),
    )
    d.label_point(P, "P")

    # Line BP meets perpendicular to BC at D in A!
    d.construct_line(B, P); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_perp(D, g.lerp(B, D, 0.45)); d.style(color="sky", pattern="solid", weight="thin")
    l_bp = g.Line(B, P)
    l_ad = g.perp_line(D, g.Line(B, C))
    A = g.line_line_intersect(l_bp, l_ad)
    d.construct_intersection(
        g.pick_safe_click_on_line(l_bp, [B, P, A], bounds=BOUNDS),
        g.pick_safe_click_on_line(l_ad, [D, A], bounds=BOUNDS),
        "A",
    )
    d.construct_segment(A, B); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_segment(A, C); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_segment(C, P); d.style(color="green", pattern="solid", weight="medium")

    # Verify the two bisectors of angle B are equal (BU = BU' on line AC)!
    d.construct_line(A, C); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_angle_bisector(A, B, C); d.style(color="red", pattern="solid", weight="medium")
    la = g.dist(B, C); lc = g.dist(B, A)
    U = ((la * A[0] + lc * C[0]) / (la + lc), (la * A[1] + lc * C[1]) / (la + lc))
    l_bu = g.Line(B, U)
    d.construct_intersection(g.midpoint(B, U), g.midpoint(A, C), "U")
    d.construct_perp(B, g.midpoint(B, U)); d.style(color="red", pattern="solid", weight="medium")
    l_bup = g.perp_line(B, l_bu)
    Up = g.line_line_intersect(l_bup, g.Line(A, C))
    d.construct_intersection(g.midpoint(B, Up), g.pick_safe_click_on_line(g.Line(A, C), [A, C, U, Up], bounds=BOUNDS), "U'")
    d.construct_circle(B, U); d.style(color="red", pattern="solid", weight="thin")  # passes through U'!

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s84_ex10.png")
    d.drag_vertex(D, [(960, 980), (1070, 980), (1020, 980)], step_dur=0.55)
    d.finish_problem("sketches/ch03/s84_ex10_side_alt_foot_equal_bisectors.gsp")


# ============================================================================
# §86 (p. 65, Exercises 1–4)
# ============================================================================

def build_s86_01(d: GSPDriver) -> None:
    """§86 Ex. 1: Construct triangle ABC given a, A, and bc (via k = sqrt(bc))."""
    d.begin_problem("videos/ch03_s86_ex01_a_A_bc.mp4")
    # a = 420, A = 58 deg -> R = 247.6, 2R = 495.3; k = sqrt(bc) = 390 -> h_a = k^2/(2R) = 307.1 (72px below E_hi)!
    a1, a2, a_mid, la = r.add_given_segment(d, (210, 220), (630, 220), labels=("a1", "a2"))
    k1, k2, k_mid, lk = r.add_given_segment(d, (210, 290), (600, 290), labels=("k1", "k2"))
    vA, ag1, ag2 = r.add_given_angle(d, (230, 500), len_ray=150.0, deg1=0.0, deg2=-58.0, label="A0")

    # Place chord BC = a and circumcircle (O, R) subtending angle A!
    B = (980, 1080)
    Bdir = (1620, 1080)
    d.add_point(B, "B"); d.add_point(Bdir)
    d.construct_ray(B, Bdir); d.style(color="sky", pattern="solid", weight="thin")
    C = r.lay_off_on_ray(d, B, Bdir, a_mid, la, label="C", hide_ray=True, hide_dir_pt=True, ray_already_exists=True)
    d.construct_segment(B, C); d.style(color="blue", pattern="solid", weight="thick")

    l_tan = r.copy_angle_to_ray(d, vA, ag1, ag2, B, C, same_orientation=False, ray_dst_exists=True)
    d.style(color="sky", pattern="solid", weight="thin")
    d.construct_perp(B, g.pick_safe_click_on_line(l_tan, [B, C], bounds=BOUNDS)); d.style(color="sky", pattern="solid", weight="thin")
    l_bo = g.perp_line(B, l_tan)
    M = g.midpoint(B, C)
    d.construct_midpoint(M)
    d.construct_perp(M, g.lerp(B, C, 0.25)); d.style(color="sky", pattern="solid", weight="thin")
    pb = g.perp_line(M, g.Line(B, C))
    O = g.line_line_intersect(l_bo, pb)
    R = g.dist(O, B)
    d.construct_intersection(g.pick_safe_click_on_line(l_bo, [B, C, M, O], bounds=BOUNDS),
                             g.pick_safe_click_on_line(pb, [B, C, M, O], bounds=BOUNDS), "O")
    d.construct_circle(O, B); d.style(color="purple", pattern="solid", weight="medium")
    c_o = g.Circle(O, R)

    # Diameter 2R along pb (top point E_hi to bottom point E_lo)
    e_pts = g.line_circle_intersect(pb, c_o)
    E_hi = e_pts[0] if e_pts[0][1] < e_pts[1][1] else e_pts[1]
    E_lo = e_pts[1] if E_hi == e_pts[0] else e_pts[0]
    d.construct_intersection(g.pick_safe_click_on_line(pb, [O, B, C, M, E_hi, E_lo], bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_o, [O, B, C, M, E_hi, E_lo], bounds=BOUNDS))
    d.construct_segment(E_hi, E_lo); d.style(color="sky", pattern="solid", weight="thin")
    diam_mid = g.lerp(E_hi, O, 0.5)

    # Third proportional h_a = k^2 / (2R) via _fourth_prop(2R, k, k)!
    o_h, Xh, lha = _fourth_prop(d, (210, 620), diam_mid, 2 * R, k_mid, lk, k_mid, lk, dx1=540, dx2=150, dy2=450)
    ha_mid = g.midpoint(o_h, Xh)

    # Lay off h_a upward from M along pb -> Hpt; parallel to BC through Hpt meets (O, R) at A!
    Hpt = (M[0], M[1] - lha)
    f_b_ha = d.vnc.get_frame() if hasattr(d.vnc, "get_frame") else None
    d.construct_circle_by_radius(M, ha_mid); d.style(color="sky", pattern="solid", weight="thin")
    c_ha = g.Circle(M, lha)
    cha_click = r.pick_clean_click_on_circle(d, c_ha, [O, M, B, C, E_hi, E_lo, Hpt], f_before=f_b_ha)
    d.construct_intersection(g.pick_safe_click_on_line(pb, [O, M, E_hi, E_lo, Hpt], bounds=BOUNDS), cha_click)
    Hpt = r.find_actual_dot(d, Hpt, radius=24)
    d.select_objects(cha_click); d.hide_selected()

    d.construct_parallel(Hpt, g.lerp(B, M, 0.5)); d.style(color="green", pattern="solid", weight="medium")
    l_par = g.parallel_line(Hpt, g.Line(B, C))
    a_pts = g.line_circle_intersect(l_par, c_o)
    A = a_pts[0] if a_pts[0][0] < a_pts[1][0] else a_pts[1]
    par_click = (Hpt[0] - 260.0, Hpt[1])
    d.construct_intersection(
        par_click,
        g.pick_safe_click_on_circle(c_o, [O, B, C, E_hi, E_lo, a_pts[0], a_pts[1]], bounds=BOUNDS),
    )
    A = r.find_actual_dot(d, A, radius=32)
    d.label_point(A, "A")
    d.construct_segment(A, B); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_segment(A, C); d.style(color="blue", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s86_ex01.png")
    d.drag_vertex(k2, [(625, 290), (565, 290), (600, 290)], step_dur=0.55)
    d.finish_problem("sketches/ch03/s86_ex01_a_A_bc.gsp")


def build_s86_02(d: GSPDriver) -> None:
    """§86 Ex. 2: Construct triangle ABC given h_a, t_a, and bc (via k = sqrt(bc))."""
    d.begin_problem("videos/ch03_s86_ex02_ha_ta_bc.mp4")
    # h_a = 320, t_a = 350, k = sqrt(bc) = 420 -> 2R = k^2/h_a = 551.25 -> R = 275.6! Then §78 Ex. 5!
    h1, h2, h_mid, lh = r.add_given_segment(d, (210, 210), (530, 210), labels=("h1", "h2"))
    t1, t2, t_mid, lt = r.add_given_segment(d, (210, 280), (560, 280), labels=("t1", "t2"))
    k1, k2, k_mid, lk = r.add_given_segment(d, (210, 350), (630, 350), labels=("k1", "k2"))

    # Third proportional 2R = k^2 / h_a -> midpoint gives R!
    o_d, Xd, l2r = _fourth_prop(d, (210, 480), h_mid, lh, k_mid, lk, k_mid, lk, dx1=480, dx2=140, dy2=560)
    R_mid_pt = g.midpoint(o_d, Xd)
    d.construct_midpoint(R_mid_pt)
    d.construct_segment(o_d, R_mid_pt); d.style(color="purple", pattern="solid", weight="medium")
    R = l2r / 2.0
    r_seg_click = g.midpoint(o_d, R_mid_pt)

    # Now §78 Ex. 5 (R, h_a, t_a)!
    D = (1020, 980)
    Ddir = (1660, 980)
    d.add_point(D, "D"); d.add_point(Ddir)
    d.construct_line(D, Ddir); d.style(color="sky", pattern="solid", weight="thin")
    l_bc = g.Line(D, Ddir)
    d.construct_perp(D, g.midpoint(D, Ddir)); d.style(color="sky", pattern="solid", weight="thin")
    l_ad = g.perp_line(D, l_bc)
    A = (D[0], D[1] - lh)
    d.construct_circle_by_radius(D, h_mid); d.style(color="sky", pattern="solid", weight="thin")
    c_h = g.Circle(D, lh)
    d.construct_intersection(g.pick_safe_click_on_line(l_ad, [D, Ddir, A], bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_h, [D, Ddir, A], bounds=BOUNDS))
    d.label_point(A, "A")
    d.select_objects(g.pick_safe_click_on_circle(c_h, [D, Ddir, A], bounds=BOUNDS)); d.hide_selected()

    d.construct_circle_by_radius(A, t_mid); d.style(color="sky", pattern="solid", weight="thin")
    c_t = g.Circle(A, lt)
    u_pts = g.line_circle_intersect(l_bc, c_t)
    U = u_pts[0] if u_pts[0][0] > u_pts[1][0] else u_pts[1]
    d.construct_intersection(g.pick_safe_click_on_line(l_bc, [D, Ddir, u_pts[0], u_pts[1]], bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_t, [A, D, u_pts[0], u_pts[1]], bounds=BOUNDS))
    d.label_point(U, "U")
    d.select_objects(g.pick_safe_click_on_circle(c_t, [A, D, u_pts[0], u_pts[1]], bounds=BOUNDS)); d.hide_selected()
    d.construct_line(A, U); d.style(color="green", pattern="solid", weight="medium")
    l_au = g.Line(A, U)

    d.select_objects(g.midpoint(A, U)); d.transform("mark_mirror")
    d.select_objects(D); d.transform("reflect")
    proj = l_au.project(D)
    Dp = (2.0 * proj[0] - D[0], 2.0 * proj[1] - D[1])
    d.construct_ray(A, Dp); d.style(color="purple", pattern="solid", weight="thin")
    O = r.lay_off_on_ray(d, A, Dp, r_seg_click, R, label="O", hide_ray=True, hide_dir_pt=True, ray_already_exists=True)

    d.construct_circle(O, A); d.style(color="purple", pattern="solid", weight="medium")
    c_o = g.Circle(O, R)
    bc = g.line_circle_intersect(l_bc, c_o)
    B = bc[0] if bc[0][0] < bc[1][0] else bc[1]
    C = bc[1] if B == bc[0] else bc[0]
    d.construct_intersection(g.pick_safe_click_on_line(l_bc, [D, Ddir, U, O, B, C], bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_o, [A, D, U, O, B, C], bounds=BOUNDS))
    d.label_point(B, "B"); d.label_point(C, "C")
    d.construct_segment(A, B); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_segment(B, C); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_segment(C, A); d.style(color="blue", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s86_ex02.png")
    d.drag_vertex(k2, [(660, 350), (600, 350), (630, 350)], step_dur=0.55)
    d.finish_problem("sketches/ch03/s86_ex02_ha_ta_bc.gsp")


def build_s86_03(d: GSPDriver) -> None:
    """§86 Ex. 3: Chords AB, AC from fixed A with constant product AB*AC => BC is tangent to fixed circle (A, h_a)."""
    d.begin_problem("videos/ch03_s86_ex03_constant_chord_product_envelope.mp4")
    # Circle (O, R=320), fixed A on top of (O), fixed tangent circle (A, h_a=310) since AB*AC = 2R*h_a = const!
    O = (1040, 780)
    R = 320.0
    A = (O[0], O[1] - R)
    d.add_point(O, "O"); d.add_point(A, "A")
    d.construct_circle(O, A); d.style(color="black", pattern="solid", weight="thick")
    c_o = g.Circle(O, R)

    # Fixed radius segment k -> fixed circle (A, h_a) = envelope of BC!
    h_pt = (A[0] + 300.0, A[1])
    d.add_point(h_pt)
    d.construct_circle(A, h_pt); d.style(color="purple", pattern="solid", weight="medium")
    c_env = g.Circle(A, 300.0)

    # Movable tangency point T on envelope circle (A, h_a)
    ang_t = math.radians(72.0)
    T = (A[0] + 300.0 * math.cos(ang_t), A[1] + 300.0 * math.sin(ang_t))
    d.add_point(T, "T")
    d.construct_segment(A, T); d.style(color="green", pattern="solid", weight="medium")
    d.construct_perp(T, g.midpoint(A, T)); d.style(color="blue", pattern="solid", weight="medium")
    l_bc = g.perp_line(T, g.Line(A, T))
    bc = g.line_circle_intersect(l_bc, c_o)
    B = bc[0] if bc[0][0] < bc[1][0] else bc[1]
    C = bc[1] if B == bc[0] else bc[0]
    d.construct_intersection(g.pick_safe_click_on_line(l_bc, [O, A, T, B, C], bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_o, [O, A, T, B, C], bounds=BOUNDS))
    d.label_point(B, "B"); d.label_point(C, "C")
    d.construct_segment(A, B); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_segment(A, C); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_segment(B, C); d.style(color="red", pattern="solid", weight="thick")

    # Construct dynamic locus of tangent line BC as T moves around circle (A, h_a)!
    d.select_objects(g.lerp(B, T, 0.5), T)
    d.construct("locus")
    d.style(color="sky", pattern="solid", weight="thin")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s86_ex03.png")
    # Drag T along envelope circle (A, 300)
    t_drag1 = (A[0] + 300.0 * math.cos(math.radians(108.0)), A[1] + 300.0 * math.sin(math.radians(108.0)))
    t_drag2 = (A[0] + 300.0 * math.cos(math.radians(55.0)), A[1] + 300.0 * math.sin(math.radians(55.0)))
    d.drag_vertex(T, [t_drag1, t_drag2, T], step_dur=0.65)
    d.finish_problem("sketches/ch03/s86_ex03_constant_chord_product_envelope.gsp")


def build_s86_04(d: GSPDriver) -> None:
    """§86 Ex. 4: Product of distances from P on circumcircle to sides of ABC equals product to sides of tangential triangle."""
    d.begin_problem("videos/ch03_s86_ex04_circumcircle_point_tangential_distances.mp4")
    # Acute triangle ABC so tangential triangle A'B'C' fits nicely inside BOUNDS!
    O = (1040, 760)
    R = 230.0
    A = (O[0] - 40.0, O[1] - math.sqrt(R * R - 1600.0))
    B = (O[0] - 205.0, O[1] + math.sqrt(R * R - 205.0 * 205.0))
    C = (O[0] + 210.0, O[1] + math.sqrt(R * R - 210.0 * 210.0))
    d.add_point(A, "A"); d.add_point(B, "B"); d.add_point(C, "C")
    d.construct_segment(A, B); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_segment(B, C); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_segment(C, A); d.style(color="blue", pattern="solid", weight="thick")

    # Invoke our Circumcircle Custom Tool on A, B, C!
    d.invoke_tool("Circumcircle", A, B, C)
    c_o = g.circumcircle(A, B, C)
    O_exact, R_exact = c_o.center, c_o.radius

    # Construct tangents at A, B, C -> tangential triangle A'B'C'!
    tan_lines = []
    for V in (A, B, C):
        d.construct_segment(O_exact, V); d.style(color="sky", pattern="solid", weight="thin")
        d.construct_perp(V, g.midpoint(O_exact, V)); d.style(color="purple", pattern="solid", weight="medium")
        tan_lines.append(g.perp_line(V, g.Line(O_exact, V)))
    tA, tB, tC = tan_lines
    Ap = g.line_line_intersect(tB, tC)
    Bp = g.line_line_intersect(tC, tA)
    Cp = g.line_line_intersect(tA, tB)
    d.construct_intersection(g.lerp(B, Ap, 0.52), g.lerp(C, Ap, 0.52), "A'")
    d.construct_intersection(g.lerp(C, Bp, 0.52), g.lerp(A, Bp, 0.52), "B'")
    d.construct_intersection(g.lerp(A, Cp, 0.52), g.lerp(B, Cp, 0.52), "C'")

    # Draw full thin sky side lines so all 3 perpendicular feet D, E, F always exist!
    l_bc_full, l_ca_full, l_ab_full = g.Line(B, C), g.Line(C, A), g.Line(A, B)
    for (U, V) in [(B, C), (C, A), (A, B)]:
        d.construct_line(U, V); d.style(color="sky", pattern="solid", weight="thin")

    # Movable point P on circumcircle (open upper-right arc AC, well away from A, C, and tangents!)
    ang_p = math.radians(-22.0)
    P = (O_exact[0] + R_exact * math.cos(ang_p), O_exact[1] + R_exact * math.sin(ang_p))
    d.add_point(P, "P")

    # 3 perpendiculars from P to side lines of ABC (green)
    for (U, V, side_l, lbl) in [(B, C, l_bc_full, "D"), (C, A, l_ca_full, "E"), (A, B, l_ab_full, "F")]:
        foot = side_l.project(P)
        side_click = g.pick_safe_click_on_line(side_l, [A, B, C, O_exact, P, Ap, Bp, Cp, foot], bounds=BOUNDS)
        d.construct_perp(P, side_click); d.style(color="green", pattern="solid", weight="thin")
        d.construct_intersection(g.midpoint(P, foot), side_click, lbl)
        d.construct_segment(P, foot); d.style(color="green", pattern="solid", weight="medium")

    # 3 perpendiculars from P to sides of tangential triangle A'B'C' (red)
    for (tl, V1, V2, lbl) in [(tA, Cp, Bp, "D'"), (tB, Cp, Ap, "E'"), (tC, Ap, Bp, "F'")]:
        foot = tl.project(P)
        tl_click = g.pick_safe_click_on_line(tl, [O_exact, A, B, C, P, Ap, Bp, Cp, foot], bounds=BOUNDS)
        d.construct_perp(P, tl_click); d.style(color="red", pattern="solid", weight="thin")
        d.construct_intersection(g.midpoint(P, foot), tl_click, lbl)
        d.construct_segment(P, foot); d.style(color="red", pattern="solid", weight="medium")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s86_ex04.png")
    p_drag1 = (O_exact[0] + R_exact * math.cos(math.radians(-6.0)), O_exact[1] + R_exact * math.sin(math.radians(-6.0)))
    p_drag2 = (O_exact[0] + R_exact * math.cos(math.radians(-52.0)), O_exact[1] + R_exact * math.sin(math.radians(-52.0)))
    d.drag_vertex(P, [p_drag1, p_drag2, P], step_dur=0.6)
    d.finish_problem("sketches/ch03/s86_ex04_circumcircle_point_tangential_distances.gsp")


ALL_BUILDERS = {
    "s78_01": build_s78_01,
    "s78_02": build_s78_02,
    "s78_03": build_s78_03,
    "s78_04": build_s78_04,
    "s78_05": build_s78_05,
    "s78_06": build_s78_06,
    "s84_01": build_s84_01,
    "s84_02": build_s84_02,
    "s84_03": build_s84_03,
    "s84_04": build_s84_04,
    "s84_05": build_s84_05,
    "s84_06": build_s84_06,
    "s84_07": build_s84_07,
    "s84_08": build_s84_08,
    "s84_09": build_s84_09,
    "s84_10": build_s84_10,
    "s86_01": build_s86_01,
    "s86_02": build_s86_02,
    "s86_03": build_s86_03,
    "s86_04": build_s86_04,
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

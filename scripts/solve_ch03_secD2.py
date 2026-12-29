#!/usr/bin/env python3
"""
Chapter III — Section D Part 2: Tritangent Circles
  c. Euler Formula & Radii §155 (p. 87, Ex. 1–5)
  d. Points of Contact §174 (p. 93, Ex. 1–20)
25 dynamic Euclidean constructions completing 100% of Section D!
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
    dx1: float = 440.0, dx2: float = 140.0, dy2: float = 340.0,
) -> tuple[g.Pt, g.Pt, float]:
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
    avoid = [origin, X2, A, B, C, X]
    ray2_click = g.pick_safe_click_on_ray(origin, X2, avoid, bounds=BOUNDS)
    par_click = g.pick_safe_click_on_line(par, avoid, bounds=BOUNDS)
    d.construct_intersection(par_click, ray2_click)
    X = r.find_actual_dot(d, X, radius=30)
    lx = g.dist(origin, X)
    ray1_click = g.pick_safe_click_on_ray(origin, X1, avoid, bounds=BOUNDS)
    d.select_objects(X2, ray2_click, ray1_click, par_click, g.midpoint(A, C), A, B, C)
    d.hide_selected()
    d.construct_segment(origin, X); d.style(color="green", pattern="solid", weight="medium")
    return (origin, X, lx)


def _mean_prop(d: GSPDriver, origin: g.Pt, seg_a: g.Pt, la: float, seg_b: g.Pt, lb: float) -> tuple[g.Pt, g.Pt, float]:
    """Construct sqrt(la * lb) via semicircle on la + lb using clean single-direction rays; returns (P1, Gpt, sqrt(la*lb))."""
    Xdir = (origin[0] + la + lb + 120.0, origin[1])
    d.add_point(origin); d.add_point(Xdir)
    P1 = r.lay_off_on_ray(d, origin, Xdir, seg_a, la, hide_ray=True, hide_dir_pt=False, ray_already_exists=False)
    P1 = r.find_actual_dot(d, P1, radius=24)
    P2 = r.lay_off_on_ray(d, P1, Xdir, seg_b, lb, hide_ray=True, hide_dir_pt=True, ray_already_exists=False)
    P2 = r.find_actual_dot(d, P2, radius=24)
    d.construct_segment(origin, P2); d.style(color="sky", pattern="solid", weight="thin")
    M = g.midpoint(origin, P2)
    d.construct("midpoint")  # segment(origin, P2) is ALREADY selected!
    f_b_m = d.vnc.get_frame() if hasattr(d.vnc, "get_frame") else None
    d.construct_circle(M, origin); d.style(color="sky", pattern="solid", weight="thin")
    c_m = g.Circle(M, (la + lb) / 2.0)
    cm_click = r.pick_clean_click_on_circle(d, c_m, [origin, P1, P2, M], f_before=f_b_m)
    d.construct_perp(P1, g.lerp(origin, P1, 0.5)); d.style(color="sky", pattern="solid", weight="thin")
    p_1 = g.perp_line(P1, g.Line(origin, P2))
    g_pts = g.line_circle_intersect(p_1, c_m)
    Gpt = g_pts[0] if g_pts[0][1] < g_pts[1][1] else g_pts[1]
    d.construct_intersection(g.pick_safe_click_on_line(p_1, [origin, P1, P2, M, g_pts[0], g_pts[1]], bounds=BOUNDS), cm_click)
    Gpt = r.find_actual_dot(d, Gpt, radius=30)
    d.select_objects(cm_click); d.hide_selected()
    d.construct_segment(P1, Gpt); d.style(color="green", pattern="solid", weight="medium")
    return P1, Gpt, math.sqrt(la * lb)


def _triangle_from_two_circles_external_tangents(
    d: GSPDriver,
    X: g.Pt, Xa: g.Pt,
    I: g.Pt, lr: float,
    Ia: g.Pt, lra: float,
    l_bc: g.Line,
) -> None:
    """
    Given incircle (I, X) above l_bc and excircle (Ia, Xa) below l_bc (radius r_a > r),
    construct their two common external tangents (lines AB and AC) -> intersection A and vertices B, C on l_bc!
    Wait: external homothetic center S_ext = line(I, Ia) n l_bc? NO, line(I, Ia) meets l_bc at U (internal bisector foot),
    while external homothetic center A lies on ray Ia -> I BEYOND I with AI / AIa = r / r_a!
    Construct A cleanly: radius I->Pr parallel to Ia->Xa (vertical up, already X' = reflect(X, I)!) -> wait:
    X' = (I_x, I_y - r) is parallel to Xa = (Ia_x, Ia_y + r_a)? NO: Ia->Xa goes UP (0, -1), I->X goes DOWN (0, +1)!
    So reflect X across I -> Xtop (goes UP from I, same direction as Ia->Xa)!
    Then line(Xa, Xtop) intersects line(Ia, I) AT VERTEX A DIRECTLY!!
    WAIT A SECOND!! STOP AND CHECK THAT!!
    In circle (I, r), X is at bottom (I_x, I_y + r), so X_top = (I_x, I_y - r) has vector (I -> X_top) = (0, -r) UP!
    In circle (Ia, r_a), Xa is at top (Ia_x, Ia_y - r_a), so vector (Ia -> Xa) = (0, -r_a) UP!
    They are PARALLEL AND SAME DIRECTION -> line(Xa, X_top) meets line(Ia, I) AT THE EXACT EXTERNAL HOMOTHETIC CENTER = VERTEX A!!
    Then `Tangents (Pt to Circle)` from A to (I, X) gives BOTH sides AB and AC in ONE SINGLE CUSTOM TOOL CALL!!
    """
    d.construct_circle(I, X); d.style(color="green", pattern="solid", weight="medium")
    d.construct_circle(Ia, Xa); d.style(color="purple", pattern="solid", weight="medium")
    d.construct_line(I, Ia); d.style(color="sky", pattern="solid", weight="thin")
    l_ia = g.Line(I, Ia)

    Xtop = r.reflect_point_across_point(d, X, I)
    d.construct_line(Xa, Xtop); d.style(color="sky", pattern="solid", weight="thin")
    l_hom = g.Line(Xa, Xtop)
    A = g.line_line_intersect(l_ia, l_hom)
    d.construct_intersection(
        g.pick_safe_click_on_line(l_ia, [I, Ia, A], bounds=BOUNDS),
        g.pick_safe_click_on_line(l_hom, [Xa, Xtop, A], bounds=BOUNDS),
        "A",
    )
    A = r.find_actual_dot(d, A, radius=40)

    # Invoke Tangents (Pt to Circle) from A to incircle (I, X) -> gives BOTH tangent lines AB and AC!
    d.invoke_tool("Tangents (Pt to Circle)", I, X, A)
    c_i = g.Circle(I, lr)
    t1, t2 = g.tangent_points_from_point(A, c_i)
    l1, l2 = g.Line(A, t1), g.Line(A, t2)
    p1 = g.line_line_intersect(l1, l_bc)
    p2 = g.line_line_intersect(l2, l_bc)
    if p1[0] > p2[0]:
        t1, t2, l1, l2, p1, p2 = t2, t1, l2, l1, p2, p1
    B, C = p1, p2
    avoid = [A, I, Ia, X, Xa, Xtop, t1, t2, B, C]
    d.construct_intersection(g.pick_safe_click_on_line(l1, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_line(l_bc, avoid, bounds=BOUNDS), "B")
    d.construct_intersection(g.pick_safe_click_on_line(l2, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_line(l_bc, avoid, bounds=BOUNDS), "C")
    B = r.find_actual_dot(d, B, radius=40)
    C = r.find_actual_dot(d, C, radius=40)
    for U, V in [(A, B), (B, C), (C, A)]:
        d.construct_segment(U, V); d.style(color="blue", pattern="solid", weight="thick")


def _triangle_from_two_excircles_internal_tangents(
    d: GSPDriver,
    Xb: g.Pt, Xc: g.Pt,
    Ib: g.Pt, lrb: float,
    Ic: g.Pt, lrc: float,
    l_bc: g.Line,
) -> None:
    """
    Given excircles (Ib, Xb) and (Ic, Xc) BOTH above horizontal line l_bc,
    their INTERNAL homothetic center A lies on segment Ib-Ic!
    Vector (Ib -> Xb) = (0, +r_b) DOWN; reflect Xc across Ic -> Xctop so (Ic -> Xctop) = (0, -r_c) UP (anti-parallel!).
    Line (Xb, Xctop) meets segment Ib-Ic AT VERTEX A!!
    Then `Tangents (Pt to Circle)` from A to (Ib, Xb) gives BOTH sides AB and AC -> intersect l_bc at B, C!!
    """
    d.construct_circle(Ib, Xb); d.style(color="purple", pattern="solid", weight="medium")
    d.construct_circle(Ic, Xc); d.style(color="green", pattern="solid", weight="medium")
    d.construct_segment(Ib, Ic); d.style(color="sky", pattern="solid", weight="thin")
    l_ibc = g.Line(Ib, Ic)

    Xctop = r.reflect_point_across_point(d, Xc, Ic)
    d.construct_segment(Xb, Xctop); d.style(color="sky", pattern="solid", weight="thin")
    A = g.line_line_intersect(l_ibc, g.Line(Xb, Xctop))
    d.construct_intersection(g.lerp(Ib, A, 0.5), g.lerp(Xb, A, 0.5), "A")
    A = r.find_actual_dot(d, A, radius=40)

    d.invoke_tool("Tangents (Pt to Circle)", Ib, Xb, A)
    c_ib = g.Circle(Ib, lrb)
    t1, t2 = g.tangent_points_from_point(A, c_ib)
    l1, l2 = g.Line(A, t1), g.Line(A, t2)
    p1 = g.line_line_intersect(l1, l_bc)
    p2 = g.line_line_intersect(l2, l_bc)
    if p1[0] > p2[0]:
        t1, t2, l1, l2, p1, p2 = t2, t1, l2, l1, p2, p1
    B, C = p1, p2
    avoid = [A, Ib, Ic, Xb, Xc, Xctop, t1, t2, B, C]
    d.construct_intersection(g.pick_safe_click_on_line(l1, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_line(l_bc, avoid, bounds=BOUNDS), "B")
    d.construct_intersection(g.pick_safe_click_on_line(l2, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_line(l_bc, avoid, bounds=BOUNDS), "C")
    B = r.find_actual_dot(d, B, radius=40)
    C = r.find_actual_dot(d, C, radius=40)
    for U, V in [(A, B), (B, C), (C, A)]:
        d.construct_segment(U, V); d.style(color="blue", pattern="solid", weight="thick")


# ============================================================================
# §155 (p. 87, Exercises 1–5 — Euler's Formula OI^2 = R^2 - 2Rr)
# ============================================================================

def build_s155_01(d: GSPDriver) -> None:
    """§155 Ex. 1: If r = R/2, Euler's formula OI^2 = R(R-2r) = 0 forces O = I, so triangle ABC is equilateral."""
    d.begin_problem("videos/ch03_s155_ex01_r_half_R_equilateral.mp4")
    O = (1020, 760)
    R = 320.0
    A = (O[0], O[1] - R)
    d.add_point(O, "O"); d.add_point(A, "A")
    d.construct_circle(O, A); d.style(color="purple", pattern="solid", weight="thick")
    c_o = g.Circle(O, R)

    # Construct exact equilateral triangle ABC in (O, R) via circle(K, O) where K = reflect(A, O)!
    K = r.reflect_point_across_point(d, A, O)
    d.construct_circle(K, O); d.style(color="sky", pattern="solid", weight="thin")
    c_k = g.Circle(K, R)
    bc = g.circle_circle_intersect(c_o, c_k)
    B = bc[0] if bc[0][0] < bc[1][0] else bc[1]
    C = bc[1] if B == bc[0] else bc[0]
    d.construct_intersection(g.pick_safe_click_on_circle(c_o, [O, A, K, B, C], bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_k, [O, A, K, B, C], bounds=BOUNDS))
    d.label_point(B, "B"); d.label_point(C, "C")
    d.select_objects(K, g.pick_safe_click_on_circle(c_k, [O, A, K, B, C], bounds=BOUNDS)); d.hide_selected()

    for U, V in [(A, B), (B, C), (C, A)]:
        d.construct_segment(U, V); d.style(color="blue", pattern="solid", weight="thick")
    d.invoke_tool("Incircle", A, B, C)

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s155_ex01.png")
    d.drag_vertex(A, [(1120, 460), (920, 460), A], step_dur=0.6)
    d.finish_problem("sketches/ch03/s155_ex01_r_half_R_equilateral.gsp")


def build_s155_02(d: GSPDriver) -> None:
    """§155 Ex. 2: Construct triangle ABC given r, R, B - C (via triangle AIO with OI = sqrt(R(R-2r)) and angle OAI = (B-C)/2!)."""
    d.begin_problem("videos/ch03_s155_ex02_r_R_B_minus_C.mp4")
    # R = 280, r = 100 -> R - 2r = 80 -> OI = sqrt(280*80) = 149.7; B-C = 32 deg -> half = 16 deg!
    R1, R2, R_mid, R = r.add_given_segment(d, (210, 210), (490, 210), labels=("R1", "R2"))
    r1, r2, r_mid, lr = r.add_given_segment(d, (210, 275), (310, 275), labels=("r1", "r2"))
    vD, ag1, ag2 = r.add_given_angle(d, (230, 490), len_ray=140.0, deg1=0.0, deg2=-32.0, label="d0")

    # Bisect B-C -> (B-C)/2
    d.construct_angle_bisector(ag1, vD, ag2); d.style(color="sky", pattern="solid", weight="thin")
    bx, by = g.Line(vD, g.midpoint(ag1, ag2)).direction()
    Ub = (vD[0] + bx * 140.0, vD[1] + by * 140.0)
    d.add_point(Ub)

    # Construct R - 2r and mean proportional OI = sqrt(R * (R - 2r))!
    S0 = (210, 620)
    Sdir = (640, 620)
    d.add_point(S0); d.add_point(Sdir)
    d.construct_ray(S0, Sdir); d.style(color="sky", pattern="solid", weight="thin")
    P1 = r.lay_off_on_ray(d, S0, Sdir, r_mid, lr, hide_ray=False, hide_dir_pt=False, ray_already_exists=True)
    P2 = r.lay_off_on_ray(d, P1, Sdir, r_mid, lr, hide_ray=False, hide_dir_pt=False, ray_already_exists=True)
    PR = r.lay_off_on_ray(d, S0, Sdir, R_mid, R, hide_ray=True, hide_dir_pt=True, ray_already_exists=True)
    d.construct_segment(P2, PR); d.style(color="sky", pattern="solid", weight="thin")
    p_mp, G_oi, l_oi = _mean_prop(d, (210, 860), R_mid, R, g.midpoint(P2, PR), R - 2 * lr)
    oi_mid = g.midpoint(p_mp, G_oi)

    # Circumcircle (O, R), vertex A on top, ray AI at angle (B-C)/2 from AO meets circle(O, OI) at I!
    O = (1220, 760)
    d.add_point(O, "O")
    d.construct_circle_by_radius(O, R_mid); d.style(color="purple", pattern="solid", weight="medium")
    c_o = g.Circle(O, R)
    A = (O[0], O[1] - R)
    d.add_point(A, "A")
    d.construct_segment(A, O); d.style(color="sky", pattern="solid", weight="thin")

    l_ai = r.copy_angle_to_ray(d, vD, ag1, Ub, A, O, same_orientation=True, ray_dst_exists=False)
    d.style(color="sky", pattern="solid", weight="thin")
    d.construct_circle_by_radius(O, oi_mid); d.style(color="sky", pattern="solid", weight="thin")
    c_oi = g.Circle(O, l_oi)
    i_pts = g.line_circle_intersect(l_ai, c_oi)
    I = i_pts[0] if i_pts[0][1] > i_pts[1][1] else i_pts[1]
    d.construct_intersection(g.pick_safe_click_on_line(l_ai, [A, O, i_pts[0], i_pts[1]], bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_oi, [O, i_pts[0], i_pts[1]], bounds=BOUNDS))
    I = r.find_actual_dot(d, I, radius=40)
    d.label_point(I, "I")
    d.select_objects(g.pick_safe_click_on_circle(c_oi, [O, i_pts[0], i_pts[1]], bounds=BOUNDS)); d.hide_selected()

    # Incircle (I, r) + Tangents from A to (I, r) meet (O, R) at B and C!
    d.construct_circle_by_radius(I, r_mid); d.style(color="green", pattern="solid", weight="medium")
    c_i = g.Circle(I, lr)
    Irpt = c_i.point_at_angle(0.0)
    d.add_point(Irpt)
    d.invoke_tool("Tangents (Pt to Circle)", I, Irpt, A)
    t1, t2 = g.tangent_points_from_point(A, c_i)
    l1, l2 = g.Line(A, t1), g.Line(A, t2)
    b_pts = g.line_circle_intersect(l1, c_o)
    B = b_pts[0] if g.dist(b_pts[0], A) > g.dist(b_pts[1], A) else b_pts[1]
    c_pts = g.line_circle_intersect(l2, c_o)
    C = c_pts[0] if g.dist(c_pts[0], A) > g.dist(c_pts[1], A) else c_pts[1]
    avoid = [O, A, I, Irpt, t1, t2, B, C]
    d.construct_intersection(g.pick_safe_click_on_line(l1, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_o, avoid, bounds=BOUNDS))
    B = r.find_actual_dot(d, B, radius=40); d.label_point(B, "B")
    d.construct_intersection(g.pick_safe_click_on_line(l2, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_o, avoid, bounds=BOUNDS))
    C = r.find_actual_dot(d, C, radius=40); d.label_point(C, "C")
    for U, V in [(A, B), (B, C), (C, A)]:
        d.construct_segment(U, V); d.style(color="blue", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s155_ex02.png")
    d.drag_vertex(r2, [(325, 275), (295, 275), (310, 275)], step_dur=0.55)
    d.finish_problem("sketches/ch03/s155_ex02_r_R_B_minus_C.gsp")


def build_s155_03(d: GSPDriver) -> None:
    """§155 Ex. 3: Poncelet porism — variable triangle with fixed circumcircle (O, R) and fixed incircle (I, r)."""
    d.begin_problem("videos/ch03_s155_ex03_poncelet_fixed_circum_incircle.mp4")
    # Build exact Euler pair: O=(1020, 760), R=320, r=120 -> OI = sqrt(320*(320-240)) = sqrt(25600) = 160 EXACT!!
    # Construct OI = 160 = R/2 cleanly via midpoint M of O-Rpt!
    O = (1020, 760)
    R = 320.0
    Rpt = (O[0] + R, O[1])
    d.add_point(O, "O"); d.add_point(Rpt)
    d.construct_circle(O, Rpt); d.style(color="purple", pattern="solid", weight="thick")
    c_o = g.Circle(O, R)

    # Exact Euler center I at midpoint of O-Rpt (OI = R/2 = 160 => r = (R^2 - OI^2)/(2R) = 3R/8 = 120!)
    # Construct r = 3R/8 via midpoints: mid(O, Rpt)=I (160), mid(O, I)=M1 (80), mid(O, M1)=M2 (40), M3 = mid(M1, I) (120)!
    d.construct_segment(O, Rpt); d.style(color="sky", pattern="solid", weight="thin")
    I = g.midpoint(O, Rpt); d.construct_midpoint(I, "I")
    M1 = g.midpoint(O, I); d.construct_midpoint(M1)
    d.construct_segment(O, I); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_segment(M1, I); d.style(color="sky", pattern="solid", weight="thin")
    M3 = g.midpoint(M1, I); d.construct_midpoint(M3)  # I - M3 = 40, wait: O - M3 = 120 -> circle(I, radius O-M3) has r=120!
    d.construct_segment(O, M3); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_circle_by_radius(I, g.lerp(O, M3, 0.3)); d.style(color="green", pattern="solid", weight="thick")
    c_i = g.Circle(I, 120.0)
    Irpt = c_i.point_at_angle(90.0)
    d.add_point(Irpt)

    # Movable A on (O, R) -> Tangents from A to (I, r) meet (O, R) at B, C -> BC stays TANGENT to (I, r) automatically!
    A = c_o.point_at_angle(-125.0)
    d.add_point(A, "A")
    d.invoke_tool("Tangents (Pt to Circle)", I, Irpt, A)
    t1, t2 = g.tangent_points_from_point(A, c_i)
    l1, l2 = g.Line(A, t1), g.Line(A, t2)
    b_pts = g.line_circle_intersect(l1, c_o)
    B = b_pts[0] if g.dist(b_pts[0], A) > g.dist(b_pts[1], A) else b_pts[1]
    c_pts = g.line_circle_intersect(l2, c_o)
    C = c_pts[0] if g.dist(c_pts[0], A) > g.dist(c_pts[1], A) else c_pts[1]
    avoid = [O, Rpt, I, M1, M3, Irpt, A, t1, t2, B, C]
    d.construct_intersection(g.pick_safe_click_on_line(l1, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_o, avoid, bounds=BOUNDS))
    B = r.find_actual_dot(d, B, radius=40); d.label_point(B, "B")
    d.construct_intersection(g.pick_safe_click_on_line(l2, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_o, avoid, bounds=BOUNDS))
    C = r.find_actual_dot(d, C, radius=40); d.label_point(C, "C")
    for U, V in [(A, B), (B, C), (C, A)]:
        d.construct_segment(U, V); d.style(color="blue", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s155_ex03.png")
    d.drag_vertex(A, [c_o.point_at_angle(-65.0), c_o.point_at_angle(165.0), A], step_dur=0.65)
    d.finish_problem("sketches/ch03/s155_ex03_poncelet_fixed_circum_incircle.gsp")


def build_s155_04(d: GSPDriver) -> None:
    """§155 Ex. 4: Sums of squares OI^2+OIa^2+OIb^2+OIc^2 = 12R^2, IIa^2+IIb^2+IIc^2 = 8R(2R-r), etc."""
    d.begin_problem("videos/ch03_s155_ex04_tritangent_center_distance_squares.mp4")
    A, B, C = (1000, 560), (830, 880), (1240, 850)
    d.add_point(A, "A"); d.add_point(B, "B"); d.add_point(C, "C")
    for U, V in [(A, B), (B, C), (C, A)]:
        d.construct_segment(U, V); d.style(color="blue", pattern="solid", weight="thick")
    d.invoke_tool("Circumcircle", A, B, C)
    d.invoke_tool("Incircle", A, B, C)
    O = g.circumcircle(A, B, C).center
    I = g.incircle(A, B, C).center
    d.label_point(O, "O"); d.label_point(I, "I")

    # External bisectors (perps to IA, IB, IC at A, B, C) -> excenters Ia, Ib, Ic!
    ext = []
    for V in (A, B, C):
        d.construct_line(I, V); d.style(color="sky", pattern="solid", weight="thin")
        d.construct_perp(V, g.midpoint(I, V)); d.style(color="green", pattern="solid", weight="thin")
        ext.append(g.perp_line(V, g.Line(I, V)))
    eA, eB, eC = ext
    Ia = g.line_line_intersect(eB, eC)
    Ib = g.line_line_intersect(eC, eA)
    Ic = g.line_line_intersect(eA, eB)
    avoid = [A, B, C, O, I, Ia, Ib, Ic]
    d.construct_intersection(g.pick_safe_click_on_line(eB, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_line(eC, avoid, bounds=BOUNDS), "Ia")
    d.construct_intersection(g.pick_safe_click_on_line(eC, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_line(eA, avoid, bounds=BOUNDS), "Ib")
    d.construct_intersection(g.pick_safe_click_on_line(eA, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_line(eB, avoid, bounds=BOUNDS), "Ic")
    for X, Y in [(Ia, Ib), (Ib, Ic), (Ic, Ia)]:
        d.construct_segment(X, Y); d.style(color="purple", pattern="solid", weight="medium")
    for X in (I, Ia, Ib, Ic):
        d.construct_segment(O, X); d.style(color="red", pattern="solid", weight="medium")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s155_ex04.png")
    d.drag_vertex(A, [(1060, 540), (930, 590), (1000, 560)], step_dur=0.55)
    d.finish_problem("sketches/ch03/s155_ex04_tritangent_center_distance_squares.gsp")


def build_s155_05(d: GSPDriver) -> None:
    """§155 Ex. 5: Diameter JJ' of incircle perpendicular to OI gives perimeter(OJJ') = 2R."""
    d.begin_problem("videos/ch03_s155_ex05_incircle_diameter_perimeter_2R.mp4")
    A, B, C = (880, 320), (620, 1040), (1480, 960)
    d.add_point(A, "A"); d.add_point(B, "B"); d.add_point(C, "C")
    for U, V in [(A, B), (B, C), (C, A)]:
        d.construct_segment(U, V); d.style(color="blue", pattern="solid", weight="thick")
    d.invoke_tool("Circumcircle", A, B, C)
    d.invoke_tool("Incircle", A, B, C)
    c_o = g.circumcircle(A, B, C)
    c_i = g.incircle(A, B, C)
    O, I = c_o.center, c_i.center
    d.label_point(O, "O"); d.label_point(I, "I")

    # Line OI + perpendicular through I meeting incircle at J, J' -> red triangle OJJ' has perimeter = 2R!
    d.construct_segment(O, I); d.style(color="green", pattern="solid", weight="medium")
    d.construct_perp(I, g.midpoint(O, I)); d.style(color="sky", pattern="solid", weight="thin")
    l_jj = g.perp_line(I, g.Line(O, I))
    J, Jp = g.line_circle_intersect(l_jj, c_i)
    d.construct_intersection(g.pick_safe_click_on_line(l_jj, [O, I, J, Jp], bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_i, [O, I, J, Jp], bounds=BOUNDS))
    d.label_point(J, "J"); d.label_point(Jp, "J'")
    for U, V in [(O, J), (J, Jp), (Jp, O)]:
        d.construct_segment(U, V); d.style(color="red", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s155_ex05.png")
    d.drag_vertex(A, [(1060, 300), (760, 380), (880, 320)], step_dur=0.55)
    d.finish_problem("sketches/ch03/s155_ex05_incircle_diameter_perimeter_2R.gsp")


# ============================================================================
# §174 (p. 93, Exercises 1–20 — Points of Contact)
# ============================================================================

def _common_internal_tangent_I_Ia_inside_angle(
    d: GSPDriver, A: g.Pt, l_ab: g.Line, l_ac: g.Line, I: g.Pt, Z: g.Pt, Ia: g.Pt, Za: g.Pt,
) -> None:
    """Given incircle (I, Z) and excircle (Ia, Za) inside angle A, construct their common internal tangent BC!"""
    # Internal homothetic center U = mid? No, U lies on segment I-Ia! Vector I->Z and Ia->Za are SAME direction (perp to AB);
    # reflect Z across I -> Zopp (opposite direction to Ia->Za!), line(Za, Zopp) meets I-Ia at U -> Tangents from U to (I, Z) gives BC!
    d.construct_circle(I, Z); d.style(color="green", pattern="solid", weight="medium")
    d.construct_circle(Ia, Za); d.style(color="purple", pattern="solid", weight="medium")
    d.construct_segment(I, Ia); d.style(color="sky", pattern="solid", weight="thin")
    Zopp = r.reflect_point_across_point(d, Z, I)
    d.construct_segment(Za, Zopp); d.style(color="sky", pattern="solid", weight="thin")
    U = g.line_line_intersect(g.Line(I, Ia), g.Line(Za, Zopp))
    d.construct_intersection(g.lerp(I, U, 0.5), g.lerp(Zopp, U, 0.5), "U")
    U = r.find_actual_dot(d, U, radius=35)

    d.invoke_tool("Tangents (Pt to Circle)", I, Z, U)
    c_i = g.Circle(I, g.dist(I, Z))
    t1, t2 = g.tangent_points_from_point(U, c_i)
    # Pick the tangent line that cuts BOTH sides AB, AC between A and Za (i.e. NOT parallel to AB/AC)!
    # Both tangents from U pass through U — one is BC and the other is symmetric across AI! Wait: U is on AI so the two tangents from U are symmetric across AI; BOTH give congruent mirror-image triangles ABC!
    l_bc = g.Line(U, t1)
    B = g.line_line_intersect(l_bc, l_ab)
    C = g.line_line_intersect(l_bc, l_ac)
    avoid = [A, I, Ia, Z, Za, Zopp, U, t1, t2, B, C]
    d.construct_intersection(g.pick_safe_click_on_line(l_bc, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_line(l_ab, avoid, bounds=BOUNDS), "B")
    d.construct_intersection(g.pick_safe_click_on_line(l_bc, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_line(l_ac, avoid, bounds=BOUNDS), "C")
    B = r.find_actual_dot(d, B, radius=40)
    C = r.find_actual_dot(d, C, radius=40)
    for Xv, Yv in [(A, B), (B, C), (C, A)]:
        d.construct_segment(Xv, Yv); d.style(color="blue", pattern="solid", weight="thick")


def build_s174_01(d: GSPDriver) -> None:
    """§174 Ex. 1: Construct triangle ABC given 2p, A, r."""
    d.begin_problem("videos/ch03_s174_ex01_2p_A_r.mp4")
    # 2p = 1040 (p = 520), r = 75, A = 54 deg -> r_a = p*tan(27) = 265; r_a/r = 3.53 >> (1+sin27)/(1-sin27) = 2.66!
    p1, p2, p_mid, l2p = r.add_given_segment(d, (210, 210), (1250, 210), labels=("2p1", "2p2"))
    r1, r2, r_mid, lr = r.add_given_segment(d, (210, 275), (285, 275), labels=("r1", "r2"))
    vA, ag1, ag2 = r.add_given_angle(d, (230, 480), len_ray=140.0, deg1=0.0, deg2=-54.0, label="A0")

    d.construct_midpoint(p_mid)
    d.construct_segment(p1, p_mid); d.style(color="green", pattern="solid", weight="medium")
    hp_mid = g.midpoint(p1, p_mid)
    lp = l2p / 2.0

    # Place angle A at A = (620, 960): horizontal ray AB going right, ray AC going up-right at -54 deg!
    A = (620, 960)
    Adir = (1580, 960)
    d.add_point(A, "A"); d.add_point(Adir)
    d.construct_ray(A, Adir); d.style(color="sky", pattern="solid", weight="thin")
    l_ab = g.Line(A, Adir)
    l_ac = r.copy_angle_to_ray(d, vA, ag1, ag2, A, Adir, same_orientation=True, ray_dst_exists=True)
    d.style(color="sky", pattern="solid", weight="thin")
    cx, cy = l_ac.direction()
    if cy > 0:
        cx, cy = -cx, -cy
    Cdir = (A[0] + cx * 240.0, A[1] + cy * 240.0)
    d.add_point(Cdir)

    d.construct_angle_bisector(Adir, A, Cdir); d.style(color="sky", pattern="solid", weight="thin")
    l_bis = g.angle_bisector(Adir, A, Cdir)

    # Za on ray AB at distance p -> perp meets bisector at Ia!
    Za = r.lay_off_on_ray(d, A, Adir, hp_mid, lp, label="Za", hide_ray=False, hide_dir_pt=False, ray_already_exists=True)
    d.construct_perp(Za, g.lerp(A, Za, 0.3)); d.style(color="sky", pattern="solid", weight="thin")
    p_za = g.perp_line(Za, l_ab)
    Ia = g.line_line_intersect(p_za, l_bis)
    d.construct_intersection(g.midpoint(Za, Ia), g.pick_safe_click_on_line(l_bis, [A, Ia], bounds=BOUNDS), "Ia")
    Ia = r.find_actual_dot(d, Ia, radius=35)

    # Parallel to AB at height r above AB meets bisector at I; foot Z of I on AB!
    d.construct_perp(A, g.lerp(A, Za, 0.3)); d.style(color="sky", pattern="solid", weight="thin")
    p_a = g.perp_line(A, l_ab)
    Pr = (A[0], A[1] - lr)
    d.construct_circle_by_radius(A, r_mid); d.style(color="sky", pattern="solid", weight="thin")
    c_r = g.Circle(A, lr)
    d.construct_intersection(g.pick_safe_click_on_line(p_a, [A, Pr], bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_r, [A, Pr], bounds=BOUNDS))
    d.select_objects(g.pick_safe_click_on_circle(c_r, [A, Pr], bounds=BOUNDS)); d.hide_selected()
    d.construct_parallel(Pr, g.lerp(A, Za, 0.3)); d.style(color="sky", pattern="solid", weight="thin")
    par_r = g.parallel_line(Pr, l_ab)
    I = g.line_line_intersect(par_r, l_bis)
    d.construct_intersection(g.midpoint(Pr, I), g.midpoint(A, I), "I")
    I = r.find_actual_dot(d, I, radius=35)
    Z = l_ab.project(I)
    d.construct_perp(I, g.lerp(A, Za, 0.3)); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_intersection(g.midpoint(I, Z), g.lerp(Z, Za, 0.5), "Z")

    _common_internal_tangent_I_Ia_inside_angle(d, A, l_ab, l_ac, I, Z, Ia, Za)

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s174_ex01.png")
    d.drag_vertex(r2, [(298, 275), (272, 275), (285, 275)], step_dur=0.55)
    d.finish_problem("sketches/ch03/s174_ex01_2p_A_r.gsp")


def build_s174_02(d: GSPDriver) -> None:
    """§174 Ex. 2: Construct triangle ABC given 2p, R, r_a (right triangle AZaIa gives A/2 -> A -> §72 Ex. 7!)."""
    d.begin_problem("videos/ch03_s174_ex02_2p_R_ra.mp4")
    # 2p = 1040 (p = 520), R = 250, r_a = 285 -> tan(A/2) = 285/520 -> A/2 = 28.7 deg -> A = 57.5 deg!
    # Check a = 2*250*sin(57.5) = 421.4 -> b+c = 1040 - 421.4 = 618.6; max b+c = 4*250*cos(28.7) = 877 >> 618.6!
    p1, p2, p_mid, l2p = r.add_given_segment(d, (210, 200), (1250, 200), labels=("2p1", "2p2"))
    R1, R2, R_mid, R = r.add_given_segment(d, (210, 265), (460, 265), labels=("R1", "R2"))
    ra1, ra2, ra_mid, lra = r.add_given_segment(d, (210, 330), (495, 330), labels=("ra1", "ra2"))

    d.construct_midpoint(p_mid)
    d.construct_segment(p1, p_mid); d.style(color="green", pattern="solid", weight="medium")
    hp_mid = g.midpoint(p1, p_mid)
    lp = l2p / 2.0

    # Right triangle A0-Z0-Ia0 with legs p and r_a -> angle Ia0-A0-Z0 = A/2; reflect Z0 across A0-Ia0 -> angle Z0-A0-Y0 = A!
    A0 = (210, 680)
    Z0 = (A0[0] + lp, A0[1])
    d.add_point(A0, "A0"); d.add_point((800, 680))
    d.construct_ray(A0, (800, 680)); d.style(color="sky", pattern="solid", weight="thin")
    Z0 = r.lay_off_on_ray(d, A0, (800, 680), hp_mid, lp, label="Z0", hide_ray=True, hide_dir_pt=True, ray_already_exists=True)
    d.construct_segment(A0, Z0); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_perp(Z0, g.midpoint(A0, Z0)); d.style(color="sky", pattern="solid", weight="thin")
    p_z = g.perp_line(Z0, g.Line(A0, Z0))
    Ia0 = (Z0[0], Z0[1] - lra)
    d.construct_circle_by_radius(Z0, ra_mid); d.style(color="sky", pattern="solid", weight="thin")
    c_ra = g.Circle(Z0, lra)
    d.construct_intersection(g.pick_safe_click_on_line(p_z, [A0, Z0, Ia0], bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_ra, [A0, Z0, Ia0], bounds=BOUNDS))
    d.label_point(Ia0, "Ia0")
    d.select_objects(g.pick_safe_click_on_circle(c_ra, [A0, Z0, Ia0], bounds=BOUNDS)); d.hide_selected()

    # Exact 150px points on A0->Z0 and A0->Y0 for crisp, compact copy_angle_to_ray!
    # Hide full A0-Z0 (len 520) BEFORE drawing A0-Z0_s (len 150) so copy_angle_to_ray uses radius 150, NOT 520!
    d.construct_segment(A0, Ia0); d.style(color="green", pattern="solid", weight="medium")
    Z0_s = (A0[0] + 150.0, A0[1])
    d.add_point(Z0_s)
    d.select_objects(g.lerp(Z0_s, Z0, 0.5)); d.hide_selected()
    d.construct_segment(A0, Z0_s); d.style(color="green", pattern="solid", weight="medium")
    d.select_objects(g.midpoint(A0, Ia0)); d.transform("mark_mirror")
    d.select_objects(Z0_s); d.transform("reflect")
    # Hide A0-Ia0 BEFORE copy_angle_to_ray so it does NOT cross chord Z0_s-Y0_s at midpoint(Z0_s, Y0_s)!
    d.select_objects(g.lerp(A0, Ia0, 0.72)); d.hide_selected()
    proj_zs = g.Line(A0, Ia0).project(Z0_s)
    Y0_s = (2.0 * proj_zs[0] - Z0_s[0], 2.0 * proj_zs[1] - Z0_s[1])
    d.construct_segment(A0, Y0_s); d.style(color="green", pattern="solid", weight="medium")
    # Now angle (Z0_s - A0 - Y0_s) IS exact angle A with radius 150px!

    O = (1320, 810)
    d.add_point(O, "O")
    d.construct_circle_by_radius(O, R_mid); d.style(color="purple", pattern="solid", weight="medium")
    c_o = g.Circle(O, R)
    B = c_o.point_at_angle(146.0)
    d.add_point(B, "B")
    # Chord BC subtending angle A
    d.construct_line(O, B); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_perp(B, g.midpoint(O, B)); d.style(color="sky", pattern="solid", weight="thin")
    t_line = g.perp_line(B, g.Line(O, B))
    tx, ty = t_line.direction()
    if tx < 0:
        tx, ty = -tx, -ty
    T_dir = (B[0] + tx * 160.0, B[1] + ty * 160.0)
    d.add_point(T_dir)
    # Hide full tangent line t_line (click 280px away from B so it's 125px clear of c_o!) before copy_angle_to_ray!
    d.select_objects((B[0] - tx * 280.0, B[1] - ty * 280.0)); d.hide_selected()
    l_bc = r.copy_angle_to_ray(d, A0, Z0_s, Y0_s, B, T_dir, same_orientation=True, ray_dst_exists=False)
    d.style(color="sky", pattern="solid", weight="thin")
    c_pts = g.line_circle_intersect(l_bc, c_o)
    C = c_pts[0] if g.dist(c_pts[0], B) > g.dist(c_pts[1], B) else c_pts[1]
    d.construct_intersection(g.pick_safe_click_on_ray(B, C, [O, B, T_dir, C], bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_o, [O, B, T_dir, C], bounds=BOUNDS))
    C = r.find_actual_dot(d, C, radius=45)
    d.label_point(C, "C")
    d.construct_segment(B, C); d.style(color="blue", pattern="solid", weight="thick")
    la = g.dist(B, C)

    # b + c = 2p - a (subtract BC from p1-p2 -> Q-p2)!
    d.construct_circle_by_radius(p1, g.midpoint(B, C)); d.style(color="sky", pattern="solid", weight="thin")
    c_sub = g.Circle(p1, la)
    Q = (p1[0] + la, p1[1])
    d.construct_intersection(g.pick_safe_click_on_circle(c_sub, [p1, p2, p_mid, Q], bounds=BOUNDS), g.lerp(Q, p2, 0.72), "Q")
    d.select_objects(g.pick_safe_click_on_circle(c_sub, [p1, p2, p_mid, Q], bounds=BOUNDS)); d.hide_selected()
    d.construct_segment(Q, p2); d.style(color="green", pattern="solid", weight="medium")
    ls = g.dist(Q, p2)

    # Major arc midpoint E_hi -> circle(E_hi, B) n circle(B, b+c) -> D -> line BD n (O, R) -> A!
    M = g.midpoint(B, C); d.construct_midpoint(M)
    d.construct_perp(M, g.lerp(B, C, 0.25)); d.style(color="sky", pattern="solid", weight="thin")
    pb = g.perp_line(M, g.Line(B, C))
    e_pts = g.line_circle_intersect(pb, c_o)
    E_hi = e_pts[0] if e_pts[0][1] < e_pts[1][1] else e_pts[1]
    d.construct_intersection(g.pick_safe_click_on_line(pb, [O, B, C, M, e_pts[0], e_pts[1]], bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_o, [O, B, C, M, e_pts[0], e_pts[1]], bounds=BOUNDS))
    E_hi = r.find_actual_dot(d, E_hi, radius=40)
    d.construct_circle(E_hi, B); d.style(color="green", pattern="solid", weight="thin")
    c_e = g.Circle(E_hi, g.dist(E_hi, B))
    d.construct_circle_by_radius(B, g.lerp(Q, p2, 0.75)); d.style(color="sky", pattern="solid", weight="thin")
    c_s = g.Circle(B, ls)
    d_pts = g.circle_circle_intersect(c_e, c_s)
    D = d_pts[0] if d_pts[0][1] < d_pts[1][1] else d_pts[1]
    d.construct_intersection(g.pick_safe_click_on_circle(c_e, [O, B, C, E_hi, d_pts[0], d_pts[1]], bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_s, [O, B, C, E_hi, d_pts[0], d_pts[1]], bounds=BOUNDS))
    D = r.find_actual_dot(d, D, radius=45)
    d.construct_segment(B, D); d.style(color="green", pattern="solid", weight="thin")
    a_pts = g.line_circle_intersect(g.Line(B, D), c_o)
    A = a_pts[0] if g.dist(a_pts[0], B) > g.dist(a_pts[1], B) else a_pts[1]
    d.construct_intersection(g.midpoint(A, D), g.pick_safe_click_on_circle(c_o, [O, B, C, E_hi, A, D], bounds=BOUNDS))
    A = r.find_actual_dot(d, A, radius=45); d.label_point(A, "A")
    d.construct_segment(A, B); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_segment(A, C); d.style(color="blue", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s174_ex02.png")
    d.drag_vertex(ra2, [(520, 330), (465, 330), (495, 330)], step_dur=0.55)
    d.finish_problem("sketches/ch03/s174_ex02_2p_R_ra.gsp")


def build_s174_03(d: GSPDriver) -> None:
    """§174 Ex. 3: Construct triangle ABC given b - c, r, r_a (classic §174: XXa = b-c, circles (I, r) and (Ia, r_a)!)."""
    d.begin_problem("videos/ch03_s174_ex03_b_minus_c_r_ra.mp4")
    # b-c = 140, r = 100, r_a = 240 -> X=(960, 820), Xa=(1100, 820), I=(960, 720), Ia=(1100, 1060) -> A around (860, 477)!
    d1, d2, d_mid, ld = r.add_given_segment(d, (210, 210), (350, 210), labels=("d1", "d2"))
    r1, r2, r_mid, lr = r.add_given_segment(d, (210, 275), (310, 275), labels=("r1", "r2"))
    ra1, ra2, ra_mid, lra = r.add_given_segment(d, (210, 340), (450, 340), labels=("ra1", "ra2"))

    X = (960, 820)
    Xdir = (1640, 820)
    d.add_point(X, "X"); d.add_point(Xdir)
    d.construct_line(X, Xdir); d.style(color="sky", pattern="solid", weight="thin")
    l_bc = g.Line(X, Xdir)
    Xa = r.lay_off_on_ray(d, X, Xdir, d_mid, ld, label="Xa", hide_ray=True, hide_dir_pt=False, ray_already_exists=False)

    # I above X at height r; Ia below Xa at depth r_a!
    d.construct_perp(X, g.lerp(X, Xdir, 0.7)); d.style(color="sky", pattern="solid", weight="thin")
    p_x = g.perp_line(X, l_bc)
    I = (X[0], X[1] - lr)
    d.construct_circle_by_radius(X, r_mid); d.style(color="sky", pattern="solid", weight="thin")
    c_r = g.Circle(X, lr)
    d.construct_intersection(g.pick_safe_click_on_line(p_x, [X, Xa, I], bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_r, [X, Xa, I], bounds=BOUNDS))
    d.label_point(I, "I")
    d.select_objects(g.pick_safe_click_on_circle(c_r, [X, Xa, I], bounds=BOUNDS)); d.hide_selected()

    d.construct_perp(Xa, g.lerp(Xa, Xdir, 0.7)); d.style(color="sky", pattern="solid", weight="thin")
    p_xa = g.perp_line(Xa, l_bc)
    Ia = (Xa[0], Xa[1] + lra)
    d.construct_circle_by_radius(Xa, ra_mid); d.style(color="sky", pattern="solid", weight="thin")
    c_ra = g.Circle(Xa, lra)
    d.construct_intersection(g.pick_safe_click_on_line(p_xa, [X, Xa, Ia], bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_ra, [X, Xa, Ia], bounds=BOUNDS))
    d.label_point(Ia, "Ia")
    d.select_objects(g.pick_safe_click_on_circle(c_ra, [X, Xa, Ia], bounds=BOUNDS)); d.hide_selected()

    _triangle_from_two_circles_external_tangents(d, X, Xa, I, lr, Ia, lra, l_bc)

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s174_ex03.png")
    d.drag_vertex(d2, [(390, 210), (315, 210), (350, 210)], step_dur=0.55)
    d.finish_problem("sketches/ch03/s174_ex03_b_minus_c_r_ra.gsp")


def build_s174_04(d: GSPDriver) -> None:
    """§174 Ex. 4: Construct triangle ABC given b + c, r_b, r_c (XbXc = b+c, excircles (Ib, r_b) & (Ic, r_c)!)."""
    d.begin_problem("videos/ch03_s174_ex04_b_plus_c_rb_rc.mp4")
    # b+c = 620, r_b = 240, r_c = 175 -> Xc=(760, 1020), Xb=(1380, 1020), Ic=(760, 845), Ib=(1380, 780) -> internal tangents meet at A!
    s1, s2, s_mid, ls = r.add_given_segment(d, (210, 210), (830, 210), labels=("s1", "s2"))
    rb1, rb2, rb_mid, lrb = r.add_given_segment(d, (210, 275), (450, 275), labels=("rb1", "rb2"))
    rc1, rc2, rc_mid, lrc = r.add_given_segment(d, (210, 340), (385, 340), labels=("rc1", "rc2"))

    Xc = (760, 1020)
    Xdir = (1660, 1020)
    d.add_point(Xc, "Xc"); d.add_point(Xdir)
    d.construct_line(Xc, Xdir); d.style(color="sky", pattern="solid", weight="thin")
    l_bc = g.Line(Xc, Xdir)
    Xb = r.lay_off_on_ray(d, Xc, Xdir, s_mid, ls, label="Xb", hide_ray=True, hide_dir_pt=False, ray_already_exists=False)

    # Ic above Xc at height r_c; Ib above Xb at height r_b!
    d.construct_perp(Xc, g.lerp(Xc, Xb, 0.5)); d.style(color="sky", pattern="solid", weight="thin")
    p_xc = g.perp_line(Xc, l_bc)
    Ic = (Xc[0], Xc[1] - lrc)
    d.construct_circle_by_radius(Xc, rc_mid); d.style(color="sky", pattern="solid", weight="thin")
    c_rc = g.Circle(Xc, lrc)
    d.construct_intersection(g.pick_safe_click_on_line(p_xc, [Xc, Xb, Ic], bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_rc, [Xc, Xb, Ic], bounds=BOUNDS))
    d.label_point(Ic, "Ic")
    d.select_objects(g.pick_safe_click_on_circle(c_rc, [Xc, Xb, Ic], bounds=BOUNDS)); d.hide_selected()

    d.construct_perp(Xb, g.lerp(Xc, Xb, 0.5)); d.style(color="sky", pattern="solid", weight="thin")
    p_xb = g.perp_line(Xb, l_bc)
    Ib = (Xb[0], Xb[1] - lrb)
    d.construct_circle_by_radius(Xb, rb_mid); d.style(color="sky", pattern="solid", weight="thin")
    c_rb = g.Circle(Xb, lrb)
    d.construct_intersection(g.pick_safe_click_on_line(p_xb, [Xc, Xb, Ib], bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_rb, [Xc, Xb, Ib], bounds=BOUNDS))
    d.label_point(Ib, "Ib")
    d.select_objects(g.pick_safe_click_on_circle(c_rb, [Xc, Xb, Ib], bounds=BOUNDS)); d.hide_selected()

    _triangle_from_two_excircles_internal_tangents(d, Xb, Xc, Ib, lrb, Ic, lrc, l_bc)

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s174_ex04.png")
    d.drag_vertex(rb2, [(485, 275), (415, 275), (450, 275)], step_dur=0.55)
    d.finish_problem("sketches/ch03/s174_ex04_b_plus_c_rb_rc.gsp")


def build_s174_05(d: GSPDriver) -> None:
    """§174 Ex. 5: Construct triangle ABC given b - c, h_a, r_a (r = h_a*r_a/(h_a+2r_a) -> Ex. 3!)."""
    d.begin_problem("videos/ch03_s174_ex05_b_minus_c_ha_ra.mp4")
    # b-c = 140, h_a = 300, r_a = 240 -> r = 300*240/780 = 92.3!
    d1, d2, d_mid, ld = r.add_given_segment(d, (200, 200), (340, 200), labels=("d1", "d2"))
    h1, h2, h_mid, lh = r.add_given_segment(d, (200, 265), (500, 265), labels=("h1", "h2"))
    ra1, ra2, ra_mid, lra = r.add_given_segment(d, (200, 330), (440, 330), labels=("ra1", "ra2"))

    # Construct h_a + 2*r_a -> r = h_a * r_a / (h_a + 2*r_a)
    S0 = (200, 440)
    Sdir = (1060, 440)
    d.add_point(S0); d.add_point(Sdir)
    d.construct_ray(S0, Sdir); d.style(color="sky", pattern="solid", weight="thin")
    Ph = r.lay_off_on_ray(d, S0, Sdir, h_mid, lh, hide_ray=False, hide_dir_pt=False, ray_already_exists=True)
    P1 = r.lay_off_on_ray(d, Ph, Sdir, ra_mid, lra, hide_ray=False, hide_dir_pt=False, ray_already_exists=True)
    P2 = r.lay_off_on_ray(d, P1, Sdir, ra_mid, lra, hide_ray=True, hide_dir_pt=True, ray_already_exists=True)
    d.construct_segment(S0, P2); d.style(color="sky", pattern="solid", weight="thin")
    o_r, Xr, lr = _fourth_prop(d, (200, 540), g.lerp(P1, P2, 0.5), lh + 2 * lra, h_mid, lh, ra_mid, lra, dx1=820, dx2=120, dy2=300)
    r_mid = g.midpoint(o_r, Xr)

    X = (1080, 840)
    Xdir = (1700, 840)
    d.add_point(X, "X"); d.add_point(Xdir)
    d.construct_line(X, Xdir); d.style(color="sky", pattern="solid", weight="thin")
    l_bc = g.Line(X, Xdir)
    Xa = r.lay_off_on_ray(d, X, Xdir, d_mid, ld, label="Xa", hide_ray=True, hide_dir_pt=False, ray_already_exists=False)

    d.construct_perp(X, g.lerp(Xa, Xdir, 0.6)); d.style(color="sky", pattern="solid", weight="thin")
    p_x = g.perp_line(X, l_bc)
    I = (X[0], X[1] - lr)
    d.construct_circle_by_radius(X, r_mid); d.style(color="sky", pattern="solid", weight="thin")
    c_r = g.Circle(X, lr)
    d.construct_intersection(g.pick_safe_click_on_line(p_x, [X, Xa, I], bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_r, [X, Xa, I], bounds=BOUNDS))
    d.label_point(I, "I")
    d.select_objects(g.pick_safe_click_on_circle(c_r, [X, Xa, I], bounds=BOUNDS)); d.hide_selected()

    d.construct_perp(Xa, g.lerp(Xa, Xdir, 0.6)); d.style(color="sky", pattern="solid", weight="thin")
    p_xa = g.perp_line(Xa, l_bc)
    Ia = (Xa[0], Xa[1] + lra)
    d.construct_circle_by_radius(Xa, ra_mid); d.style(color="sky", pattern="solid", weight="thin")
    c_ra = g.Circle(Xa, lra)
    d.construct_intersection(g.pick_safe_click_on_line(p_xa, [X, Xa, Ia], bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_ra, [X, Xa, Ia], bounds=BOUNDS))
    d.label_point(Ia, "Ia")
    d.select_objects(g.pick_safe_click_on_circle(c_ra, [X, Xa, Ia], bounds=BOUNDS)); d.hide_selected()

    _triangle_from_two_circles_external_tangents(d, X, Xa, I, lr, Ia, lra, l_bc)

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s174_ex05.png")
    d.drag_vertex(h2, [(540, 265), (460, 265), (500, 265)], step_dur=0.55)
    d.finish_problem("sketches/ch03/s174_ex05_b_minus_c_ha_ra.gsp")


def build_s174_06(d: GSPDriver) -> None:
    """§174 Ex. 6: Construct triangle ABC given b + c, A, r_a (angle A & r_a fix Ia & p=AZa -> p-a = (b+c)-p = AZ -> I!)."""
    d.begin_problem("videos/ch03_s174_ex06_b_plus_c_A_ra.mp4")
    # A = 54 deg, r_a = 270 -> p = r_a/tan(27) = 530; b+c = 680 -> AZ = (b+c) - p = 150 -> r = 150*tan(27) = 76.4 (r_a/r = 3.53 >> 2.66)!
    s1, s2, s_mid, ls = r.add_given_segment(d, (210, 210), (890, 210), labels=("s1", "s2"))
    ra1, ra2, ra_mid, lra = r.add_given_segment(d, (210, 275), (480, 275), labels=("ra1", "ra2"))
    vA, ag1, ag2 = r.add_given_angle(d, (230, 480), len_ray=140.0, deg1=0.0, deg2=-54.0, label="A0")

    A = (620, 980)
    Adir = (1580, 980)
    d.add_point(A, "A"); d.add_point(Adir)
    d.construct_ray(A, Adir); d.style(color="sky", pattern="solid", weight="thin")
    l_ab = g.Line(A, Adir)
    l_ac = r.copy_angle_to_ray(d, vA, ag1, ag2, A, Adir, same_orientation=True, ray_dst_exists=True)
    d.style(color="sky", pattern="solid", weight="thin")
    cx, cy = l_ac.direction()
    if cy > 0:
        cx, cy = -cx, -cy
    Cdir = (A[0] + cx * 240.0, A[1] + cy * 240.0)
    d.add_point(Cdir)
    d.construct_angle_bisector(Adir, A, Cdir); d.style(color="sky", pattern="solid", weight="thin")
    l_bis = g.angle_bisector(Adir, A, Cdir)

    # Parallel to AB at height r_a meets bisector at Ia -> foot Za gives p = AZa!
    d.construct_perp(A, g.lerp(A, Adir, 0.4)); d.style(color="sky", pattern="solid", weight="thin")
    p_a = g.perp_line(A, l_ab)
    Pra = (A[0], A[1] - lra)
    d.construct_circle_by_radius(A, ra_mid); d.style(color="sky", pattern="solid", weight="thin")
    c_ra = g.Circle(A, lra)
    d.construct_intersection(g.pick_safe_click_on_line(p_a, [A, Pra], bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_ra, [A, Pra], bounds=BOUNDS))
    d.select_objects(g.pick_safe_click_on_circle(c_ra, [A, Pra], bounds=BOUNDS)); d.hide_selected()
    d.construct_parallel(Pra, g.lerp(A, Adir, 0.4)); d.style(color="sky", pattern="solid", weight="thin")
    par_ra = g.parallel_line(Pra, l_ab)
    Ia = g.line_line_intersect(par_ra, l_bis)
    d.construct_intersection(g.midpoint(Pra, Ia), g.pick_safe_click_on_line(l_bis, [A, Ia], bounds=BOUNDS), "Ia")
    Ia = r.find_actual_dot(d, Ia, radius=40)
    Za = l_ab.project(Ia)
    d.construct_perp(Ia, g.lerp(A, Adir, 0.4)); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_intersection(g.midpoint(Ia, Za), g.lerp(Za, Adir, 0.5), "Za")

    # Lay off Spt = b+c on ray AB -> segment Za-Spt = (b+c) - p = p - a = AZ! Lay off from A -> Z -> perp meets bisector at I!
    Spt = r.lay_off_on_ray(d, A, Adir, s_mid, ls, hide_ray=False, hide_dir_pt=False, ray_already_exists=True)
    d.construct_segment(Za, Spt); d.style(color="green", pattern="solid", weight="medium")
    Z = r.lay_off_on_ray(d, A, Adir, g.midpoint(Za, Spt), g.dist(Za, Spt), label="Z", hide_ray=False, hide_dir_pt=False, ray_already_exists=True)
    d.construct_perp(Z, g.lerp(Z, Za, 0.5)); d.style(color="sky", pattern="solid", weight="thin")
    p_z = g.perp_line(Z, l_ab)
    I = g.line_line_intersect(p_z, l_bis)
    d.construct_intersection(g.midpoint(Z, I), g.midpoint(A, I), "I")
    I = r.find_actual_dot(d, I, radius=40)

    _common_internal_tangent_I_Ia_inside_angle(d, A, l_ab, l_ac, I, Z, Ia, Za)

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s174_ex06.png")
    d.drag_vertex(s2, [(915, 210), (860, 210), (890, 210)], step_dur=0.55)
    d.finish_problem("sketches/ch03/s174_ex06_b_plus_c_A_ra.gsp")


def build_s174_07(d: GSPDriver) -> None:
    """§174 Ex. 7: Construct triangle ABC given b + c, B - C, r_c (trapezoid XcXbIbIc has angle(BC, IcIb) = (B-C)/2!)."""
    d.begin_problem("videos/ch03_s174_ex07_b_plus_c_B_minus_C_rc.mp4")
    # XcXb = b+c = 620, XcIc = r_c = 175, B-C = 22 deg -> half = 11 deg -> r_b = 175 + 620*tan(11) = 295!
    s1, s2, s_mid, ls = r.add_given_segment(d, (210, 210), (830, 210), labels=("s1", "s2"))
    rc1, rc2, rc_mid, lrc = r.add_given_segment(d, (210, 275), (385, 275), labels=("rc1", "rc2"))
    vD, ag1, ag2 = r.add_given_angle(d, (230, 480), len_ray=140.0, deg1=0.0, deg2=-22.0, label="d0")

    d.construct_angle_bisector(ag1, vD, ag2); d.style(color="sky", pattern="solid", weight="thin")
    bx, by = g.Line(vD, g.midpoint(ag1, ag2)).direction()
    Ub = (vD[0] + bx * 140.0, vD[1] + by * 140.0)
    d.add_point(Ub)

    Xc = (760, 1020)
    Xdir = (1660, 1020)
    d.add_point(Xc, "Xc"); d.add_point(Xdir)
    d.construct_line(Xc, Xdir); d.style(color="sky", pattern="solid", weight="thin")
    l_bc = g.Line(Xc, Xdir)
    Xb = r.lay_off_on_ray(d, Xc, Xdir, s_mid, ls, label="Xb", hide_ray=True, hide_dir_pt=False, ray_already_exists=False)

    d.construct_perp(Xc, g.lerp(Xc, Xb, 0.5)); d.style(color="sky", pattern="solid", weight="thin")
    p_xc = g.perp_line(Xc, l_bc)
    Ic = (Xc[0], Xc[1] - lrc)
    d.construct_circle_by_radius(Xc, rc_mid); d.style(color="sky", pattern="solid", weight="thin")
    c_rc = g.Circle(Xc, lrc)
    d.construct_intersection(g.pick_safe_click_on_line(p_xc, [Xc, Xb, Ic], bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_rc, [Xc, Xb, Ic], bounds=BOUNDS))
    d.label_point(Ic, "Ic")
    d.select_objects(g.pick_safe_click_on_circle(c_rc, [Xc, Xb, Ic], bounds=BOUNDS)); d.hide_selected()

    # Horizontal parallel through Ic + copy half-angle (B-C)/2 upward-right -> meets perp at Xb in Ib!
    d.construct_perp(Xb, g.lerp(Xc, Xb, 0.5)); d.style(color="sky", pattern="solid", weight="thin")
    p_xb = g.perp_line(Xb, l_bc)
    Ic_r = (Ic[0] + 200.0, Ic[1])
    d.add_point(Ic_r)
    l_icib = r.copy_angle_to_ray(d, vD, ag1, Ub, Ic, Ic_r, same_orientation=True, ray_dst_exists=False)
    d.style(color="green", pattern="solid", weight="thin")
    Ib = g.line_line_intersect(l_icib, p_xb)
    d.construct_intersection(g.pick_safe_click_on_line(l_icib, [Ic, Ic_r, Ib], bounds=BOUNDS),
                             g.pick_safe_click_on_line(p_xb, [Xb, Ib], bounds=BOUNDS), "Ib")
    Ib = r.find_actual_dot(d, Ib, radius=40)
    d.select_objects(Ic_r); d.hide_selected()

    _triangle_from_two_excircles_internal_tangents(d, Xb, Xc, Ib, g.dist(Ib, Xb), Ic, lrc, l_bc)

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s174_ex07.png")
    d.drag_vertex(rc2, [(415, 275), (355, 275), (385, 275)], step_dur=0.55)
    d.finish_problem("sketches/ch03/s174_ex07_b_plus_c_B_minus_C_rc.gsp")


def build_s174_08(d: GSPDriver) -> None:
    """§174 Ex. 8: Construct triangle ABC given b + c, h_b + h_c, r (sin A = (h_b+h_c)/(b+c) -> p = (b+c) - AZ!)."""
    d.begin_problem("videos/ch03_s174_ex08_b_plus_c_hb_plus_hc_r.mp4")
    # b+c = 680, h_b+h_c = 550 -> A = 54.0 deg; r = 75 -> AZ = 147 -> p = 680 - 147 = 533 -> r_a = 272 (r_a/r = 3.62 >> 2.66)!
    s1, s2, s_mid, ls = r.add_given_segment(d, (200, 210), (880, 210), labels=("s1", "s2"))
    h1, h2, h_mid, lh = r.add_given_segment(d, (200, 275), (750, 275), labels=("h1", "h2"))
    r1, r2, r_mid, lr = r.add_given_segment(d, (200, 340), (275, 340), labels=("r1", "r2"))

    # Right triangle on diameter s1-s2 with leg s2-W = h_b+h_c -> angle W-s1-s2 = A!
    d.construct_midpoint(s_mid)
    d.construct_circle(s_mid, s1); d.style(color="sky", pattern="solid", weight="thin")
    c_s = g.Circle(s_mid, ls / 2.0)
    d.construct_circle_by_radius(s2, h_mid); d.style(color="sky", pattern="solid", weight="thin")
    c_h = g.Circle(s2, lh)
    w_pts = g.circle_circle_intersect(c_s, c_h)
    W = w_pts[0] if w_pts[0][1] > w_pts[1][1] else w_pts[1]
    d.construct_intersection(g.pick_safe_click_on_circle(c_s, [s1, s2, s_mid, w_pts[0], w_pts[1]], bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_h, [s1, s2, s_mid, w_pts[0], w_pts[1]], bounds=BOUNDS))
    d.label_point(W, "W")
    d.select_objects(g.pick_safe_click_on_circle(c_s, [s1, s2, s_mid, w_pts[0], w_pts[1]], bounds=BOUNDS),
                     g.pick_safe_click_on_circle(c_h, [s1, s2, s_mid, w_pts[0], w_pts[1]], bounds=BOUNDS))
    d.hide_selected()
    d.construct_segment(s1, W); d.style(color="green", pattern="solid", weight="medium")

    # Place angle A at A = (620, 910)
    A = (620, 910)
    Adir = (1580, 910)
    d.add_point(A, "A"); d.add_point(Adir)
    d.construct_ray(A, Adir); d.style(color="sky", pattern="solid", weight="thin")
    l_ab = g.Line(A, Adir)
    l_ac = r.copy_angle_to_ray(d, s1, s2, W, A, Adir, same_orientation=False, ray_dst_exists=True)
    d.style(color="sky", pattern="solid", weight="thin")
    cx, cy = l_ac.direction()
    if cy > 0:
        cx, cy = -cx, -cy
    Cdir = (A[0] + cx * 240.0, A[1] + cy * 240.0)
    d.add_point(Cdir)
    d.construct_angle_bisector(Adir, A, Cdir); d.style(color="sky", pattern="solid", weight="thin")
    l_bis = g.angle_bisector(Adir, A, Cdir)

    # Parallel to AB at height r meets bisector at I -> foot Z gives AZ = p - a!
    d.construct_perp(A, g.lerp(A, Adir, 0.4)); d.style(color="sky", pattern="solid", weight="thin")
    p_a = g.perp_line(A, l_ab)
    Pr = (A[0], A[1] - lr)
    d.construct_circle_by_radius(A, r_mid); d.style(color="sky", pattern="solid", weight="thin")
    c_r = g.Circle(A, lr)
    d.construct_intersection(g.pick_safe_click_on_line(p_a, [A, Pr], bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_r, [A, Pr], bounds=BOUNDS))
    d.select_objects(g.pick_safe_click_on_circle(c_r, [A, Pr], bounds=BOUNDS)); d.hide_selected()
    d.construct_parallel(Pr, g.lerp(A, Adir, 0.4)); d.style(color="sky", pattern="solid", weight="thin")
    par_r = g.parallel_line(Pr, l_ab)
    I = g.line_line_intersect(par_r, l_bis)
    d.construct_intersection(g.midpoint(Pr, I), g.midpoint(A, I), "I")
    I = r.find_actual_dot(d, I, radius=40)
    Z = l_ab.project(I)
    d.construct_perp(I, g.lerp(A, Adir, 0.4)); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_intersection(g.midpoint(I, Z), g.lerp(Z, Adir, 0.5), "Z")

    # Lay off Spt = b+c from A on ray AB -> Z-Spt = (b+c) - (p-a) = p! Lay off p from A -> Za -> perp meets bisector at Ia!
    Spt = r.lay_off_on_ray(d, A, Adir, g.lerp(s1, s2, 0.25), ls, hide_ray=False, hide_dir_pt=False, ray_already_exists=True)
    d.construct_segment(Z, Spt); d.style(color="green", pattern="solid", weight="medium")
    Za = r.lay_off_on_ray(d, A, Adir, g.midpoint(Z, Spt), g.dist(Z, Spt), label="Za", hide_ray=False, hide_dir_pt=False, ray_already_exists=True)
    d.construct_perp(Za, g.lerp(Za, Spt, 0.5)); d.style(color="sky", pattern="solid", weight="thin")
    p_za = g.perp_line(Za, l_ab)
    Ia = g.line_line_intersect(p_za, l_bis)
    d.construct_intersection(g.midpoint(Za, Ia), g.pick_safe_click_on_line(l_bis, [A, I, Ia], bounds=BOUNDS), "Ia")
    Ia = r.find_actual_dot(d, Ia, radius=40)

    _common_internal_tangent_I_Ia_inside_angle(d, A, l_ab, l_ac, I, Z, Ia, Za)

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s174_ex08.png")
    d.drag_vertex(r2, [(288, 340), (262, 340), (275, 340)], step_dur=0.55)
    d.finish_problem("sketches/ch03/s174_ex08_b_plus_c_hb_plus_hc_r.gsp")


def build_s174_09(d: GSPDriver) -> None:
    """§174 Ex. 9: Construct triangle ABC given b - c, h_c - h_b, r (exact Heron-Pythagorean formula for a = w + u!)."""
    d.begin_problem("videos/ch03_s174_ex09_b_minus_c_hc_minus_hb_r.mp4")
    # Given b-c = 200, h_c-h_b = 165 -> sin A = 165/200 = 0.825 -> A = 55.6 deg; r = 95 -> x = AZ = 180.4!
    # u = 2*r^2/x = 100.1, v = sqrt(d^2 + 4r^2) = sqrt(40000+36100) = 275.9, w = sqrt(v^2+u^2) = 293.5 -> a = w+u = 393.6 -> p = x+a = 574!
    h1, h2, h_mid, lh = r.add_given_segment(d, (200, 195), (365, 195), labels=("h1", "h2"))
    d1, d2, d_mid, ld = r.add_given_segment(d, (200, 260), (400, 260), labels=("d1", "d2"))
    r1, r2, r_mid, lr = r.add_given_segment(d, (200, 395), (295, 395), labels=("r1", "r2"))

    # Right triangle on d1-d2 -> angle W-d1-d2 = A!
    d.construct_midpoint(d_mid)
    d.construct_circle(d_mid, d1); d.style(color="sky", pattern="solid", weight="thin")
    c_d = g.Circle(d_mid, ld / 2.0)
    d.construct_circle_by_radius(d2, h_mid); d.style(color="sky", pattern="solid", weight="thin")
    c_h = g.Circle(d2, lh)
    w_pts = g.circle_circle_intersect(c_d, c_h)
    W = w_pts[0] if w_pts[0][1] > w_pts[1][1] else w_pts[1]
    d.construct_intersection(g.pick_safe_click_on_circle(c_d, [d1, d2, d_mid, w_pts[0], w_pts[1]], bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_h, [d1, d2, d_mid, w_pts[0], w_pts[1]], bounds=BOUNDS))
    d.label_point(W, "W")
    d.select_objects(g.pick_safe_click_on_circle(c_d, [d1, d2, d_mid, w_pts[0], w_pts[1]], bounds=BOUNDS),
                     g.pick_safe_click_on_circle(c_h, [d1, d2, d_mid, w_pts[0], w_pts[1]], bounds=BOUNDS))
    d.hide_selected()
    d.construct_segment(d1, W); d.style(color="green", pattern="solid", weight="medium")

    # Place angle A at A = (740, 1020) and incircle (I, r) -> gives x = AZ!
    A = (740, 1020)
    Adir = (1660, 1020)
    d.add_point(A, "A"); d.add_point(Adir)
    d.construct_ray(A, Adir); d.style(color="sky", pattern="solid", weight="thin")
    l_ab = g.Line(A, Adir)
    l_ac = r.copy_angle_to_ray(d, d1, d2, W, A, Adir, same_orientation=False, ray_dst_exists=True)
    d.style(color="sky", pattern="solid", weight="thin")
    cx, cy = l_ac.direction()
    if cy > 0:
        cx, cy = -cx, -cy
    Cdir = (A[0] + cx * 240.0, A[1] + cy * 240.0)
    d.add_point(Cdir)
    d.construct_angle_bisector(Adir, A, Cdir); d.style(color="sky", pattern="solid", weight="thin")
    l_bis = g.angle_bisector(Adir, A, Cdir)

    d.construct_perp(A, g.lerp(A, Adir, 0.4)); d.style(color="sky", pattern="solid", weight="thin")
    p_a = g.perp_line(A, l_ab)
    Pr = (A[0], A[1] - lr)
    d.construct_circle_by_radius(A, r_mid); d.style(color="sky", pattern="solid", weight="thin")
    c_r = g.Circle(A, lr)
    d.construct_intersection(g.pick_safe_click_on_line(p_a, [A, Pr], bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_r, [A, Pr], bounds=BOUNDS))
    d.select_objects(g.pick_safe_click_on_circle(c_r, [A, Pr], bounds=BOUNDS)); d.hide_selected()
    d.construct_parallel(Pr, g.lerp(A, Adir, 0.4)); d.style(color="sky", pattern="solid", weight="thin")
    par_r = g.parallel_line(Pr, l_ab)
    I = g.line_line_intersect(par_r, l_bis)
    d.construct_intersection(g.midpoint(Pr, I), g.midpoint(A, I), "I")
    I = r.find_actual_dot(d, I, radius=40)
    Z = l_ab.project(I)
    d.construct_perp(I, g.lerp(A, Adir, 0.4)); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_intersection(g.midpoint(I, Z), g.lerp(Z, Adir, 0.5), "Z")
    lx = g.dist(A, Z)
    d.construct_segment(A, Z); d.style(color="purple", pattern="solid", weight="medium")

    # Construct 2r -> u = (2r * r) / x -> v = sqrt(d^2 + (2r)^2) -> w = sqrt(v^2 + u^2) -> a = w + u -> Za at Z + a!
    r2x = r.reflect_point_across_point(d, r1, r2)
    d.construct_segment(r1, r2x); d.style(color="sky", pattern="solid", weight="thin")
    o_u, Xu, lu = _fourth_prop(d, (200, 500), g.midpoint(A, Z), lx, g.lerp(r2, r2x, 0.5), 2 * lr, r_mid, lr, dx1=260, dx2=80, dy2=220)
    u_mid = g.midpoint(o_u, Xu)

    # Right triangle P0=(200, 820) with legs d (horizontal) and 2r (down) -> hyp v; perp at P2 with leg u -> hyp w!
    P0 = (200, 820)
    P1 = (200 + ld, 820)
    d.add_point(P0); d.add_point((520, 820))
    d.construct_ray(P0, (520, 820)); d.style(color="sky", pattern="solid", weight="thin")
    P1 = r.lay_off_on_ray(d, P0, (520, 820), g.lerp(d1, d2, 0.25), ld, hide_ray=True, hide_dir_pt=True, ray_already_exists=True)
    d.construct_segment(P0, P1); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_perp(P0, g.midpoint(P0, P1)); d.style(color="sky", pattern="solid", weight="thin")
    p_v0 = g.perp_line(P0, g.Line(P0, P1))
    P2 = (P0[0], P0[1] + 2 * lr)
    d.construct_circle_by_radius(P0, g.lerp(r2, r2x, 0.5)); d.style(color="sky", pattern="solid", weight="thin")
    c_2r = g.Circle(P0, 2 * lr)
    d.construct_intersection(g.pick_safe_click_on_line(p_v0, [P0, P1, P2], bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_2r, [P0, P1, P2], bounds=BOUNDS))
    d.select_objects(g.pick_safe_click_on_circle(c_2r, [P0, P1, P2], bounds=BOUNDS)); d.hide_selected()
    d.construct_segment(P1, P2); d.style(color="sky", pattern="solid", weight="thin")

    # Perp to P1-P2 at P1 going down-right of length u -> P3 so P2-P3 = w!
    d.construct_perp(P1, g.midpoint(P1, P2)); d.style(color="sky", pattern="solid", weight="thin")
    p_w = g.perp_line(P1, g.Line(P1, P2))
    wx, wy = p_w.direction()
    if wx < 0:
        wx, wy = -wx, -wy
    P3 = (P1[0] + wx * lu, P1[1] + wy * lu)
    d.construct_circle_by_radius(P1, u_mid); d.style(color="sky", pattern="solid", weight="thin")
    c_u = g.Circle(P1, lu)
    d.construct_intersection(g.pick_safe_click_on_line(p_w, [P1, P2, P3], bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_u, [P1, P2, P3], bounds=BOUNDS))
    d.select_objects(g.pick_safe_click_on_circle(c_u, [P1, P2, P3], bounds=BOUNDS)); d.hide_selected()
    d.construct_segment(P2, P3); d.style(color="green", pattern="solid", weight="medium")
    lw = g.dist(P2, P3)

    # Lay off w then u from Z along ray AB -> Za (since ZZa = a = w + u -> AZa = p)!
    Zw = r.lay_off_on_ray(d, Z, Adir, g.midpoint(P2, P3), lw, hide_ray=False, hide_dir_pt=False, ray_already_exists=True)
    Za = r.lay_off_on_ray(d, Zw, Adir, u_mid, lu, label="Za", hide_ray=False, hide_dir_pt=False, ray_already_exists=True)
    d.construct_perp(Za, g.lerp(Zw, Za, 0.5)); d.style(color="sky", pattern="solid", weight="thin")
    p_za = g.perp_line(Za, l_ab)
    Ia = g.line_line_intersect(p_za, l_bis)
    d.construct_intersection(g.midpoint(Za, Ia), g.pick_safe_click_on_line(l_bis, [A, I, Ia], bounds=BOUNDS), "Ia")
    Ia = r.find_actual_dot(d, Ia, radius=40)

    _common_internal_tangent_I_Ia_inside_angle(d, A, l_ab, l_ac, I, Z, Ia, Za)

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s174_ex09.png")
    d.drag_vertex(r2, [(310, 395), (280, 395), (295, 395)], step_dur=0.55)
    d.finish_problem("sketches/ch03/s174_ex09_b_minus_c_hc_minus_hb_r.gsp")


def build_s174_10(d: GSPDriver) -> None:
    """§174 Ex. 10: Construct triangle ABC given b + c, r_c, h_c (exact quadratic sum/product for p -> a, b, c!)."""
    d.begin_problem("videos/ch03_s174_ex10_b_plus_c_rc_hc.mp4")
    # Valid scalene triangle (a=350, b=375, c=325 -> b+c = 700, 2p = 1050, p = 525, S = 52500 -> r = 100, r_c = 262.5, h_c = 323.1)!
    # Use clean numbers: s = b+c = 700, r_c = 260, h_c = 320 -> r = 320*260/840 = 99.05!
    # Check S0 = ((r_c - r)/r_c)*s = 433.3, P0 = r*(2*r_c - r) = 99.05 * 420.95 = 41695 -> sqrt(P0) = 204.2 < S0/2 = 216.7!
    # Roots of t^2 - S0*t + P0 = 0: 216.7 ± sqrt(216.7^2 - 41695) = 216.7 ± 72.5 -> u = 144.2!
    # p = (r_c / (2*r_c - r)) * (s + u) = (260 / 420.95) * 844.2 = 521.4 -> c = ((r_c-r)/r_c)*p = 322.8, b = 377.2, a = 342.8!
    s1, s2, s_mid, ls = r.add_given_segment(d, (200, 185), (900, 185), labels=("s1", "s2"))
    rc1, rc2, rc_mid, lrc = r.add_given_segment(d, (200, 260), (460, 260), labels=("rc1", "rc2"))
    hc1, hc2, hc_mid, lhc = r.add_given_segment(d, (200, 335), (520, 335), labels=("hc1", "hc2"))

    # Step 1: r = h_c*r_c / (h_c + 2*r_c) using clean fresh rays + reflection (zero double-intersection!)
    R0 = (200, 415)
    Rdir = (1080, 415)
    d.add_point(R0); d.add_point(Rdir)
    Ph = r.lay_off_on_ray(d, R0, Rdir, hc_mid, lhc, hide_ray=True, hide_dir_pt=False, ray_already_exists=False)
    Ph = r.find_actual_dot(d, Ph, radius=24)
    P1 = r.lay_off_on_ray(d, Ph, Rdir, rc_mid, lrc, hide_ray=True, hide_dir_pt=True, ray_already_exists=False)
    P1 = r.find_actual_dot(d, P1, radius=24)
    P2 = r.reflect_point_across_point(d, Ph, P1)
    d.construct_segment(R0, P2); d.style(color="sky", pattern="solid", weight="thin")
    o_r, Xr, lr = _fourth_prop(d, (200, 460), g.lerp(P1, P2, 0.5), lhc + 2 * lrc, hc_mid, lhc, rc_mid, lrc, dx1=860, dx2=90, dy2=220)
    r_mid = g.midpoint(o_r, Xr)

    # Step 2: On clean fresh rays from T0=(200, 730): r (Tr), r_c (Trc), 2*r_c = reflect(T0, Trc) -> (r_c - r) and (2*r_c - r)!
    T0 = (200, 730)
    Tdir = (820, 730)
    d.add_point(T0); d.add_point(Tdir)
    Tr = r.lay_off_on_ray(d, T0, Tdir, r_mid, lr, hide_ray=True, hide_dir_pt=False, ray_already_exists=False)
    Tr = r.find_actual_dot(d, Tr, radius=24)
    Trc = r.lay_off_on_ray(d, T0, Tdir, rc_mid, lrc, hide_ray=True, hide_dir_pt=True, ray_already_exists=False)
    Trc = r.find_actual_dot(d, Trc, radius=24)
    T2rc = r.reflect_point_across_point(d, T0, Trc)
    d.construct_segment(Tr, Trc); d.style(color="sky", pattern="solid", weight="thin")    # r_c - r
    diff_mid = g.midpoint(Tr, Trc)
    # Step 3a: S0 = (s * (r_c - r)) / r_c: put long s=700 on HORIZONTAL ray, short (r_c-r)=161 on SHORT vertical ray!
    o_s0, Xs0, ls0 = _fourth_prop(d, (200, 770), rc_mid, lrc, s_mid, ls, diff_mid, lrc - lr, dx1=740, dx2=90, dy2=280)
    d.construct_segment(Tr, T2rc); d.style(color="purple", pattern="solid", weight="thin") # 2*r_c - r
    tworc_mid = g.lerp(Trc, T2rc, 0.5)

    # Step 3b: G0 = sqrt(r * (2*r_c - r))!
    p_mp, G0, lg0 = _mean_prop(d, (560, 1020), r_mid, lr, tworc_mid, 2 * lrc - lr)
    # Semicircle on S0 (diameter o_s0 - Xs0) intersected with parallel at height G0 -> smaller root u!
    Ms0 = g.midpoint(o_s0, Xs0); d.construct_midpoint(Ms0)
    d.construct_circle(Ms0, o_s0); d.style(color="sky", pattern="solid", weight="thin")
    c_s0 = g.Circle(Ms0, ls0 / 2.0)
    d.construct_perp(o_s0, g.lerp(o_s0, Ms0, 0.5)); d.style(color="sky", pattern="solid", weight="thin")
    p_s0 = g.perp_line(o_s0, g.Line(o_s0, Xs0))
    nx, ny = p_s0.direction()
    if nx < 0:
        nx, ny = -nx, -ny
    Pg = (o_s0[0] + nx * lg0, o_s0[1] + ny * lg0)
    d.construct_circle_by_radius(o_s0, g.midpoint(p_mp, G0)); d.style(color="sky", pattern="solid", weight="thin")
    c_g0 = g.Circle(o_s0, lg0)
    d.construct_intersection(g.pick_safe_click_on_line(p_s0, [o_s0, Xs0, Pg], bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_g0, [o_s0, Xs0, Pg], bounds=BOUNDS))
    d.select_objects(g.pick_safe_click_on_circle(c_g0, [o_s0, Xs0, Pg], bounds=BOUNDS)); d.hide_selected()
    d.construct_parallel(Pg, g.lerp(o_s0, Ms0, 0.5)); d.style(color="sky", pattern="solid", weight="thin")
    par_g = g.parallel_line(Pg, g.Line(o_s0, Xs0))
    q_pts = g.line_circle_intersect(par_g, c_s0)
    Qu = q_pts[0] if g.dist(q_pts[0], o_s0) < g.dist(q_pts[1], o_s0) else q_pts[1]
    d.construct_intersection(g.pick_safe_click_on_line(par_g, [Pg, q_pts[0], q_pts[1]], bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_s0, [Ms0, o_s0, Xs0, q_pts[0], q_pts[1]], bounds=BOUNDS))
    d.select_objects(g.pick_safe_click_on_circle(c_s0, [Ms0, o_s0, Xs0, q_pts[0], q_pts[1]], bounds=BOUNDS)); d.hide_selected()
    d.construct_perp(Qu, g.lerp(o_s0, Ms0, 0.5)); d.style(color="sky", pattern="solid", weight="thin")
    Fu = g.Line(o_s0, Xs0).project(Qu)
    d.construct_intersection(g.midpoint(Qu, Fu), g.lerp(Fu, Ms0, 0.5))
    d.construct_segment(o_s0, Fu); d.style(color="green", pattern="solid", weight="medium")  # u!
    lu = g.dist(o_s0, Fu)

    # Step 4: s + u -> p = (r_c * (s + u)) / (2*r_c - r) -> c = ((r_c - r) * p) / r_c -> b = s - c, a = 2p - s!
    Su = r.lay_off_on_ray(d, s2, (1160, 185), g.midpoint(o_s0, Fu), lu, hide_ray=True, hide_dir_pt=True, ray_already_exists=False)
    Su = r.find_actual_dot(d, Su, radius=24)
    d.construct_segment(s1, Su); d.style(color="sky", pattern="solid", weight="thin")

    o_p, Xp, lp = _fourth_prop(d, (1120, 260), tworc_mid, 2 * lrc - lr, rc_mid, lrc, g.lerp(s2, Su, 0.5), ls + lu, dx1=480, dx2=90, dy2=560)
    # Hide Tr-T2rc so diff_mid (Tr-Trc) has zero overlap for o_c!
    d.select_objects(tworc_mid); d.hide_selected()
    o_c, Xc_s, lc = _fourth_prop(d, (1480, 260), rc_mid, lrc, diff_mid, lrc - lr, g.midpoint(o_p, Xp), lp, dx1=320, dx2=70, dy2=380)

    # b = s - c (on s1-s2), a = 2p - s! Hide s1-Su first so s1-s2 is clean!
    d.select_objects(g.lerp(s2, Su, 0.5)); d.hide_selected()
    d.construct_circle_by_radius(s1, g.midpoint(o_c, Xc_s)); d.style(color="sky", pattern="solid", weight="thin")
    c_sc = g.Circle(s1, lc)
    Pc_cut = (s1[0] + lc, s1[1])
    d.construct_intersection(g.pick_safe_click_on_circle(c_sc, [s1, s2, Pc_cut], bounds=BOUNDS), g.lerp(Pc_cut, s2, 0.5))
    Pc_cut = r.find_actual_dot(d, Pc_cut, radius=24)
    d.select_objects(g.pick_safe_click_on_circle(c_sc, [s1, s2, Pc_cut], bounds=BOUNDS)); d.hide_selected()
    d.construct_segment(Pc_cut, s2); d.style(color="green", pattern="solid", weight="medium")  # b!
    lb = ls - lc

    # 2p = reflect(o_p, Xp); lay off c (= o_c-Xc_s, solid) then b (= Pc_cut-s2, solid) along o_p->Xp2 -> Pa_cut-Xp2 = 2p - s = a!
    Xp2 = r.reflect_point_across_point(d, o_p, Xp)
    d.select_objects(g.midpoint(o_p, Xp)); d.hide_selected()
    Pc_on_p = r.lay_off_on_ray(d, o_p, Xp2, g.midpoint(o_c, Xc_s), lc, hide_ray=True, hide_dir_pt=False, ray_already_exists=False)
    Pc_on_p = r.find_actual_dot(d, Pc_on_p, radius=24)
    Pa_cut = r.lay_off_on_ray(d, Pc_on_p, Xp2, g.midpoint(Pc_cut, s2), lb, hide_ray=True, hide_dir_pt=False, ray_already_exists=False)
    Pa_cut = r.find_actual_dot(d, Pa_cut, radius=24)
    d.construct_segment(Pa_cut, Xp2); d.style(color="purple", pattern="solid", weight="medium")  # a!
    la = 2 * lp - ls

    # Construct triangle ABC by SSS (c, a, b) in clear lower-right canvas!
    A = (1400, 1280)
    d.add_point(A, "A"); d.add_point((1820, 1280))
    B = r.lay_off_on_ray(d, A, (1820, 1280), g.midpoint(o_c, Xc_s), lc, label="B", hide_ray=True, hide_dir_pt=True, ray_already_exists=False)
    d.construct_circle_by_radius(A, g.midpoint(Pc_cut, s2)); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_circle_by_radius(B, g.midpoint(Pa_cut, Xp2)); d.style(color="sky", pattern="solid", weight="thin")
    ca, cb = g.Circle(A, lb), g.Circle(B, la)
    c_pts = g.circle_circle_intersect(ca, cb)
    C = c_pts[0] if c_pts[0][1] < c_pts[1][1] else c_pts[1]
    d.construct_intersection(g.pick_safe_click_on_circle(ca, [A, B, c_pts[0], c_pts[1]], bounds=BOUNDS),
                             g.pick_safe_click_on_circle(cb, [A, B, c_pts[0], c_pts[1]], bounds=BOUNDS))
    d.label_point(C, "C")
    d.select_objects(g.pick_safe_click_on_circle(ca, [A, B, c_pts[0], c_pts[1]], bounds=BOUNDS),
                     g.pick_safe_click_on_circle(cb, [A, B, c_pts[0], c_pts[1]], bounds=BOUNDS))
    d.hide_selected()
    for U, V in [(A, B), (B, C), (C, A)]:
        d.construct_segment(U, V); d.style(color="blue", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s174_ex10.png")
    d.drag_vertex(s2, [(925, 185), (875, 185), (900, 185)], step_dur=0.55)
    d.finish_problem("sketches/ch03/s174_ex10_b_plus_c_rc_hc.gsp")


def build_s174_11(d: GSPDriver) -> None:
    """§174 Ex. 11: Construct triangle ABC given in position vertex A and touchpoints Xb, Xc of BC with (Ib), (Ic)."""
    d.begin_problem("videos/ch03_s174_ex11_given_A_Xb_Xc.mp4")
    # Exact formula proved: A' = mid(Xb, Xc) = mid(B, C); A'B = A'C = (A'Xb) * k1 / k2
    # where k1 = sqrt((A'Xb)^2 - AA'^2) and k2 = sqrt((A'Xb)^2 - A'D^2)!
    A, Xc, Xb = (940, 560), (540, 980), (1660, 980)  # A'=(1100, 980), s/2 = 560, d0 = 160, m_a = hypot(160, 420)=449.4 < 560!
    d.add_point(A, "A"); d.add_point(Xc, "Xc"); d.add_point(Xb, "Xb")
    d.construct_segment(Xc, Xb); d.style(color="sky", pattern="solid", weight="thin")
    l_bc = g.Line(Xc, Xb)
    Ap = g.midpoint(Xc, Xb); d.construct_midpoint(Ap, "A'")
    d.construct_segment(A, Ap); d.style(color="green", pattern="solid", weight="thin")

    # Drop altitude AD -> gives A'D = d0!
    D = l_bc.project(A)
    d.construct_perp(A, g.lerp(Xc, Ap, 0.5)); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_intersection(g.midpoint(A, D), g.lerp(Xc, D, 0.5), "D")
    d.construct_segment(Ap, D); d.style(color="sky", pattern="solid", weight="thin")

    # Construct segment A'-Xb FIRST, then midpoint M_s directly on ALREADY-SELECTED A'-Xb!
    d.construct_segment(Ap, Xb); d.style(color="sky", pattern="solid", weight="thin")
    M_s = g.midpoint(Ap, Xb)
    d.construct("midpoint")
    d.construct_circle(M_s, Ap); d.style(color="sky", pattern="solid", weight="thin")
    c_ms = g.Circle(M_s, g.dist(M_s, Ap))

    d.construct_circle(Ap, A); d.style(color="sky", pattern="solid", weight="thin")
    c_ma = g.Circle(Ap, g.dist(Ap, A))
    k1_pts = g.circle_circle_intersect(c_ms, c_ma)
    K1 = k1_pts[0] if k1_pts[0][1] < k1_pts[1][1] else k1_pts[1]
    d.construct_intersection(g.pick_safe_click_on_circle(c_ms, [Ap, Xb, M_s, k1_pts[0], k1_pts[1]], bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_ma, [Ap, A, k1_pts[0], k1_pts[1]], bounds=BOUNDS))
    d.label_point(K1, "K1")
    d.select_objects(g.pick_safe_click_on_circle(c_ma, [Ap, A, k1_pts[0], k1_pts[1]], bounds=BOUNDS)); d.hide_selected()
    d.construct_segment(Xb, K1); d.style(color="green", pattern="solid", weight="medium")  # k1!
    lk1 = g.dist(Xb, K1)

    d.construct_circle(Ap, D); d.style(color="sky", pattern="solid", weight="thin")
    c_d0 = g.Circle(Ap, g.dist(Ap, D))
    k2_pts = g.circle_circle_intersect(c_ms, c_d0)
    K2 = k2_pts[0] if k2_pts[0][1] > k2_pts[1][1] else k2_pts[1]
    d.construct_intersection(g.pick_safe_click_on_circle(c_ms, [Ap, Xb, M_s, K1, k2_pts[0], k2_pts[1]], bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_d0, [Ap, D, k2_pts[0], k2_pts[1]], bounds=BOUNDS))
    d.label_point(K2, "K2")
    d.select_objects(g.pick_safe_click_on_circle(c_d0, [Ap, D, k2_pts[0], k2_pts[1]], bounds=BOUNDS),
                     g.pick_safe_click_on_circle(c_ms, [Ap, Xb, M_s, K1, K2], bounds=BOUNDS))
    d.hide_selected()
    d.construct_segment(Xb, K2); d.style(color="purple", pattern="solid", weight="medium")  # k2!
    lk2 = g.dist(Xb, K2)

    # Fourth proportional x = A'B = (A'Xb) * k1 / k2!
    o_x, Xx, lx = _fourth_prop(d, (200, 220), g.midpoint(Xb, K2), lk2, g.midpoint(Xb, K1), lk1, g.lerp(M_s, Xb, 0.5), g.dist(Ap, Xb), dx1=580, dx2=120, dy2=560)

    # Circle(A', x) meets Xc-Xb at B and C!
    d.construct_circle_by_radius(Ap, g.midpoint(o_x, Xx)); d.style(color="purple", pattern="solid", weight="medium")
    c_x = g.Circle(Ap, lx)
    B = (Ap[0] - lx, Ap[1])
    C = (Ap[0] + lx, Ap[1])
    d.construct_intersection(g.pick_safe_click_on_circle(c_x, [Ap, B, C], bounds=BOUNDS), g.lerp(Xc, B, 0.5))
    d.label_point(B, "B"); d.label_point(C, "C")
    for U, V in [(A, B), (B, C), (C, A)]:
        d.construct_segment(U, V); d.style(color="blue", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s174_ex11.png")
    d.drag_vertex(A, [(1020, 540), (860, 600), (940, 560)], step_dur=0.55)
    d.finish_problem("sketches/ch03/s174_ex11_given_A_Xb_Xc.gsp")


def build_s174_12(d: GSPDriver) -> None:
    """§174 Ex. 12: Cevian AXa to excircle touchpoint Xa bisects the perimeter of triangle ABC (Nagel cevian!)."""
    d.begin_problem("videos/ch03_s174_ex12_excircle_touchpoint_bisects_perimeter.mp4")
    A, B, C = (940, 220), (640, 700), (1340, 660)
    d.add_point(A, "A"); d.add_point(B, "B"); d.add_point(C, "C")
    for U, V in [(A, B), (B, C), (C, A)]:
        d.construct_segment(U, V); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_ray(A, B); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_ray(A, C); d.style(color="sky", pattern="solid", weight="thin")

    # Construct excenter Ia = internal bisector(A) n external bisector(B)!
    d.construct_angle_bisector(B, A, C); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_angle_bisector(A, B, C); d.style(color="sky", pattern="solid", weight="thin")
    la = g.angle_bisector(B, A, C)
    lb = g.angle_bisector(A, B, C)
    d.construct_perp(B, g.pick_safe_click_on_line(lb, [A, B, C], bounds=BOUNDS)); d.style(color="sky", pattern="solid", weight="thin")
    ext_b = g.perp_line(B, lb)
    Ia = g.line_line_intersect(la, ext_b)
    d.construct_intersection(g.pick_safe_click_on_line(la, [A, B, C, Ia], bounds=BOUNDS),
                             g.pick_safe_click_on_line(ext_b, [A, B, C, Ia], bounds=BOUNDS), "Ia")

    # Touchpoints Xa on BC, Za on ray AB, Ya on ray AC!
    Xa = g.Line(B, C).project(Ia)
    Za = g.Line(A, B).project(Ia)
    Ya = g.Line(A, C).project(Ia)
    d.construct_perp(Ia, g.midpoint(B, C)); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_intersection(g.midpoint(Ia, Xa), g.lerp(B, C, 0.25), "Xa")
    d.construct_circle(Ia, Xa); d.style(color="purple", pattern="solid", weight="medium")

    d.construct_perp(Ia, g.midpoint(A, B)); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_intersection(g.midpoint(Ia, Za), g.midpoint(B, Za), "Za")
    d.construct_perp(Ia, g.midpoint(A, C)); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_intersection(g.midpoint(Ia, Ya), g.midpoint(C, Ya), "Ya")

    # Bold red perimeter-bisecting cevian AXa (AB + BXa = AZa = AYa = AC + CXa = p!)
    d.construct_segment(A, Xa); d.style(color="red", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s174_ex12.png")
    d.drag_vertex(A, [(1040, 210), (840, 260), (940, 220)], step_dur=0.55)
    d.finish_problem("sketches/ch03/s174_ex12_excircle_touchpoint_bisects_perimeter.gsp")


def build_s174_13(d: GSPDriver) -> None:
    """§174 Ex. 13: Three Soddy circles centered at A, B, C through incircle touchpoints X, Y, Z are mutually tangent."""
    d.begin_problem("videos/ch03_s174_ex13_three_mutually_tangent_vertex_circles.mp4")
    A, B, C = (980, 420), (620, 1020), (1440, 960)
    d.add_point(A, "A"); d.add_point(B, "B"); d.add_point(C, "C")
    for U, V in [(A, B), (B, C), (C, A)]:
        d.construct_segment(U, V); d.style(color="blue", pattern="solid", weight="thick")
    d.invoke_tool("Incircle", A, B, C)
    c_i = g.incircle(A, B, C)
    I = c_i.center
    X, Y, Z = g.Line(B, C).project(I), g.Line(C, A).project(I), g.Line(A, B).project(I)
    for (U, V, ft, lbl) in [(B, C, X, "X"), (C, A, Y, "Y"), (A, B, Z, "Z")]:
        d.construct_perp(I, g.lerp(U, V, 0.2)); d.style(color="sky", pattern="solid", weight="thin")
        d.construct_intersection(g.midpoint(I, ft), g.lerp(U, V, 0.2), lbl)
    d.construct_circle(A, Y); d.style(color="red", pattern="solid", weight="thick")
    d.construct_circle(B, Z); d.style(color="green", pattern="solid", weight="thick")
    d.construct_circle(C, X); d.style(color="purple", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s174_ex13.png")
    d.drag_vertex(A, [(1120, 400), (840, 460), (980, 420)], step_dur=0.55)
    d.finish_problem("sketches/ch03/s174_ex13_three_mutually_tangent_vertex_circles.gsp")


def build_s174_14(d: GSPDriver) -> None:
    """§174 Ex. 14: Parallel through incenter I to BC cuts AB, AC at M, N with MN = BM + CN."""
    d.begin_problem("videos/ch03_s174_ex14_parallel_through_incenter_sum.mp4")
    A, B, C = (940, 290), (540, 1080), (1500, 1040)
    d.add_point(A, "A"); d.add_point(B, "B"); d.add_point(C, "C")
    for U, V in [(A, B), (B, C), (C, A)]:
        d.construct_segment(U, V); d.style(color="blue", pattern="solid", weight="thick")
    d.invoke_tool("Incircle", A, B, C)
    I = g.incircle(A, B, C).center
    d.label_point(I, "I")
    d.construct_segment(B, I); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_segment(C, I); d.style(color="sky", pattern="solid", weight="thin")

    d.construct_parallel(I, g.lerp(B, C, 0.25)); d.style(color="red", pattern="solid", weight="thick")
    l_mn = g.parallel_line(I, g.Line(B, C))
    M = g.line_line_intersect(l_mn, g.Line(A, B))
    N = g.line_line_intersect(l_mn, g.Line(A, C))
    d.construct_intersection(g.midpoint(M, I), g.lerp(A, M, 0.5), "M")
    d.construct_intersection(g.midpoint(N, I), g.lerp(A, N, 0.5), "N")
    # Circles (M, B) and (N, C) BOTH pass right through I -> MI = MB and NI = NC => MN = MB + NC!
    d.construct_circle(M, B); d.style(color="green", pattern="solid", weight="thin")
    d.construct_circle(N, C); d.style(color="purple", pattern="solid", weight="thin")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s174_ex14.png")
    d.drag_vertex(A, [(1100, 280), (780, 340), (940, 290)], step_dur=0.55)
    d.finish_problem("sketches/ch03/s174_ex14_parallel_through_incenter_sum.gsp")


def build_s174_15(d: GSPDriver) -> None:
    """§174 Ex. 15: Tangents to incircle parallel to the sides cut off 3 corner triangles whose perimeters sum to 2p."""
    d.begin_problem("videos/ch03_s174_ex15_parallel_incircle_tangents_perimeters.mp4")
    A, B, C = (960, 270), (540, 1100), (1500, 1060)
    d.add_point(A, "A"); d.add_point(B, "B"); d.add_point(C, "C")
    for U, V in [(A, B), (B, C), (C, A)]:
        d.construct_segment(U, V); d.style(color="blue", pattern="solid", weight="thick")
    d.invoke_tool("Incircle", A, B, C)
    c_i = g.incircle(A, B, C)
    I = c_i.center
    d.label_point(I, "I")

    # For each side, find touchpoint, reflect across I -> opposite tangent point -> parallel tangent cuts off corner triangle!
    for (V, U, W, col) in [(A, B, C, "red"), (B, C, A, "green"), (C, A, B, "purple")]:
        ft = g.Line(U, W).project(I)
        d.construct_perp(I, g.lerp(U, W, 0.25)); d.style(color="sky", pattern="solid", weight="thin")
        d.construct_intersection(g.midpoint(I, ft), g.lerp(U, W, 0.25))
        opp = r.reflect_point_across_point(d, ft, I)
        d.construct_parallel(opp, g.lerp(U, W, 0.25)); d.style(color="sky", pattern="solid", weight="thin")
        pl = g.parallel_line(opp, g.Line(U, W))
        P1 = g.line_line_intersect(pl, g.Line(V, U))
        P2 = g.line_line_intersect(pl, g.Line(V, W))
        d.construct_intersection(g.midpoint(opp, P1), g.lerp(V, P1, 0.5))
        d.construct_intersection(g.midpoint(opp, P2), g.lerp(V, P2, 0.5))
        d.construct_segment(P1, P2); d.style(color=col, pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s174_ex15.png")
    d.drag_vertex(A, [(1120, 270), (800, 330), (960, 270)], step_dur=0.55)
    d.finish_problem("sketches/ch03/s174_ex15_parallel_incircle_tangents_perimeters.gsp")


def build_s174_16(d: GSPDriver) -> None:
    """§174 Ex. 16: Through given point P draw secant forming with given angle A a triangle of given perimeter 2p."""
    d.begin_problem("videos/ch03_s174_ex16_secant_through_P_given_perimeter.mp4")
    p1, p2, p_mid, l2p = r.add_given_segment(d, (210, 210), (1170, 210), labels=("2p1", "2p2"))  # 2p = 960 -> p = 480
    d.construct_midpoint(p_mid)
    d.construct_segment(p1, p_mid); d.style(color="green", pattern="solid", weight="medium")
    hp_mid = g.midpoint(p1, p_mid)
    lp = l2p / 2.0

    # Given angle A (rays A->R1 horizontal, A->R2 up-right) and given point P inside angle A!
    A = (620, 1040)
    R1 = (1560, 1040)
    R2 = (1180, 360)
    P = (820, 920)
    d.add_point(A, "A"); d.add_point(R1); d.add_point(R2); d.add_point(P, "P")
    d.construct_ray(A, R1); d.style(color="black", pattern="solid", weight="medium")
    d.construct_ray(A, R2); d.style(color="black", pattern="solid", weight="medium")
    l1, l2 = g.Line(A, R1), g.Line(A, R2)

    # Lay off AZa = p on ray 1, perp meets angle bisector at Ia -> excircle (Ia, Za) -> tangent from P gives BC!
    d.construct_angle_bisector(R1, A, R2); d.style(color="sky", pattern="solid", weight="thin")
    l_bis = g.angle_bisector(R1, A, R2)
    Za = r.lay_off_on_ray(d, A, R1, hp_mid, lp, label="Za", hide_ray=False, hide_dir_pt=False, ray_already_exists=True)
    d.construct_perp(Za, g.lerp(A, Za, 0.35)); d.style(color="sky", pattern="solid", weight="thin")
    p_za = g.perp_line(Za, l1)
    Ia = g.line_line_intersect(p_za, l_bis)
    d.construct_intersection(g.midpoint(Za, Ia), g.pick_safe_click_on_line(l_bis, [A, P, Ia], bounds=BOUNDS), "Ia")
    d.construct_circle(Ia, Za); d.style(color="purple", pattern="solid", weight="medium")

    # Tangent from P to excircle (Ia, Za) via Tangents (Pt to Circle) -> cuts rays at B, C with perimeter(ABC) = 2p!
    d.invoke_tool("Tangents (Pt to Circle)", Ia, Za, P)
    c_ex = g.Circle(Ia, g.dist(Ia, Za))
    t1, t2 = g.tangent_points_from_point(P, c_ex)
    # Pick tangent whose intersections B, C lie in positive ray directions between A and Za
    def valid_t(Tpt):
        lt = g.Line(P, Tpt)
        b_ = g.line_line_intersect(lt, l1)
        return A[0] < b_[0] < Za[0]
    T = t1 if valid_t(t1) else t2
    l_bc = g.Line(P, T)
    B = g.line_line_intersect(l_bc, l1)
    C = g.line_line_intersect(l_bc, l2)
    avoid = [A, R1, R2, P, Za, Ia, t1, t2, B, C]
    d.construct_intersection(g.pick_safe_click_on_line(l_bc, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_line(l1, avoid, bounds=BOUNDS), "B")
    d.construct_intersection(g.pick_safe_click_on_line(l_bc, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_line(l2, avoid, bounds=BOUNDS), "C")
    for U, V in [(A, B), (B, C), (C, A)]:
        d.construct_segment(U, V); d.style(color="blue", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s174_ex16.png")
    d.drag_vertex(P, [(790, 890), (845, 950), (820, 920)], step_dur=0.55)
    d.finish_problem("sketches/ch03/s174_ex16_secant_through_P_given_perimeter.gsp")


def build_s174_17(d: GSPDriver) -> None:
    """§174 Ex. 17: Prove AZ * BX * CY = r * S (Heron product identity)."""
    d.begin_problem("videos/ch03_s174_ex17_AZ_BX_CY_equals_rS.mp4")
    A, B, C = (940, 290), (540, 1080), (1500, 1040)
    d.add_point(A, "A"); d.add_point(B, "B"); d.add_point(C, "C")
    for U, V in [(A, B), (B, C), (C, A)]:
        d.construct_segment(U, V); d.style(color="blue", pattern="solid", weight="thin")
    d.invoke_tool("Incircle", A, B, C)
    I = g.incircle(A, B, C).center
    d.label_point(I, "I")
    X, Y, Z = g.Line(B, C).project(I), g.Line(C, A).project(I), g.Line(A, B).project(I)
    for (U, V, ft, lbl) in [(B, C, X, "X"), (C, A, Y, "Y"), (A, B, Z, "Z")]:
        d.construct_perp(I, g.lerp(U, V, 0.25)); d.style(color="sky", pattern="solid", weight="thin")
        d.construct_intersection(g.midpoint(I, ft), g.lerp(U, V, 0.25), lbl)
        d.construct_segment(I, ft); d.style(color="green", pattern="solid", weight="medium")
    d.construct_segment(A, Z); d.style(color="red", pattern="solid", weight="thick")
    d.construct_segment(B, X); d.style(color="purple", pattern="solid", weight="thick")
    d.construct_segment(C, Y); d.style(color="green", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s174_ex17.png")
    d.drag_vertex(A, [(1100, 280), (780, 340), (940, 290)], step_dur=0.55)
    d.finish_problem("sketches/ch03/s174_ex17_AZ_BX_CY_equals_rS.gsp")


def build_s174_18(d: GSPDriver) -> None:
    """§174 Ex. 18: Construct triangle ABC given in position Ia, line s of BC, and lengths r, R."""
    d.begin_problem("videos/ch03_s174_ex18_given_Ia_line_BC_r_R.mp4")
    # Drop perp Ia-Xa onto s -> r_a = IaXa = 260; r = 90, R = 260 -> r_a - r = 170 -> half = 85, rho = sqrt(R*(r_a-r)) = 210.2!
    # K = circle(Ia, rho) n parallel(s, depth (r_a-r)/2)! Circle(K, Ia) meets s at B, C!
    # O directly above K at dist R -> circle(O, K) meets line Ia-K at A!!
    r1, r2, r_mid, lr = r.add_given_segment(d, (200, 200), (290, 200), labels=("r1", "r2"))
    R1, R2, R_mid, R = r.add_given_segment(d, (200, 290), (460, 290), labels=("R1", "R2"))

    S1, S2 = (660, 940), (1680, 940)
    Ia = (1280, 1200)  # r_a = 260 below s!
    d.add_point(S1); d.add_point(S2); d.add_point(Ia, "Ia")
    d.construct_line(S1, S2); d.style(color="black", pattern="solid", weight="thin")
    l_s = g.Line(S1, S2)

    # Foot Xa of Ia on s -> r_a = Ia-Xa; subtract r upward from Ia along p_ia -> Pdiff (Xa-Pdiff = r_a - r, SOLE segment on p_ia!)
    Xa = l_s.project(Ia)
    d.construct_perp(Ia, g.lerp(S1, S2, 0.25)); d.style(color="sky", pattern="solid", weight="thin")
    p_ia = g.perp_line(Ia, l_s)
    d.construct_intersection(g.midpoint(Ia, Xa), g.lerp(S1, Xa, 0.5), "Xa")
    lra = g.dist(Ia, Xa)

    Pdiff = (Ia[0], Ia[1] - lr)
    d.construct_circle_by_radius(Ia, r_mid); d.style(color="sky", pattern="solid", weight="thin")
    c_r = g.Circle(Ia, lr)
    d.construct_intersection(g.pick_safe_click_on_line(p_ia, [Ia, Xa, Pdiff], bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_r, [Ia, Xa, Pdiff], bounds=BOUNDS))
    d.select_objects(g.pick_safe_click_on_circle(c_r, [Ia, Xa, Pdiff], bounds=BOUNDS)); d.hide_selected()
    d.construct_segment(Xa, Pdiff); d.style(color="green", pattern="solid", weight="medium")  # r_a - r!
    M_half = g.midpoint(Xa, Pdiff)
    d.construct("midpoint")  # Xa-Pdiff is ALREADY selected!

    # Mean proportional rho = sqrt(R * (r_a - r))!
    p_mp, G_rho, l_rho = _mean_prop(d, (200, 560), R_mid, R, g.lerp(Xa, M_half, 0.5), lra - lr)
    rho_mid = g.midpoint(p_mp, G_rho)

    # Parallel to s through M_half meets circle(Ia, rho) at K (left of Ia)!
    d.construct_parallel(M_half, g.lerp(S1, Xa, 0.5)); d.style(color="sky", pattern="solid", weight="thin")
    par_k = g.parallel_line(M_half, l_s)
    d.construct_circle_by_radius(Ia, rho_mid); d.style(color="sky", pattern="solid", weight="thin")
    c_rho = g.Circle(Ia, l_rho)
    k_pts = g.line_circle_intersect(par_k, c_rho)
    K = k_pts[0] if k_pts[0][0] < k_pts[1][0] else k_pts[1]
    d.construct_intersection(g.pick_safe_click_on_line(par_k, [M_half, k_pts[0], k_pts[1]], bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_rho, [Ia, Xa, k_pts[0], k_pts[1]], bounds=BOUNDS))
    d.label_point(K, "K")
    d.select_objects(g.pick_safe_click_on_circle(c_rho, [Ia, Xa, k_pts[0], k_pts[1]], bounds=BOUNDS)); d.hide_selected()

    # Circle(K, Ia) meets line s at B and C!
    d.construct_circle(K, Ia); d.style(color="green", pattern="solid", weight="medium")
    c_k = g.Circle(K, g.dist(K, Ia))
    bc = g.line_circle_intersect(l_s, c_k)
    B = bc[0] if bc[0][0] < bc[1][0] else bc[1]
    C = bc[1] if B == bc[0] else bc[0]
    d.construct_intersection(g.pick_safe_click_on_line(l_s, [S1, S2, Xa, B, C], bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_k, [K, Ia, B, C], bounds=BOUNDS))
    d.label_point(B, "B"); d.label_point(C, "C")

    # Circumcenter O directly above K at dist R -> circle(O, K) meets line Ia-K at A!
    d.construct_perp(K, g.lerp(S1, B, 0.5)); d.style(color="sky", pattern="solid", weight="thin")
    p_k = g.perp_line(K, l_s)
    O = (K[0], K[1] - R)
    d.construct_circle_by_radius(K, R_mid); d.style(color="sky", pattern="solid", weight="thin")
    c_kr = g.Circle(K, R)
    d.construct_intersection(g.pick_safe_click_on_line(p_k, [K, O], bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_kr, [K, O], bounds=BOUNDS))
    d.label_point(O, "O")
    d.select_objects(g.pick_safe_click_on_circle(c_kr, [K, O], bounds=BOUNDS)); d.hide_selected()
    d.construct_circle(O, K); d.style(color="purple", pattern="solid", weight="medium")
    c_o = g.Circle(O, R)

    d.construct_line(Ia, K); d.style(color="sky", pattern="solid", weight="thin")
    l_iak = g.Line(Ia, K)
    a_pts = g.line_circle_intersect(l_iak, c_o)
    A = a_pts[0] if a_pts[0][1] < a_pts[1][1] else a_pts[1]
    d.construct_intersection(g.pick_safe_click_on_line(l_iak, [Ia, K, A], bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_o, [O, K, B, C, A], bounds=BOUNDS))
    d.label_point(A, "A")
    for U, V in [(A, B), (B, C), (C, A)]:
        d.construct_segment(U, V); d.style(color="blue", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s174_ex18.png")
    d.drag_vertex(Ia, [(1310, 1215), (1250, 1185), (1280, 1200)], step_dur=0.55)
    d.finish_problem("sketches/ch03/s174_ex18_given_Ia_line_BC_r_R.gsp")


def build_s174_19(d: GSPDriver) -> None:
    """§174 Ex. 19: Right triangle ABC: (a) b+c-a = 2r; (b) altitude h_a = r + r1 + r2 (sum of 3 inradii)."""
    d.begin_problem("videos/ch03_s174_ex19_right_triangle_three_inradii.mp4")
    B, C = (540, 1020), (1500, 1020)
    d.add_point(B, "B"); d.add_point(C, "C")
    d.construct_segment(B, C); d.style(color="blue", pattern="solid", weight="thick")
    M = g.midpoint(B, C); d.construct_midpoint(M)
    d.construct_circle(M, B); d.style(color="sky", pattern="solid", weight="thin")
    c_bc = g.Circle(M, g.dist(M, B))
    A = c_bc.point_at_angle(-122.0)
    d.add_point(A, "A")
    d.construct_segment(A, B); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_segment(A, C); d.style(color="blue", pattern="solid", weight="thick")

    # Altitude AD -> invoke Incircle tool on ABC, ABD, ACD!
    D = g.Line(B, C).project(A)
    d.construct_perp(A, g.lerp(B, C, 0.7)); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_intersection(g.midpoint(A, D), g.lerp(B, D, 0.5), "D")
    d.construct_segment(A, D); d.style(color="red", pattern="solid", weight="thick")

    d.invoke_tool("Incircle", A, B, C)
    d.invoke_tool("Incircle", A, B, D)
    d.invoke_tool("Incircle", A, C, D)

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s174_ex19.png")
    d.drag_vertex(A, [c_bc.point_at_angle(-62.0), c_bc.point_at_angle(-142.0), A], step_dur=0.6)
    d.finish_problem("sketches/ch03/s174_ex19_right_triangle_three_inradii.gsp")


def build_s174_20(d: GSPDriver) -> None:
    """§174 Ex. 20: Area of right triangle ABC equals BX * CX (segments of hypotenuse by incircle touchpoint X)."""
    d.begin_problem("videos/ch03_s174_ex20_right_triangle_area_BX_CX.mp4")
    B, C = (540, 1020), (1500, 1020)
    d.add_point(B, "B"); d.add_point(C, "C")
    d.construct_segment(B, C); d.style(color="blue", pattern="solid", weight="thin")
    M = g.midpoint(B, C); d.construct_midpoint(M)
    d.construct_circle(M, B); d.style(color="sky", pattern="solid", weight="thin")
    c_bc = g.Circle(M, g.dist(M, B))
    A = c_bc.point_at_angle(-124.0)
    d.add_point(A, "A")
    d.construct_segment(A, B); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_segment(A, C); d.style(color="blue", pattern="solid", weight="thick")

    d.invoke_tool("Incircle", A, B, C)
    I = g.incircle(A, B, C).center
    d.label_point(I, "I")
    X, Y, Z = g.Line(B, C).project(I), g.Line(C, A).project(I), g.Line(A, B).project(I)
    for (U, V, ft, lbl) in [(B, C, X, "X"), (C, A, Y, "Y"), (A, B, Z, "Z")]:
        d.construct_perp(I, g.lerp(U, V, 0.2)); d.style(color="sky", pattern="solid", weight="thin")
        d.construct_intersection(g.midpoint(I, ft), g.lerp(U, V, 0.2), lbl)
        d.construct_segment(I, ft); d.style(color="purple", pattern="solid", weight="medium")
    d.construct_segment(B, X); d.style(color="green", pattern="solid", weight="thick")
    d.construct_segment(X, C); d.style(color="red", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s174_ex20.png")
    d.drag_vertex(A, [c_bc.point_at_angle(-62.0), c_bc.point_at_angle(-142.0), A], step_dur=0.6)
    d.finish_problem("sketches/ch03/s174_ex20_right_triangle_area_BX_CX.gsp")


ALL_BUILDERS = {
    "s155_01": build_s155_01,
    "s155_02": build_s155_02,
    "s155_03": build_s155_03,
    "s155_04": build_s155_04,
    "s155_05": build_s155_05,
    "s174_01": build_s174_01,
    "s174_02": build_s174_02,
    "s174_03": build_s174_03,
    "s174_04": build_s174_04,
    "s174_05": build_s174_05,
    "s174_06": build_s174_06,
    "s174_07": build_s174_07,
    "s174_08": build_s174_08,
    "s174_09": build_s174_09,
    "s174_10": build_s174_10,
    "s174_11": build_s174_11,
    "s174_12": build_s174_12,
    "s174_13": build_s174_13,
    "s174_14": build_s174_14,
    "s174_15": build_s174_15,
    "s174_16": build_s174_16,
    "s174_17": build_s174_17,
    "s174_18": build_s174_18,
    "s174_19": build_s174_19,
    "s174_20": build_s174_20,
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

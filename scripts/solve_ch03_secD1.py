#!/usr/bin/env python3
"""
Chapter III — Section D Part 1: Tritangent Circles
  a. Bisectors §115 (p. 73, Ex. 1–4)
  b. Tritangent Centers §130 (p. 78, Ex. 1–7)
  c. Tritangent Radii §151 (p. 85, Ex. 1–13)
24 dynamic Euclidean constructions built live in Geometer's Sketchpad 5.11.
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
    dx1: float = 460.0, dx2: float = 150.0, dy2: float = 340.0,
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
    X = r.find_actual_dot(d, X, radius=24)
    lx = g.dist(origin, X)
    ray1_click = g.pick_safe_click_on_ray(origin, X1, avoid, bounds=BOUNDS)
    d.select_objects(X2, ray2_click, ray1_click, par_click, g.midpoint(A, C), A, B, C)
    d.hide_selected()
    d.construct_segment(origin, X); d.style(color="green", pattern="solid", weight="medium")
    return (origin, X, lx)


def _triangle_from_a_ha_halfdiff(
    d: GSPDriver,
    B: g.Pt,
    a_mid: g.Pt, la: float,
    ha_mid: g.Pt, lha: float,
    k_mid: g.Pt, lk: float,
    k_above: bool = False,
) -> tuple[g.Pt, g.Pt]:
    """
    Place chord BC = a horizontally at B, lay off K on perp bisector at distance lk
    (below A' if k_above=False [for (r_a - r)/2], above A' if k_above=True [for (r_b + r_c)/2]),
    invoke Circumcircle(B, K, C), and intersect with parallel to BC at height h_a -> vertex A!
    """
    Bdir = (B[0] + la + 180.0, B[1])
    d.add_point(B, "B"); d.add_point(Bdir)
    d.construct_ray(B, Bdir); d.style(color="sky", pattern="solid", weight="thin")
    C = r.lay_off_on_ray(d, B, Bdir, a_mid, la, label="C", hide_ray=True, hide_dir_pt=True, ray_already_exists=True)
    d.construct_segment(B, C); d.style(color="blue", pattern="solid", weight="thick")

    Ap = g.midpoint(B, C); d.construct_midpoint(Ap, "A'")
    d.construct_perp(Ap, g.lerp(B, C, 0.25)); d.style(color="sky", pattern="solid", weight="thin")
    pb = g.perp_line(Ap, g.Line(B, C))

    K = (Ap[0], Ap[1] - lk) if k_above else (Ap[0], Ap[1] + lk)
    f_b_k = d.vnc.get_frame() if hasattr(d.vnc, "get_frame") else None
    d.construct_circle_by_radius(Ap, k_mid); d.style(color="sky", pattern="solid", weight="thin")
    c_k = g.Circle(Ap, lk)
    ck_click = r.pick_clean_click_on_circle(d, c_k, [Ap, B, C, K], f_before=f_b_k)
    d.construct_intersection(
        g.pick_safe_click_on_line(pb, [Ap, B, C, K], bounds=BOUNDS),
        ck_click,
    )
    K = r.find_actual_dot(d, K, radius=24)
    d.label_point(K, "K'" if k_above else "K")
    d.select_objects(ck_click); d.hide_selected()

    # Exact circumcircle via Custom Tool Circumcircle(B, K, C)!
    d.invoke_tool("Circumcircle", B, K, C)
    c_o = g.circumcircle(B, K, C)

    # Parallel to BC at height h_a above A' meets circumcircle at A!
    Hpt = (Ap[0], Ap[1] - lha)
    f_b_h = d.vnc.get_frame() if hasattr(d.vnc, "get_frame") else None
    d.construct_circle_by_radius(Ap, ha_mid); d.style(color="sky", pattern="solid", weight="thin")
    c_h = g.Circle(Ap, lha)
    ch_click = r.pick_clean_click_on_circle(d, c_h, [Ap, B, C, K, Hpt], f_before=f_b_h)
    d.construct_intersection(
        g.pick_safe_click_on_line(pb, [Ap, K, c_o.center, Hpt], bounds=BOUNDS),
        ch_click,
    )
    Hpt = r.find_actual_dot(d, Hpt, radius=24)
    d.select_objects(ch_click); d.hide_selected()

    d.construct_parallel(Hpt, g.lerp(B, Ap, 0.5)); d.style(color="green", pattern="solid", weight="medium")
    l_par = g.parallel_line(Hpt, g.Line(B, C))
    a_pts = g.line_circle_intersect(l_par, c_o)
    A = a_pts[0] if a_pts[0][0] < a_pts[1][0] else a_pts[1]
    par_click = (Hpt[0] - 260.0, Hpt[1])
    d.construct_intersection(
        par_click,
        g.pick_safe_click_on_circle(c_o, [c_o.center, B, C, K, a_pts[0], a_pts[1]], bounds=BOUNDS),
    )
    A = r.find_actual_dot(d, A, radius=28)
    d.label_point(A, "A")
    d.construct_segment(A, B); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_segment(A, C); d.style(color="blue", pattern="solid", weight="thick")
    return A, C


def _sum_and_diff_segments(
    d: GSPDriver, origin: g.Pt,
    seg1: g.Pt, l1: float,
    seg2: g.Pt, l2: float,
    need_sum: bool = False,
) -> tuple[g.Pt, g.Pt, g.Pt, g.Pt, g.Pt, g.Pt]:
    """
    On horizontal ray from origin, lay off l1 (P1) and either:
      - need_sum=False (default): l2 from origin -> P2, and draw ONLY segment(P2, P1) = l1 - l2 (zero overlap!)
      - need_sum=True: l2 from P1 -> P_sum on fresh ray, and draw ONLY segment(origin, P_sum) = l1 + l2 (zero overlap!)
    Returns (origin, P2, P1, P_sum, diff_mid, sum_mid).
    """
    Xdir = (origin[0] + l1 + l2 + 120.0, origin[1])
    d.add_point(origin); d.add_point(Xdir)
    P1 = r.lay_off_on_ray(d, origin, Xdir, seg1, l1, hide_ray=True, hide_dir_pt=False, ray_already_exists=False)
    P1 = r.find_actual_dot(d, P1, radius=24)
    P2 = (origin[0] + l2, origin[1])
    P_sum = (P1[0] + l2, P1[1])
    if need_sum:
        P_sum = r.lay_off_on_ray(d, P1, Xdir, seg2, l2, hide_ray=True, hide_dir_pt=True, ray_already_exists=False)
        P_sum = r.find_actual_dot(d, P_sum, radius=24)
        d.construct_segment(origin, P_sum); d.style(color="green", pattern="solid", weight="medium")
    else:
        P2 = r.lay_off_on_ray(d, origin, Xdir, seg2, l2, hide_ray=True, hide_dir_pt=True, ray_already_exists=False)
        P2 = r.find_actual_dot(d, P2, radius=24)
        d.construct_segment(P2, P1); d.style(color="purple", pattern="solid", weight="medium")
    return origin, P2, P1, P_sum, g.midpoint(P2, P1), g.lerp(origin, P_sum, 0.85)


# ============================================================================
# §115 (p. 73, Exercises 1–4 — Bisectors)
# ============================================================================

def build_s115_01(d: GSPDriver) -> None:
    """§115 Ex. 1: Projections of fixed vertex A onto bisectors of B, C trace a straight line (midline || l)."""
    d.begin_problem("videos/ch03_s115_ex01_bisector_projections_locus_line.mp4")
    A = (960, 320)
    L1, L2 = (300, 1060), (1740, 1060)
    d.add_point(A, "A"); d.add_point(L1); d.add_point(L2)
    d.construct_line(L1, L2); d.style(color="black", pattern="solid", weight="thick")
    B, C = (640, 1060), (1380, 1060)
    d.add_point(B, "B"); d.add_point(C, "C")
    d.construct_segment(A, B); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_segment(A, C); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_segment(B, C); d.style(color="blue", pattern="solid", weight="thick")

    # Internal bisectors of B and C -> drop perpendiculars from A -> feet P, Q!
    d.construct_angle_bisector(A, B, C); d.style(color="green", pattern="solid", weight="medium")
    d.construct_angle_bisector(A, C, B); d.style(color="green", pattern="solid", weight="medium")
    lb = g.angle_bisector(A, B, C)
    lc = g.angle_bisector(A, C, B)
    P = lb.project(A)
    Q = lc.project(A)
    d.construct_perp(A, g.pick_safe_click_on_line(lb, [A, B, C, P], bounds=BOUNDS)); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_intersection(g.midpoint(A, P), g.pick_safe_click_on_line(lb, [A, B, C, P], bounds=BOUNDS), "P")
    d.construct_perp(A, g.pick_safe_click_on_line(lc, [A, B, C, Q], bounds=BOUNDS)); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_intersection(g.midpoint(A, Q), g.pick_safe_click_on_line(lc, [A, B, C, Q], bounds=BOUNDS), "Q")

    # Line PQ is ALWAYS the fixed horizontal midline halfway between A and line l!
    d.construct_line(P, Q); d.style(color="red", pattern="solid", weight="thick")
    d.select_objects(P, B)
    d.construct("locus")
    d.style(color="red", pattern="solid", weight="medium")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s115_ex01.png")
    d.drag_vertex(B, [(440, 1060), (880, 1060), (640, 1060)], step_dur=0.6)
    d.finish_problem("sketches/ch03/s115_ex01_bisector_projections_locus_line.gsp")


def build_s115_02(d: GSPDriver) -> None:
    """§115 Ex. 2: Feet P, Q of perps from B, C onto bisector AU and midpoint A' of BC form isosceles triangle A'PQ."""
    d.begin_problem("videos/ch03_s115_ex02_isosceles_triangle_bisector_feet.mp4")
    A, B, C = (880, 290), (540, 980), (1460, 1040)
    d.add_point(A, "A"); d.add_point(B, "B"); d.add_point(C, "C")
    for U, V in [(A, B), (B, C), (C, A)]:
        d.construct_segment(U, V); d.style(color="blue", pattern="solid", weight="thick")
    Ap = g.midpoint(B, C); d.construct_midpoint(Ap, "A'")
    d.construct_angle_bisector(B, A, C); d.style(color="green", pattern="solid", weight="medium")
    la = g.angle_bisector(B, A, C)
    P = la.project(B)
    Q = la.project(C)
    d.construct_perp(B, g.pick_safe_click_on_line(la, [A, B, C, P, Q], bounds=BOUNDS)); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_intersection(g.midpoint(B, P), g.pick_safe_click_on_line(la, [A, B, C, P, Q], bounds=BOUNDS), "P")
    d.construct_perp(C, g.pick_safe_click_on_line(la, [A, B, C, P, Q], bounds=BOUNDS)); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_intersection(g.midpoint(C, Q), g.pick_safe_click_on_line(la, [A, B, C, P, Q], bounds=BOUNDS), "Q")

    for U, V in [(Ap, P), (Ap, Q), (P, Q)]:
        d.construct_segment(U, V); d.style(color="red", pattern="solid", weight="thick")
    d.construct_circle(Ap, P); d.style(color="purple", pattern="solid", weight="thin")  # passes through Q!

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s115_ex02.png")
    d.drag_vertex(A, [(1060, 270), (740, 340), (880, 290)], step_dur=0.55)
    d.finish_problem("sketches/ch03/s115_ex02_isosceles_triangle_bisector_feet.gsp")


def build_s115_03(d: GSPDriver) -> None:
    """§115 Ex. 3: Line VW joining feet of internal bisectors BV, CW parallel to BC implies isosceles."""
    d.begin_problem("videos/ch03_s115_ex03_bisector_feet_parallel_isosceles.mp4")
    B, C = (600, 1080), (1440, 1080)
    d.add_point(B, "B"); d.add_point(C, "C")
    d.construct_segment(B, C); d.style(color="blue", pattern="solid", weight="thick")
    Ap = g.midpoint(B, C); d.construct_midpoint(Ap)
    d.construct_perp(Ap, g.lerp(B, C, 0.25)); d.style(color="sky", pattern="solid", weight="thin")
    A = (1020, 320)
    d.add_point(A, "A")
    d.construct_segment(A, B); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_segment(A, C); d.style(color="blue", pattern="solid", weight="thick")

    d.construct_angle_bisector(A, B, C); d.style(color="green", pattern="solid", weight="medium")
    d.construct_angle_bisector(A, C, B); d.style(color="green", pattern="solid", weight="medium")
    lb = g.angle_bisector(A, B, C)
    lc = g.angle_bisector(A, C, B)
    V = g.line_line_intersect(lb, g.Line(A, C))
    W = g.line_line_intersect(lc, g.Line(A, B))
    d.construct_intersection(g.midpoint(B, V), g.midpoint(A, C), "V")
    d.construct_intersection(g.midpoint(C, W), g.midpoint(A, B), "W")
    d.construct_segment(V, W); d.style(color="red", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s115_ex03.png")
    d.drag_vertex(A, [(1020, 230), (1020, 560), (1020, 320)], step_dur=0.55)
    d.finish_problem("sketches/ch03/s115_ex03_bisector_feet_parallel_isosceles.gsp")


def build_s115_04(d: GSPDriver) -> None:
    """§115 Ex. 4: Sum of reciprocals of internal bisectors > sum of reciprocals of sides."""
    d.begin_problem("videos/ch03_s115_ex04_bisector_reciprocals_inequality.mp4")
    A, B, C = (940, 290), (540, 1080), (1500, 1040)
    d.add_point(A, "A"); d.add_point(B, "B"); d.add_point(C, "C")
    for U, V in [(A, B), (B, C), (C, A)]:
        d.construct_segment(U, V); d.style(color="blue", pattern="solid", weight="thick")
    # Invoke Incircle tool + draw all 3 bisectors AU, BV, CW!
    d.invoke_tool("Incircle", A, B, C)
    c_in = g.incircle(A, B, C)
    I = c_in.center
    for (V, P, Q, lbl) in [(A, B, C, "U"), (B, C, A, "V"), (C, A, B, "W")]:
        d.construct_line(V, I); d.style(color="green", pattern="solid", weight="medium")
        ft = g.line_line_intersect(g.Line(V, I), g.Line(P, Q))
        d.construct_intersection(g.midpoint(I, ft), g.lerp(P, Q, 0.25), lbl)
    # Parallel through U to AC meets AB at P -> AP = PU = bc/(b+c), so AU < AP + PU = 2bc/(b+c)!
    U = g.line_line_intersect(g.Line(A, I), g.Line(B, C))
    d.construct_parallel(U, g.lerp(A, C, 0.25)); d.style(color="red", pattern="solid", weight="medium")
    P = g.line_line_intersect(g.parallel_line(U, g.Line(A, C)), g.Line(A, B))
    d.construct_intersection(g.midpoint(U, P), g.lerp(A, B, 0.25), "P")
    d.construct_segment(A, P); d.style(color="red", pattern="solid", weight="thick")
    d.construct_segment(P, U); d.style(color="red", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s115_ex04.png")
    d.drag_vertex(A, [(1120, 280), (780, 350), (940, 290)], step_dur=0.55)
    d.finish_problem("sketches/ch03/s115_ex04_bisector_reciprocals_inequality.gsp")


# ============================================================================
# §130 (p. 78, Exercises 1–7 — Tritangent Centers)
# ============================================================================

def build_s130_01(d: GSPDriver) -> None:
    """§130 Ex. 1: External bisector of A is parallel to line LM joining internal bisector circumcircle traces."""
    d.begin_problem("videos/ch03_s130_ex01_ext_bisector_parallel_LM.mp4")
    A, B, C = (900, 440), (700, 960), (1300, 940)
    d.add_point(A, "A"); d.add_point(B, "B"); d.add_point(C, "C")
    for U, V in [(A, B), (B, C), (C, A)]:
        d.construct_segment(U, V); d.style(color="blue", pattern="solid", weight="thick")
    d.invoke_tool("Circumcircle", A, B, C)
    c_o = g.circumcircle(A, B, C)

    # Internal bisectors of B and C meet circumcircle at L, M; external bisector of A is parallel to LM!
    d.construct_angle_bisector(A, B, C); d.style(color="green", pattern="solid", weight="thin")
    d.construct_angle_bisector(A, C, B); d.style(color="green", pattern="solid", weight="thin")
    lb, lc = g.angle_bisector(A, B, C), g.angle_bisector(A, C, B)
    l_pts = g.line_circle_intersect(lb, c_o)
    L = l_pts[0] if g.dist(l_pts[0], B) > g.dist(l_pts[1], B) else l_pts[1]
    m_pts = g.line_circle_intersect(lc, c_o)
    M = m_pts[0] if g.dist(m_pts[0], C) > g.dist(m_pts[1], C) else m_pts[1]
    avoid = [A, B, C, c_o.center, L, M]
    d.construct_intersection(g.pick_safe_click_on_line(lb, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_o, avoid, bounds=BOUNDS))
    d.label_point(L, "L")
    d.construct_intersection(g.pick_safe_click_on_line(lc, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_o, avoid, bounds=BOUNDS))
    d.label_point(M, "M")
    d.construct_line(L, M); d.style(color="red", pattern="solid", weight="thick")

    # Internal & external bisector of A
    d.construct_angle_bisector(B, A, C); d.style(color="green", pattern="solid", weight="thin")
    la = g.angle_bisector(B, A, C)
    d.construct_perp(A, g.pick_safe_click_on_line(la, [A, B, C, c_o.center, L, M], bounds=BOUNDS))
    d.style(color="red", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s130_ex01.png")
    d.drag_vertex(A, [(1060, 420), (780, 480), (900, 440)], step_dur=0.55)
    d.finish_problem("sketches/ch03/s130_ex01_ext_bisector_parallel_LM.gsp")


def build_s130_02(d: GSPDriver) -> None:
    """§130 Ex. 2: Construct triangle ABC given points K', L', M' where external bisectors meet circumcircle."""
    d.begin_problem("videos/ch03_s130_ex02_given_ext_bisector_arc_midpoints.mp4")
    # Given K', L', M' -> circumcircle (O) -> parallel through K' to L'M' meets (O) at A, etc.!
    Kp, Lp, Mp = (980, 380), (660, 960), (1380, 920)
    d.add_point(Kp, "K'"); d.add_point(Lp, "L'"); d.add_point(Mp, "M'")
    d.invoke_tool("Circumcircle", Kp, Lp, Mp)
    c_o = g.circumcircle(Kp, Lp, Mp)
    for U, V in [(Kp, Lp), (Lp, Mp), (Mp, Kp)]:
        d.construct_segment(U, V); d.style(color="sky", pattern="solid", weight="thin")

    # Parallel through K' to L'M' meets (O) at A; through L' to M'K' at B; through M' to K'L' at C!
    verts = []
    for (P, U, V, lbl) in [(Kp, Lp, Mp, "A"), (Lp, Mp, Kp, "B"), (Mp, Kp, Lp, "C")]:
        d.construct_parallel(P, g.midpoint(U, V)); d.style(color="green", pattern="solid", weight="medium")
        pl = g.parallel_line(P, g.Line(U, V))
        pts = g.line_circle_intersect(pl, c_o)
        X = pts[0] if g.dist(pts[0], P) > g.dist(pts[1], P) else pts[1]
        avoid = [Kp, Lp, Mp, c_o.center, X] + verts
        d.construct_intersection(g.pick_safe_click_on_line(pl, avoid, bounds=BOUNDS),
                                 g.pick_safe_click_on_circle(c_o, avoid, bounds=BOUNDS))
        d.label_point(X, lbl)
        verts.append(X)
    A, B, C = verts
    for U, V in [(A, B), (B, C), (C, A)]:
        d.construct_segment(U, V); d.style(color="blue", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s130_ex02.png")
    d.drag_vertex(Kp, [(1120, 380), (860, 410), (980, 380)], step_dur=0.55)
    d.finish_problem("sketches/ch03/s130_ex02_given_ext_bisector_arc_midpoints.gsp")


def build_s130_03(d: GSPDriver) -> None:
    """§130 Ex. 3: Construct triangle ABC given in position the three excenters Ia, Ib, Ic."""
    d.begin_problem("videos/ch03_s130_ex03_given_Ia_Ib_Ic.mp4")
    # Acute triangle Ia Ib Ic -> ABC is literally its orthic triangle! Invoke Orthocenter tool!
    Ia, Ib, Ic = (1020, 1140), (1480, 420), (540, 480)
    d.add_point(Ia, "Ia"); d.add_point(Ib, "Ib"); d.add_point(Ic, "Ic")
    for U, V in [(Ia, Ib), (Ib, Ic), (Ic, Ia)]:
        d.construct_segment(U, V); d.style(color="purple", pattern="solid", weight="medium")
    d.invoke_tool("Orthocenter", Ia, Ib, Ic)
    A = g.Line(Ib, Ic).project(Ia)
    B = g.Line(Ic, Ia).project(Ib)
    C = g.Line(Ia, Ib).project(Ic)
    I = g.orthocenter(Ia, Ib, Ic)
    d.label_point(A, "A"); d.label_point(B, "B"); d.label_point(C, "C"); d.label_point(I, "I")
    for U, V in [(A, B), (B, C), (C, A)]:
        d.construct_segment(U, V); d.style(color="blue", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s130_ex03.png")
    d.drag_vertex(Ia, [(1160, 1140), (880, 1120), (1020, 1140)], step_dur=0.55)
    d.finish_problem("sketches/ch03/s130_ex03_given_Ia_Ib_Ic.gsp")


def build_s130_04(d: GSPDriver) -> None:
    """§130 Ex. 4: Construct triangle ABC given in position I, Ib, Ic."""
    d.begin_problem("videos/ch03_s130_ex04_given_I_Ib_Ic.mp4")
    # I is orthocenter of Ia Ib Ic -> A = foot(I on IbIc), B = foot(Ib on IIc), C = foot(Ic on IIb)!
    I, Ib, Ic = (1000, 780), (1460, 420), (560, 480)
    d.add_point(I, "I"); d.add_point(Ib, "Ib"); d.add_point(Ic, "Ic")
    d.construct_line(Ib, Ic); d.style(color="purple", pattern="solid", weight="thin")
    d.construct_line(I, Ic); d.style(color="purple", pattern="solid", weight="thin")
    d.construct_line(I, Ib); d.style(color="purple", pattern="solid", weight="thin")

    A = g.Line(Ib, Ic).project(I)
    B = g.Line(I, Ic).project(Ib)
    C = g.Line(I, Ib).project(Ic)
    d.construct_perp(I, g.midpoint(Ib, Ic)); d.style(color="green", pattern="solid", weight="medium")
    d.construct_intersection(g.midpoint(I, A), g.lerp(Ib, Ic, 0.25), "A")
    d.construct_perp(Ib, g.midpoint(I, Ic)); d.style(color="green", pattern="solid", weight="medium")
    d.construct_intersection(g.midpoint(Ib, B), g.lerp(I, Ic, 0.25), "B")
    d.construct_perp(Ic, g.midpoint(I, Ib)); d.style(color="green", pattern="solid", weight="medium")
    d.construct_intersection(g.midpoint(Ic, C), g.lerp(I, Ib, 0.25), "C")

    for U, V in [(A, B), (B, C), (C, A)]:
        d.construct_segment(U, V); d.style(color="blue", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s130_ex04.png")
    d.drag_vertex(I, [(1080, 820), (920, 740), (1000, 780)], step_dur=0.55)
    d.finish_problem("sketches/ch03/s130_ex04_given_I_Ib_Ic.gsp")


def build_s130_05(d: GSPDriver) -> None:
    """§130 Ex. 5: Construct triangle ABC given in position O, I, Ia."""
    d.begin_problem("videos/ch03_s130_ex05_given_O_I_Ia.mp4")
    # K = mid(I, Ia) lies on circumcircle (O, K); circle(K, I) meets (O, K) at B, C; line IIa meets (O, K) at A!
    O, I, Ia = (1020, 680), (960, 760), (1080, 1220)
    d.add_point(O, "O"); d.add_point(I, "I"); d.add_point(Ia, "Ia")
    d.construct_segment(I, Ia); d.style(color="green", pattern="solid", weight="medium")
    K = g.midpoint(I, Ia); d.construct_midpoint(K, "K")

    d.construct_circle(O, K); d.style(color="purple", pattern="solid", weight="medium")
    d.construct_circle(K, I); d.style(color="green", pattern="solid", weight="medium")
    c_o = g.Circle(O, g.dist(O, K))
    c_k = g.Circle(K, g.dist(K, I))
    bc = g.circle_circle_intersect(c_o, c_k)
    B = bc[0] if bc[0][0] < bc[1][0] else bc[1]
    C = bc[1] if B == bc[0] else bc[0]
    d.construct_intersection(g.pick_safe_click_on_circle(c_o, [O, I, Ia, K, B, C], bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_k, [O, I, Ia, K, B, C], bounds=BOUNDS))
    d.label_point(B, "B"); d.label_point(C, "C")

    d.construct_line(I, Ia); d.style(color="sky", pattern="solid", weight="thin")
    l_ia = g.Line(I, Ia)
    a_pts = g.line_circle_intersect(l_ia, c_o)
    A = a_pts[0] if a_pts[0][1] < a_pts[1][1] else a_pts[1]
    d.construct_intersection(g.pick_safe_click_on_line(l_ia, [O, I, Ia, K, A], bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_o, [O, I, Ia, K, B, C, A], bounds=BOUNDS))
    d.label_point(A, "A")

    for U, V in [(A, B), (B, C), (C, A)]:
        d.construct_segment(U, V); d.style(color="blue", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s130_ex05.png")
    d.drag_vertex(Ia, [(1150, 1210), (1010, 1210), (1080, 1220)], step_dur=0.55)
    d.finish_problem("sketches/ch03/s130_ex05_given_O_I_Ia.gsp")


def build_s130_06(d: GSPDriver) -> None:
    """§130 Ex. 6: Construct triangle ABC given a, t'_a, b - c (twin of §129)."""
    d.begin_problem("videos/ch03_s130_ex06_a_tprime_b_minus_c.mp4")
    # Divide AU' = t'_a internally at Ic and externally at Ib in ratio (b-c) : a!
    # Choose a = 320, b-c = 160 (ratio 1:2!), t'_a = 360 -> AIc = 120, IcU' = 240; AIb = 360 (Ib = reflect(U', A)!!), IbIc = 480, radius = 240!
    # Wait: let's keep it general with draggable segments a=320, d=160, t'_a=360!
    # Check: K' = mid(Ib, Ic), radius Rk = 240, K'U' = 480! Any chord of length a=320 in circle(K', 240) has dist from K' = sqrt(240^2 - 160^2) = 178.9 < 480 -> tangent from U' to (K', 178.9) gives exact chord BC = a!!
    a1, a2, a_mid, la = r.add_given_segment(d, (210, 210), (530, 210), labels=("a1", "a2"))       # a = 320
    d1, d2, d_mid, ld = r.add_given_segment(d, (210, 275), (370, 275), labels=("d1", "d2"))       # b-c = 160
    t1, t2, t_mid, ltp = r.add_given_segment(d, (210, 340), (570, 340), labels=("t'1", "t'2"))    # t'_a = 360

    # Place AU' = t'_a slanted slightly up-right from U' = (640, 1020) toward A = (980, 900)
    Up = (640, 1020)
    Udir = (1600, 680)
    d.add_point(Up, "U'"); d.add_point(Udir)
    d.construct_ray(Up, Udir); d.style(color="sky", pattern="solid", weight="thin")
    A = r.lay_off_on_ray(d, Up, Udir, t_mid, ltp, label="A", hide_ray=False, hide_dir_pt=False, ray_already_exists=True)
    l_au = g.Line(Up, Udir)

    # Divide segment A-U' internally (Ic) and externally (Ib) in ratio d : a via parallel segments d at A and ±a at U'!
    d.construct_perp(A, g.midpoint(Up, A)); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_perp(Up, g.midpoint(Up, A)); d.style(color="sky", pattern="solid", weight="thin")
    pa = g.perp_line(A, l_au)
    pu = g.perp_line(Up, l_au)
    # Point Ad at dist d above A; points Uu (above) and Ud (below) at dist a from U'!
    nx, ny = pa.direction()
    if ny > 0:
        nx, ny = -nx, -ny
    Ad = (A[0] + nx * ld, A[1] + ny * ld)
    d.construct_circle_by_radius(A, d_mid); d.style(color="sky", pattern="solid", weight="thin")
    c_d = g.Circle(A, ld)
    d.construct_intersection(g.pick_safe_click_on_line(pa, [A, Up, Ad], bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_d, [A, Up, Ad], bounds=BOUNDS))
    d.select_objects(g.pick_safe_click_on_circle(c_d, [A, Up, Ad], bounds=BOUNDS)); d.hide_selected()

    Uu = (Up[0] + nx * la, Up[1] + ny * la)
    Ud = (Up[0] - nx * la, Up[1] - ny * la)
    d.construct_circle_by_radius(Up, a_mid); d.style(color="sky", pattern="solid", weight="thin")
    c_a = g.Circle(Up, la)
    d.construct_intersection(g.pick_safe_click_on_line(pu, [A, Up, Uu, Ud], bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_a, [A, Up, Uu, Ud], bounds=BOUNDS))
    d.select_objects(g.pick_safe_click_on_circle(c_a, [A, Up, Uu, Ud], bounds=BOUNDS)); d.hide_selected()

    # Line Ad-Ud meets AU' at Ic; line Ad-Uu meets AU' at Ib!
    d.construct_line(Ad, Ud); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_line(Ad, Uu); d.style(color="sky", pattern="solid", weight="thin")
    Ic = g.line_line_intersect(g.Line(Ad, Ud), l_au)
    Ib = g.line_line_intersect(g.Line(Ad, Uu), l_au)
    d.construct_intersection(g.midpoint(Ad, Ic), g.midpoint(Up, Ic), "Ic")
    d.construct_intersection(g.midpoint(Ad, Ib), g.pick_safe_click_on_line(l_au, [Up, A, Ic, Ib, Udir], bounds=BOUNDS), "Ib")

    # Circle on diameter Ib-Ic (center K') passes through B, C!
    d.construct_segment(Ib, Ic); d.style(color="sky", pattern="solid", weight="thin")
    Kp = g.midpoint(Ib, Ic); d.construct_midpoint(Kp, "K'")
    d.construct_circle(Kp, Ib); d.style(color="purple", pattern="solid", weight="medium")
    c_k = g.Circle(Kp, g.dist(Kp, Ib))

    # Auxiliary chord of length a in circle (K', Ib) starting at Ib -> midpoint M0 gives distance rho from K'!
    d.construct_circle_by_radius(Ib, a_mid); d.style(color="sky", pattern="solid", weight="thin")
    c_ch = g.Circle(Ib, la)
    q_pts = g.circle_circle_intersect(c_k, c_ch)
    Q0 = q_pts[0] if q_pts[0][1] < q_pts[1][1] else q_pts[1]
    d.construct_intersection(g.pick_safe_click_on_circle(c_k, [Kp, Ib, Ic, q_pts[0], q_pts[1]], bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_ch, [Kp, Ib, Ic, q_pts[0], q_pts[1]], bounds=BOUNDS))
    d.select_objects(g.pick_safe_click_on_circle(c_ch, [Kp, Ib, Ic, q_pts[0], q_pts[1]], bounds=BOUNDS)); d.hide_selected()
    d.construct_segment(Ib, Q0); d.style(color="sky", pattern="solid", weight="thin")
    M0 = g.midpoint(Ib, Q0); d.construct_midpoint(M0)

    # Tangent from U' to circle(K', M0) via our Tangents (Pt to Circle) Custom Tool -> meets circle(K', Ib) at B and C!
    d.invoke_tool("Tangents (Pt to Circle)", Kp, M0, Up)
    c_env = g.Circle(Kp, g.dist(Kp, M0))
    t_pts = g.tangent_points_from_point(Up, c_env)
    T = t_pts[0] if t_pts[0][1] > t_pts[1][1] else t_pts[1]  # lower tangent so BC is below A!
    l_bc = g.Line(Up, T)
    bc = g.line_circle_intersect(l_bc, c_k)
    B = bc[0] if bc[0][0] < bc[1][0] else bc[1]
    C = bc[1] if B == bc[0] else bc[0]
    avoid = [Kp, Ib, Ic, Up, A, M0, T, B, C]
    d.construct_intersection(g.pick_safe_click_on_line(l_bc, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_k, avoid, bounds=BOUNDS))
    d.label_point(B, "B"); d.label_point(C, "C")
    for U, V in [(A, B), (B, C), (C, A)]:
        d.construct_segment(U, V); d.style(color="blue", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s130_ex06.png")
    d.drag_vertex(d2, [(395, 275), (340, 275), (370, 275)], step_dur=0.55)
    d.finish_problem("sketches/ch03/s130_ex06_a_tprime_b_minus_c.gsp")


def build_s130_07(d: GSPDriver) -> None:
    """§130 Ex. 7: Construct triangle ABC given b, c, AI (via §127: AI * AI_a = b * c!)."""
    d.begin_problem("videos/ch03_s130_ex07_b_c_AI.mp4")
    # b = 460, c = 360, AI = 240 -> AI_a = 460*360/240 = 690! Circle on diameter I-Ia meets (A, c) at B and (A, b) at C!
    b1, b2, b_mid, lb = r.add_given_segment(d, (210, 210), (670, 210), labels=("b1", "b2"))
    c1, c2, c_mid, lc = r.add_given_segment(d, (210, 275), (570, 275), labels=("c1", "c2"))
    i1, i2, i_mid, lai = r.add_given_segment(d, (210, 340), (450, 340), labels=("AI1", "AI2"))

    # Fourth proportional AI_a = (b * c) / AI
    o_ia, Xia, laia = _fourth_prop(d, (210, 470), i_mid, lai, b_mid, lb, c_mid, lc, dx1=500, dx2=140, dy2=680)
    aia_mid = g.midpoint(o_ia, Xia)

    # Vertical ray downward from A = (1180, 290): lay off I at AI and Ia at AI_a!
    A = (1180, 290)
    Adir = (1180, 1220)
    d.add_point(A, "A"); d.add_point(Adir)
    d.construct_ray(A, Adir); d.style(color="sky", pattern="solid", weight="thin")
    I = r.lay_off_on_ray(d, A, Adir, i_mid, lai, label="I", hide_ray=False, hide_dir_pt=False, ray_already_exists=True)
    Ia = r.lay_off_on_ray(d, A, Adir, aia_mid, laia, label="Ia", hide_ray=True, hide_dir_pt=True, ray_already_exists=True)
    d.construct_segment(I, Ia); d.style(color="green", pattern="solid", weight="medium")

    # Circle on diameter I-Ia (center K) meets circle(A, c) on left at B, and circle(A, b) on right at C!
    K = g.midpoint(I, Ia); d.construct_midpoint(K, "K")
    d.construct_circle(K, I); d.style(color="purple", pattern="solid", weight="medium")
    c_k = g.Circle(K, g.dist(K, I))

    d.construct_circle_by_radius(A, c_mid); d.style(color="sky", pattern="solid", weight="thin")
    c_c = g.Circle(A, lc)
    b_pts = g.circle_circle_intersect(c_k, c_c)
    B = b_pts[0] if b_pts[0][0] < b_pts[1][0] else b_pts[1]
    d.construct_intersection(g.pick_safe_click_on_circle(c_k, [K, I, Ia, b_pts[0], b_pts[1]], bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_c, [A, I, b_pts[0], b_pts[1]], bounds=BOUNDS))
    d.label_point(B, "B")
    d.select_objects(g.pick_safe_click_on_circle(c_c, [A, I, b_pts[0], b_pts[1]], bounds=BOUNDS)); d.hide_selected()

    d.construct_circle_by_radius(A, b_mid); d.style(color="sky", pattern="solid", weight="thin")
    c_b = g.Circle(A, lb)
    c_pts = g.circle_circle_intersect(c_k, c_b)
    C = c_pts[0] if c_pts[0][0] > c_pts[1][0] else c_pts[1]
    d.construct_intersection(g.pick_safe_click_on_circle(c_k, [K, I, Ia, B, c_pts[0], c_pts[1]], bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_b, [A, I, B, c_pts[0], c_pts[1]], bounds=BOUNDS))
    d.label_point(C, "C")
    d.select_objects(g.pick_safe_click_on_circle(c_b, [A, I, B, c_pts[0], c_pts[1]], bounds=BOUNDS)); d.hide_selected()

    for U, V in [(A, B), (B, C), (C, A)]:
        d.construct_segment(U, V); d.style(color="blue", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s130_ex07.png")
    d.drag_vertex(i2, [(475, 340), (425, 340), (450, 340)], step_dur=0.55)
    d.finish_problem("sketches/ch03/s130_ex07_b_c_AI.gsp")


# ============================================================================
# §151 (p. 85, Exercises 1–13 — Tritangent Radii)
# ============================================================================

def build_s151_01(d: GSPDriver) -> None:
    """§151 Ex. 1: Construct triangle ABC given a, perimeter 2p, and area S (via s = sqrt(2S))."""
    d.begin_problem("videos/ch03_s151_ex01_a_2p_S.mp4")
    # Healthy well-separated triangle: a = 360, 2p = 1160 (p = 580), k = sqrt(2S) = 300
    # -> h_a = 250.0, 2r = 155.2 (r = 77.6), h_a - 2r = 94.8, r_a = 204.6, half_k = 63.5, h_top = 510 >> 250!
    a1, a2, a_mid, la = r.add_given_segment(d, (200, 200), (560, 200), labels=("a1", "a2"))
    p1, p2, p_mid, l2p = r.add_given_segment(d, (200, 260), (1360, 260), labels=("2p1", "2p2"))
    k1, k2, k_mid, lk = r.add_given_segment(d, (200, 320), (500, 320), labels=("k1", "k2"))

    # Semi-perimeter p = (2p)/2 = 580 (keeps all fourth-proportional circles well inside canvas!)
    d.construct_midpoint(p_mid)
    d.select_objects(g.lerp(p_mid, p2, 0.5)); d.hide_selected()
    d.construct_segment(p1, p_mid); d.style(color="green", pattern="solid", weight="medium")
    lp_half = l2p / 2.0
    hp_mid = g.midpoint(p1, p_mid)

    # h_a = k^2 / a; 2r = k^2 / p (placed at (740, 460) — completely disjoint from o_h at y=420!)
    o_h, Xh, lha = _fourth_prop(d, (200, 420), a_mid, la, k_mid, lk, k_mid, lk, dx1=400, dx2=80, dy2=350)
    o_2r, X2r, l2r = _fourth_prop(d, (740, 460), hp_mid, lp_half, k_mid, lk, k_mid, lk, dx1=620, dx2=80, dy2=350)
    ha_mid, r2_mid = g.midpoint(o_h, Xh), g.midpoint(o_2r, X2r)
    Mr = g.midpoint(o_2r, X2r)
    d.construct_midpoint(r2_mid)
    d.construct_segment(o_2r, Mr); d.style(color="purple", pattern="solid", weight="medium")
    lr = l2r / 2.0
    r_mid = g.midpoint(o_2r, Mr)
    r2_click = g.lerp(Mr, X2r, 0.5)  # strictly outside o_2r-Mr -> always clicks full 2r segment!

    # Construct h_a - 2r on a ray -> r_a = r * h_a / (h_a - 2r) -> (r_a - r) / 2!
    S0 = (200, 820)
    Sdir = (760, 820)
    d.add_point(S0); d.add_point(Sdir)
    d.construct_ray(S0, Sdir); d.style(color="sky", pattern="solid", weight="thin")
    Pr2 = r.lay_off_on_ray(d, S0, Sdir, r2_click, l2r, hide_ray=False, hide_dir_pt=False, ray_already_exists=True)
    Pr2 = r.find_actual_dot(d, Pr2, radius=24)
    Pha = r.lay_off_on_ray(d, S0, Sdir, ha_mid, lha, hide_ray=True, hide_dir_pt=True, ray_already_exists=True)
    Pha = r.find_actual_dot(d, Pha, radius=24)
    d.construct_segment(Pr2, Pha); d.style(color="sky", pattern="solid", weight="thin")
    o_ra, Xra, lra = _fourth_prop(d, (200, 920), g.midpoint(Pr2, Pha), lha - l2r, r_mid, lr, ha_mid, lha, dx1=340, dx2=90, dy2=340)
    ra_mid = g.midpoint(o_ra, Xra)

    # (r_a - r)/2
    _, P_r, P_ra, _, diff_mid, _ = _sum_and_diff_segments(d, (620, 920), ra_mid, lra, r_mid, lr)
    d.construct_midpoint(diff_mid)
    d.select_objects(g.lerp(diff_mid, P_ra, 0.5)); d.hide_selected()
    d.construct_segment(P_r, diff_mid); d.style(color="purple", pattern="solid", weight="medium")
    half_k = (lra - lr) / 2.0

    _triangle_from_a_ha_halfdiff(d, (1180, 1020), a_mid, la, ha_mid, lha, g.midpoint(P_r, diff_mid), half_k, k_above=False)

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s151_ex01.png")
    d.drag_vertex(k2, [(515, 320), (482, 320), (500, 320)], step_dur=0.55)
    d.finish_problem("sketches/ch03/s151_ex01_a_2p_S.gsp")


def build_s151_02(d: GSPDriver) -> None:
    """§151 Ex. 2: Construct triangle ABC given R, r, r_a."""
    d.begin_problem("videos/ch03_s151_ex02_R_r_ra.mp4")
    # R = 270, r = 85, r_a = 305 -> r_a - r = 220 -> (r_a - r)/2 = 110, h_a = 2*85*305/220 = 235.7!
    R1, R2, R_mid, R = r.add_given_segment(d, (210, 200), (480, 200), labels=("R1", "R2"))
    r1, r2, r_mid, lr = r.add_given_segment(d, (210, 275), (295, 275), labels=("r1", "r2"))
    ra1, ra2, ra_mid, lra = r.add_given_segment(d, (210, 350), (515, 350), labels=("ra1", "ra2"))

    # Construct r_a - r cleanly at (210, 440), and 2r directly via reflecting r1 across r2 (zero overlap!)
    o_s, Pr, Pra, _, diff_mid, _ = _sum_and_diff_segments(d, (210, 440), ra_mid, lra, r_mid, lr)
    d.construct_midpoint(diff_mid)
    half_k = (lra - lr) / 2.0
    r2_ext = r.reflect_point_across_point(d, r1, r2)
    d.construct_segment(r1, r2_ext); d.style(color="sky", pattern="solid", weight="thin")
    o_h, Xh, lha = _fourth_prop(d, (210, 560), g.lerp(diff_mid, Pra, 0.5), lra - lr, g.lerp(r2, r2_ext, 0.5), 2 * lr, ra_mid, lra, dx1=360, dx2=120, dy2=340)
    ha_mid = g.midpoint(o_h, Xh)
    # Hide Pr-Pra before drawing clean half-diff Pr-diff_mid!
    d.select_objects(g.lerp(diff_mid, Pra, 0.5)); d.hide_selected()
    d.construct_segment(Pr, diff_mid); d.style(color="purple", pattern="solid", weight="medium")
    hk_mid = g.midpoint(Pr, diff_mid)

    # Circumcircle (O, R), vertical diameter K'K, lay off KA' = (r_a-r)/2 upward from K -> chord BC -> parallel at h_a -> A!
    O = (1220, 760)
    d.add_point(O, "O")
    d.construct_circle_by_radius(O, R_mid); d.style(color="purple", pattern="solid", weight="medium")
    c_o = g.Circle(O, R)
    K = (O[0], O[1] + R)
    d.add_point(K, "K")
    d.construct_line(K, O); d.style(color="sky", pattern="solid", weight="thin")
    l_ko = g.Line(K, O)

    Ap = (K[0], K[1] - half_k)
    d.construct_circle_by_radius(K, hk_mid); d.style(color="sky", pattern="solid", weight="thin")
    c_k = g.Circle(K, half_k)
    d.construct_intersection(g.pick_safe_click_on_line(l_ko, [O, K, Ap], bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_k, [O, K, Ap], bounds=BOUNDS))
    d.label_point(Ap, "A'")
    d.select_objects(g.pick_safe_click_on_circle(c_k, [O, K, Ap], bounds=BOUNDS)); d.hide_selected()

    d.construct_perp(Ap, g.midpoint(O, Ap)); d.style(color="sky", pattern="solid", weight="thin")
    l_bc = g.perp_line(Ap, l_ko)
    bc = g.line_circle_intersect(l_bc, c_o)
    B = bc[0] if bc[0][0] < bc[1][0] else bc[1]
    C = bc[1] if B == bc[0] else bc[0]
    d.construct_intersection(g.pick_safe_click_on_line(l_bc, [O, K, Ap, B, C], bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_o, [O, K, Ap, B, C], bounds=BOUNDS))
    d.label_point(B, "B"); d.label_point(C, "C")

    Hpt = (Ap[0], Ap[1] - lha)
    d.construct_circle_by_radius(Ap, ha_mid); d.style(color="sky", pattern="solid", weight="thin")
    c_h = g.Circle(Ap, lha)
    d.construct_intersection(g.pick_safe_click_on_line(l_ko, [O, K, Ap, Hpt], bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_h, [O, K, Ap, B, C, Hpt], bounds=BOUNDS))
    d.select_objects(g.pick_safe_click_on_circle(c_h, [O, K, Ap, B, C, Hpt], bounds=BOUNDS)); d.hide_selected()

    d.construct_parallel(Hpt, g.midpoint(B, Ap)); d.style(color="green", pattern="solid", weight="medium")
    l_par = g.parallel_line(Hpt, l_bc)
    a_pts = g.line_circle_intersect(l_par, c_o)
    A = a_pts[0] if a_pts[0][0] < a_pts[1][0] else a_pts[1]
    d.construct_intersection(g.pick_safe_click_on_line(l_par, [Hpt, a_pts[0], a_pts[1]], bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_o, [O, K, B, C, a_pts[0], a_pts[1]], bounds=BOUNDS))
    d.label_point(A, "A")
    for U, V in [(A, B), (B, C), (C, A)]:
        d.construct_segment(U, V); d.style(color="blue", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s151_ex02.png")
    d.drag_vertex(ra2, [(540, 340), (475, 340), (510, 340)], step_dur=0.55)
    d.finish_problem("sketches/ch03/s151_ex02_R_r_ra.gsp")


def build_s151_03(d: GSPDriver) -> None:
    """§151 Ex. 3: Construct triangle ABC given a, R, r_a."""
    d.begin_problem("videos/ch03_s151_ex03_a_R_ra.mp4")
    # a = 380, R = 270 -> A'K = 270 - sqrt(270^2 - 190^2) = 78.2 -> r_a - r = 156.4;
    # r_a = 275 -> r = 118.6 (40px away from A'K = 78.2!), h_a = 118.6*275/78.2 = 417 < h_max = 461.8!
    a1, a2, a_mid, la = r.add_given_segment(d, (210, 200), (590, 200), labels=("a1", "a2"))
    R1, R2, R_mid, R = r.add_given_segment(d, (210, 275), (480, 275), labels=("R1", "R2"))
    ra1, ra2, ra_mid, lra = r.add_given_segment(d, (210, 350), (485, 350), labels=("ra1", "ra2"))

    O = (1220, 760)
    d.add_point(O, "O")
    d.construct_circle_by_radius(O, R_mid); d.style(color="purple", pattern="solid", weight="medium")
    c_o = g.Circle(O, R)
    B = c_o.point_at_angle(142.0)
    d.add_point(B, "B")
    d.construct_circle_by_radius(B, a_mid); d.style(color="sky", pattern="solid", weight="thin")
    c_a = g.Circle(B, la)
    c_pts = g.circle_circle_intersect(c_o, c_a)
    C = c_pts[0] if c_pts[0][1] > c_pts[1][1] else c_pts[1]
    d.construct_intersection(g.pick_safe_click_on_circle(c_o, [O, B, c_pts[0], c_pts[1]], bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_a, [O, B, c_pts[0], c_pts[1]], bounds=BOUNDS))
    d.label_point(C, "C")
    d.select_objects(g.pick_safe_click_on_circle(c_a, [O, B, c_pts[0], c_pts[1]], bounds=BOUNDS)); d.hide_selected()
    d.construct_segment(B, C); d.style(color="blue", pattern="solid", weight="thick")

    # Minor arc midpoint K: hide line O-A' BEFORE drawing segment A'-K so ak_mid has ZERO collinear line overlap!
    Ap = g.midpoint(B, C); d.construct_midpoint(Ap, "A'")
    d.construct_line(O, Ap); d.style(color="sky", pattern="solid", weight="thin")
    l_oa = g.Line(O, Ap)
    k_pts = g.line_circle_intersect(l_oa, c_o)
    K = k_pts[0] if k_pts[0][1] > k_pts[1][1] else k_pts[1]
    loa_click = g.pick_safe_click_on_line(l_oa, [O, Ap, k_pts[0], k_pts[1]], bounds=BOUNDS)
    d.construct_intersection(loa_click,
                             g.pick_safe_click_on_circle(c_o, [O, B, C, k_pts[0], k_pts[1]], bounds=BOUNDS))
    K = r.find_actual_dot(d, K, radius=24)
    d.label_point(K, "K")
    d.select_objects(loa_click); d.hide_selected()
    d.construct_segment(Ap, K); d.style(color="purple", pattern="solid", weight="medium")
    lak = g.dist(Ap, K)
    ak_mid = g.midpoint(Ap, K)

    # Subtract 2*A'K from r_a on ray from S0=(210, 470) -> r!
    S0 = (210, 470)
    Sdir = (720, 470)
    d.add_point(S0); d.add_point(Sdir)
    d.construct_ray(S0, Sdir); d.style(color="sky", pattern="solid", weight="thin")
    P1 = r.lay_off_on_ray(d, S0, Sdir, ak_mid, lak, hide_ray=False, hide_dir_pt=False, ray_already_exists=True)
    P1 = r.find_actual_dot(d, P1, radius=24)
    P2 = r.reflect_point_across_point(d, S0, P1)
    Pra = r.lay_off_on_ray(d, S0, Sdir, ra_mid, lra, hide_ray=True, hide_dir_pt=True, ray_already_exists=True)
    Pra = r.find_actual_dot(d, Pra, radius=24)
    d.construct_segment(P2, Pra); d.style(color="green", pattern="solid", weight="medium")  # r!
    lr = lra - 2 * lak

    # h_a = (r * r_a) / A'K!
    o_h, Xh, lha = _fourth_prop(d, (210, 580), ak_mid, lak, g.midpoint(P2, Pra), lr, ra_mid, lra, dx1=360, dx2=120, dy2=360)
    ha_mid = g.midpoint(o_h, Xh)

    # Lay off h_a from A' toward O along fresh ray A'->O -> parallel to BC meets (O, R) at A!
    Hpt = r.lay_off_on_ray(d, Ap, O, ha_mid, lha, hide_ray=False, hide_dir_pt=False, ray_already_exists=False)
    Hpt = r.find_actual_dot(d, Hpt, radius=24)

    d.construct_parallel(Hpt, g.lerp(B, Ap, 0.5)); d.style(color="green", pattern="solid", weight="medium")
    l_par = g.parallel_line(Hpt, g.Line(B, C))
    a_pts = g.line_circle_intersect(l_par, c_o)
    A = a_pts[0] if a_pts[0][0] < a_pts[1][0] else a_pts[1]
    par_click = (Hpt[0] - 260.0, Hpt[1])
    d.construct_intersection(par_click,
                             g.pick_safe_click_on_circle(c_o, [O, B, C, K, a_pts[0], a_pts[1]], bounds=BOUNDS))
    A = r.find_actual_dot(d, A, radius=28)
    d.label_point(A, "A")
    d.construct_segment(A, B); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_segment(A, C); d.style(color="blue", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s151_ex03.png")
    d.drag_vertex(ra2, [(500, 350), (465, 350), (485, 350)], step_dur=0.55)
    d.finish_problem("sketches/ch03/s151_ex03_a_R_ra.gsp")


def _build_from_ha_BminusC_r_ra(
    d: GSPDriver,
    D: g.Pt,
    ha_mid: g.Pt, lha: float,
    r_mid: g.Pt, lr: float,
    ra_mid: g.Pt, lra: float,
    vD: g.Pt, ag1: g.Pt, ag2: g.Pt,
) -> None:
    """Common 4-step engine for §151 Ex. 4, 5, 9: A at height h_a, bisector at (B-C)/2, parallels at +r & -r_a -> I, Ia -> circle(I,Ia) n BC -> B, C!"""
    d.construct_angle_bisector(ag1, vD, ag2); d.style(color="sky", pattern="solid", weight="thin")
    bx, by = g.Line(vD, g.midpoint(ag1, ag2)).direction()
    Ub = (vD[0] + bx * 140.0, vD[1] + by * 140.0)
    d.add_point(Ub)

    Ddir = (D[0] + 540.0, D[1])
    d.add_point(D, "D"); d.add_point(Ddir)
    d.construct_line(D, Ddir); d.style(color="sky", pattern="solid", weight="thin")
    l_bc = g.Line(D, Ddir)
    d.construct_perp(D, g.midpoint(D, Ddir)); d.style(color="sky", pattern="solid", weight="thin")
    l_ad = g.perp_line(D, l_bc)

    # Vertex A at height h_a above D
    A = (D[0], D[1] - lha)
    d.construct_circle_by_radius(D, ha_mid); d.style(color="sky", pattern="solid", weight="thin")
    c_h = g.Circle(D, lha)
    d.construct_intersection(g.pick_safe_click_on_line(l_ad, [D, Ddir, A], bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_h, [D, Ddir, A], bounds=BOUNDS))
    d.label_point(A, "A")
    d.select_objects(g.pick_safe_click_on_circle(c_h, [D, Ddir, A], bounds=BOUNDS)); d.hide_selected()

    # Bisector line l_au at angle (B-C)/2 to the right of A->D (l_ad already exists!)
    l_au = r.copy_angle_to_ray(d, vD, ag1, Ub, A, D, same_orientation=True, ray_dst_exists=True)
    d.style(color="green", pattern="solid", weight="medium")

    # Parallel at height +r above D meets l_au at I; parallel at depth -r_a below D meets l_au at Ia!
    Pr = (D[0], D[1] - lr)
    d.construct_circle_by_radius(D, r_mid); d.style(color="sky", pattern="solid", weight="thin")
    c_r = g.Circle(D, lr)
    d.construct_intersection(g.pick_safe_click_on_line(l_ad, [D, A, Pr], bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_r, [D, Ddir, Pr], bounds=BOUNDS))
    d.select_objects(g.pick_safe_click_on_circle(c_r, [D, Ddir, Pr], bounds=BOUNDS)); d.hide_selected()
    d.construct_parallel(Pr, g.midpoint(D, Ddir)); d.style(color="sky", pattern="solid", weight="thin")
    p_r = g.parallel_line(Pr, l_bc)
    I = g.line_line_intersect(p_r, l_au)
    d.construct_intersection(g.pick_safe_click_on_line(p_r, [Pr, I], bounds=BOUNDS),
                             g.pick_safe_click_on_line(l_au, [A, I], bounds=BOUNDS), "I")

    Pra = (D[0], D[1] + lra)
    d.construct_circle_by_radius(D, ra_mid); d.style(color="sky", pattern="solid", weight="thin")
    c_ra = g.Circle(D, lra)
    d.construct_intersection(g.pick_safe_click_on_line(l_ad, [D, A, Pr, Pra], bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_ra, [D, Ddir, Pra], bounds=BOUNDS))
    d.select_objects(g.pick_safe_click_on_circle(c_ra, [D, Ddir, Pra], bounds=BOUNDS)); d.hide_selected()
    d.construct_parallel(Pra, g.midpoint(D, Ddir)); d.style(color="sky", pattern="solid", weight="thin")
    p_ra = g.parallel_line(Pra, l_bc)
    Ia = g.line_line_intersect(p_ra, l_au)
    d.construct_intersection(g.pick_safe_click_on_line(p_ra, [Pra, Ia], bounds=BOUNDS),
                             g.pick_safe_click_on_line(l_au, [A, I, Ia], bounds=BOUNDS), "Ia")

    # Circle on diameter I-Ia meets line BC at B and C!
    d.construct_segment(I, Ia); d.style(color="green", pattern="solid", weight="thin")
    K = g.midpoint(I, Ia); d.construct_midpoint(K, "K")
    d.construct_circle(K, I); d.style(color="purple", pattern="solid", weight="medium")
    c_k = g.Circle(K, g.dist(K, I))
    bc = g.line_circle_intersect(l_bc, c_k)
    B = bc[0] if bc[0][0] < bc[1][0] else bc[1]
    C = bc[1] if B == bc[0] else bc[0]
    d.construct_intersection(g.pick_safe_click_on_line(l_bc, [D, Ddir, B, C], bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_k, [K, I, Ia, B, C], bounds=BOUNDS))
    d.label_point(B, "B"); d.label_point(C, "C")
    for U, V in [(A, B), (B, C), (C, A)]:
        d.construct_segment(U, V); d.style(color="blue", pattern="solid", weight="thick")


def build_s151_04(d: GSPDriver) -> None:
    """§151 Ex. 4: Construct triangle ABC given h_a, B - C, r."""
    d.begin_problem("videos/ch03_s151_ex04_ha_B_minus_C_r.mp4")
    # h_a = 320, r = 100 -> r_a = 100*320/(320-200) = 266.7!
    h1, h2, h_mid, lh = r.add_given_segment(d, (210, 210), (530, 210), labels=("h1", "h2"))
    r1, r2, r_mid, lr = r.add_given_segment(d, (210, 275), (310, 275), labels=("r1", "r2"))
    vD, ag1, ag2 = r.add_given_angle(d, (230, 480), len_ray=165.0, deg1=0.0, deg2=-48.0, label="d0")

    # h_a - 2r -> r_a = r * h_a / (h_a - 2r)
    S0 = (210, 580)
    Sdir = (640, 580)
    d.add_point(S0); d.add_point(Sdir)
    d.construct_ray(S0, Sdir); d.style(color="sky", pattern="solid", weight="thin")
    P1 = r.lay_off_on_ray(d, S0, Sdir, r_mid, lr, hide_ray=False, hide_dir_pt=False, ray_already_exists=True)
    P1 = r.find_actual_dot(d, P1, radius=24)
    P2 = r.reflect_point_across_point(d, S0, P1)
    Ph = r.lay_off_on_ray(d, S0, Sdir, h_mid, lh, hide_ray=True, hide_dir_pt=True, ray_already_exists=True)
    Ph = r.find_actual_dot(d, Ph, radius=24)
    d.construct_segment(P2, Ph); d.style(color="sky", pattern="solid", weight="thin")
    o_ra, Xra, lra = _fourth_prop(d, (210, 680), g.midpoint(P2, Ph), lh - 2 * lr, r_mid, lr, h_mid, lh, dx1=360, dx2=120, dy2=360)

    _build_from_ha_BminusC_r_ra(d, (1120, 820), h_mid, lh, r_mid, lr, g.midpoint(o_ra, Xra), lra, vD, ag1, ag2)

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s151_ex04.png")
    d.drag_vertex(r2, [(325, 275), (295, 275), (310, 275)], step_dur=0.55)
    d.finish_problem("sketches/ch03/s151_ex04_ha_B_minus_C_r.gsp")


def build_s151_05(d: GSPDriver) -> None:
    """§151 Ex. 5: Construct triangle ABC given h_a, B - C, r_a."""
    d.begin_problem("videos/ch03_s151_ex05_ha_B_minus_C_ra.mp4")
    # h_a = 320, r_a = 270 -> r = h_a * r_a / (h_a + 2*r_a) = 320*270/860 = 100.5!
    h1, h2, h_mid, lh = r.add_given_segment(d, (210, 210), (530, 210), labels=("h1", "h2"))
    ra1, ra2, ra_mid, lra = r.add_given_segment(d, (210, 275), (480, 275), labels=("ra1", "ra2"))
    vD, ag1, ag2 = r.add_given_angle(d, (230, 480), len_ray=165.0, deg1=0.0, deg2=-48.0, label="d0")

    # h_a + 2*r_a on fresh rays -> r = h_a * r_a / (h_a + 2*r_a)
    S0 = (210, 580)
    Sdir = (1140, 580)
    d.add_point(S0); d.add_point(Sdir)
    Ph = r.lay_off_on_ray(d, S0, Sdir, h_mid, lh, hide_ray=True, hide_dir_pt=False, ray_already_exists=False)
    Ph = r.find_actual_dot(d, Ph, radius=24)
    P1 = r.lay_off_on_ray(d, Ph, Sdir, ra_mid, lra, hide_ray=True, hide_dir_pt=True, ray_already_exists=False)
    P1 = r.find_actual_dot(d, P1, radius=24)
    P2 = r.reflect_point_across_point(d, Ph, P1)
    d.construct_segment(S0, P2); d.style(color="sky", pattern="solid", weight="thin")
    o_r, Xr, lr = _fourth_prop(d, (210, 680), g.lerp(P1, P2, 0.5), lh + 2 * lra, h_mid, lh, ra_mid, lra, dx1=900, dx2=120, dy2=320)

    _build_from_ha_BminusC_r_ra(d, (1120, 820), h_mid, lh, g.midpoint(o_r, Xr), lr, ra_mid, lra, vD, ag1, ag2)

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s151_ex05.png")
    d.drag_vertex(ra2, [(515, 275), (445, 275), (480, 275)], step_dur=0.55)
    d.finish_problem("sketches/ch03/s151_ex05_ha_B_minus_C_ra.gsp")


def build_s151_06(d: GSPDriver) -> None:
    """§151 Ex. 6: Construct triangle ABC given h_a, t_a, r."""
    d.begin_problem("videos/ch03_s151_ex06_ha_ta_r.mp4")
    # h_a = 320, t_a = 345, r = 100 -> r_a = 266.7; right tri ADU gives AU -> parallels at +r, -r_a -> I, Ia -> circle(I,Ia) n BC -> B, C!
    h1, h2, h_mid, lh = r.add_given_segment(d, (210, 200), (530, 200), labels=("h1", "h2"))
    t1, t2, t_mid, lt = r.add_given_segment(d, (210, 280), (555, 280), labels=("t1", "t2"))
    r1, r2, r_mid, lr = r.add_given_segment(d, (210, 360), (310, 360), labels=("r1", "r2"))

    # r_a = r * h_a / (h_a - 2r) using clean fresh rays starting at S0=(360, 460) (keeps circle(S0, h_a) inside BOUNDS!)
    S0 = (360, 460)
    Sdir = (800, 460)
    d.add_point(S0); d.add_point(Sdir)
    Ph = r.lay_off_on_ray(d, S0, Sdir, h_mid, lh, hide_ray=True, hide_dir_pt=False, ray_already_exists=False)
    Ph = r.find_actual_dot(d, Ph, radius=24)
    P1 = r.lay_off_on_ray(d, S0, Sdir, r_mid, lr, hide_ray=True, hide_dir_pt=True, ray_already_exists=False)
    P1 = r.find_actual_dot(d, P1, radius=24)
    P2 = r.reflect_point_across_point(d, S0, P1)
    d.construct_segment(P2, Ph); d.style(color="sky", pattern="solid", weight="thin")
    o_ra, Xra, lra = _fourth_prop(d, (210, 560), g.midpoint(P2, Ph), lh - 2 * lr, r_mid, lr, h_mid, lh, dx1=360, dx2=120, dy2=360)
    ra_mid = g.midpoint(o_ra, Xra)

    # Right triangle ADU
    D = (1100, 820)
    Ddir = (1680, 820)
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

    # Parallels at +r and -r_a -> I, Ia -> circle(I, Ia) n BC -> B, C!
    Pr = (D[0], D[1] - lr)
    d.construct_circle_by_radius(D, r_mid); d.style(color="sky", pattern="solid", weight="thin")
    c_r = g.Circle(D, lr)
    d.construct_intersection(g.pick_safe_click_on_line(l_ad, [D, A, Pr], bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_r, [D, Ddir, Pr], bounds=BOUNDS))
    d.select_objects(g.pick_safe_click_on_circle(c_r, [D, Ddir, Pr], bounds=BOUNDS)); d.hide_selected()
    d.construct_parallel(Pr, g.midpoint(D, Ddir)); d.style(color="sky", pattern="solid", weight="thin")
    p_r = g.parallel_line(Pr, l_bc)
    I = g.line_line_intersect(p_r, l_au)
    d.construct_intersection(g.pick_safe_click_on_line(p_r, [Pr, I], bounds=BOUNDS),
                             g.pick_safe_click_on_line(l_au, [A, U, I], bounds=BOUNDS), "I")

    Pra = (D[0], D[1] + lra)
    d.construct_circle_by_radius(D, ra_mid); d.style(color="sky", pattern="solid", weight="thin")
    c_ra = g.Circle(D, lra)
    d.construct_intersection(g.pick_safe_click_on_line(l_ad, [D, A, Pr, Pra], bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_ra, [D, Ddir, Pra], bounds=BOUNDS))
    d.select_objects(g.pick_safe_click_on_circle(c_ra, [D, Ddir, Pra], bounds=BOUNDS)); d.hide_selected()
    d.construct_parallel(Pra, g.midpoint(D, Ddir)); d.style(color="sky", pattern="solid", weight="thin")
    p_ra = g.parallel_line(Pra, l_bc)
    Ia = g.line_line_intersect(p_ra, l_au)
    d.construct_intersection(g.pick_safe_click_on_line(p_ra, [Pra, Ia], bounds=BOUNDS),
                             g.pick_safe_click_on_line(l_au, [A, U, I, Ia], bounds=BOUNDS), "Ia")

    d.construct_segment(I, Ia); d.style(color="green", pattern="solid", weight="thin")
    K = g.midpoint(I, Ia); d.construct_midpoint(K, "K")
    d.construct_circle(K, I); d.style(color="purple", pattern="solid", weight="medium")
    c_k = g.Circle(K, g.dist(K, I))
    bc = g.line_circle_intersect(l_bc, c_k)
    B = bc[0] if bc[0][0] < bc[1][0] else bc[1]
    C = bc[1] if B == bc[0] else bc[0]
    d.construct_intersection(g.pick_safe_click_on_line(l_bc, [D, Ddir, U, B, C], bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_k, [K, I, Ia, B, C], bounds=BOUNDS))
    d.label_point(B, "B"); d.label_point(C, "C")
    for Uv, Vv in [(A, B), (B, C), (C, A)]:
        d.construct_segment(Uv, Vv); d.style(color="blue", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s151_ex06.png")
    d.drag_vertex(t2, [(580, 275), (535, 275), (555, 275)], step_dur=0.55)
    d.finish_problem("sketches/ch03/s151_ex06_ha_ta_r.gsp")


def build_s151_07(d: GSPDriver) -> None:
    """§151 Ex. 7: Construct triangle ABC given h_a, r, b + c."""
    d.begin_problem("videos/ch03_s151_ex07_ha_r_b_plus_c.mp4")
    # h_a = 260, r = 90, b+c = 720 -> a = 90*720/170 = 381.2, r_a = 292.5, h_max = 306 >> 260!
    h1, h2, h_mid, lh = r.add_given_segment(d, (200, 200), (460, 200), labels=("h1", "h2"))
    r1, r2, r_mid, lr = r.add_given_segment(d, (200, 260), (290, 260), labels=("r1", "r2"))
    s1, s2, s_mid, ls = r.add_given_segment(d, (200, 320), (920, 320), labels=("s1", "s2"))

    # On ray S0: lay off r (Pr1), 2r = reflect(S0, Pr1), h_a (Ph) -> segments (h_a - r) and (h_a - 2r)!
    S0 = (200, 420)
    Sdir = (660, 420)
    d.add_point(S0); d.add_point(Sdir)
    d.construct_ray(S0, Sdir); d.style(color="sky", pattern="solid", weight="thin")
    Pr1 = r.lay_off_on_ray(d, S0, Sdir, r_mid, lr, hide_ray=False, hide_dir_pt=False, ray_already_exists=True)
    Pr1 = r.find_actual_dot(d, Pr1, radius=24)
    Pr2 = r.reflect_point_across_point(d, S0, Pr1)
    Ph = r.lay_off_on_ray(d, S0, Sdir, h_mid, lh, hide_ray=True, hide_dir_pt=True, ray_already_exists=True)
    Ph = r.find_actual_dot(d, Ph, radius=24)
    d.construct_segment(Pr1, Ph); d.style(color="sky", pattern="solid", weight="thin")

    # a = (b+c)*r/(h_a - r): put long b+c=720 on HORIZONTAL ray and short r=90 on SHORT vertical ray (zero collision with y=960!)
    o_a, Xa, la = _fourth_prop(d, (200, 520), g.lerp(Pr1, Pr2, 0.5), lh - lr, s_mid, ls, r_mid, lr, dx1=760, dx2=80, dy2=260)
    d.select_objects(g.lerp(Pr1, Pr2, 0.5)); d.hide_selected()
    d.construct_segment(Pr2, Ph); d.style(color="purple", pattern="solid", weight="thin")
    o_ra, Xra, lra = _fourth_prop(d, (640, 620), g.midpoint(Pr2, Ph), lh - 2 * lr, r_mid, lr, h_mid, lh, dx1=320, dx2=110, dy2=320)
    a_mid, ra_mid = g.midpoint(o_a, Xa), g.midpoint(o_ra, Xra)

    # (r_a - r)/2
    _, P_r, P_ra, _, diff_mid, _ = _sum_and_diff_segments(d, (200, 960), ra_mid, lra, r_mid, lr)
    d.construct_midpoint(diff_mid)
    d.select_objects(g.lerp(diff_mid, P_ra, 0.5)); d.hide_selected()
    d.construct_segment(P_r, diff_mid); d.style(color="purple", pattern="solid", weight="medium")

    _triangle_from_a_ha_halfdiff(d, (1160, 1020), a_mid, la, h_mid, lh, g.midpoint(P_r, diff_mid), (lra - lr) / 2.0, k_above=False)

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s151_ex07.png")
    d.drag_vertex(s2, [(955, 320), (885, 320), (920, 320)], step_dur=0.55)
    d.finish_problem("sketches/ch03/s151_ex07_ha_r_b_plus_c.gsp")


def build_s151_08(d: GSPDriver) -> None:
    """§151 Ex. 8: Construct triangle ABC given h_a, r_a, b + c."""
    d.begin_problem("videos/ch03_s151_ex08_ha_ra_b_plus_c.mp4")
    # h_a = 260, r_a = 290, b+c = 720 -> a = 290*720/550 = 379.6, r = 260*290/840 = 89.8, h_max = 307 >> 260!
    h1, h2, h_mid, lh = r.add_given_segment(d, (200, 200), (460, 200), labels=("h1", "h2"))
    ra1, ra2, ra_mid, lra = r.add_given_segment(d, (200, 260), (490, 260), labels=("ra1", "ra2"))
    s1, s2, s_mid, ls = r.add_given_segment(d, (200, 320), (920, 320), labels=("s1", "s2"))

    # On ray S0: h_a (Ph), h_a+r_a (P1), h_a+2r_a (P2)
    S0 = (200, 420)
    Sdir = (1140, 420)
    d.add_point(S0); d.add_point(Sdir)
    d.construct_ray(S0, Sdir); d.style(color="sky", pattern="solid", weight="thin")
    Ph = r.lay_off_on_ray(d, S0, Sdir, h_mid, lh, hide_ray=False, hide_dir_pt=False, ray_already_exists=True)
    P1 = r.lay_off_on_ray(d, Ph, Sdir, ra_mid, lra, hide_ray=False, hide_dir_pt=False, ray_already_exists=True)
    P2 = r.lay_off_on_ray(d, P1, Sdir, ra_mid, lra, hide_ray=True, hide_dir_pt=True, ray_already_exists=True)
    d.construct_segment(S0, P1); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_segment(S0, P2); d.style(color="purple", pattern="solid", weight="thin")

    o_a, Xa, la = _fourth_prop(d, (200, 520), g.lerp(Ph, P1, 0.5), lh + lra, ra_mid, lra, s_mid, ls, dx1=640, dx2=120, dy2=360)
    o_r, Xr, lr = _fourth_prop(d, (200, 920), g.lerp(P1, P2, 0.5), lh + 2 * lra, h_mid, lh, ra_mid, lra, dx1=900, dx2=90, dy2=260)
    a_mid, r_mid = g.midpoint(o_a, Xa), g.midpoint(o_r, Xr)

    _, P_r, P_ra, _, diff_mid, _ = _sum_and_diff_segments(d, (620, 1080), ra_mid, lra, r_mid, lr)
    d.construct_midpoint(diff_mid)
    d.construct_segment(P_r, diff_mid); d.style(color="purple", pattern="solid", weight="medium")

    _triangle_from_a_ha_halfdiff(d, (1180, 1020), a_mid, la, h_mid, lh, g.midpoint(P_r, diff_mid), (lra - lr) / 2.0, k_above=False)

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s151_ex08.png")
    d.drag_vertex(s2, [(955, 320), (885, 320), (920, 320)], step_dur=0.55)
    d.finish_problem("sketches/ch03/s151_ex08_ha_ra_b_plus_c.gsp")


def build_s151_09(d: GSPDriver) -> None:
    """§151 Ex. 9: Construct triangle ABC given h_a, B - C, r_a (alternate direct right-triangle JIIa / §166 method; Ex. 5 is repeated verbatim in Dover 2nd ed.)."""
    d.begin_problem("videos/ch03_s151_ex09_ha_B_minus_C_ra_alt.mp4")
    # Alternate geometric method directly via §166 (Fig. 61): construct r from (h_a, r_a),
    # then build right triangle J-I-Ia directly with vertical leg JIa = r + r_a and angle JIaI = (B-C)/2 -> line BC at dist r below I -> circle(I,Ia) -> B, C -> parallel at h_a -> A!
    h1, h2, h_mid, lh = r.add_given_segment(d, (210, 210), (530, 210), labels=("h1", "h2"))
    ra1, ra2, ra_mid, lra = r.add_given_segment(d, (210, 275), (480, 275), labels=("ra1", "ra2"))
    vD, ag1, ag2 = r.add_given_angle(d, (230, 480), len_ray=165.0, deg1=0.0, deg2=-50.0, label="d0")

    S0 = (210, 580)
    Sdir = (1140, 580)
    d.add_point(S0); d.add_point(Sdir)
    Ph = r.lay_off_on_ray(d, S0, Sdir, h_mid, lh, hide_ray=True, hide_dir_pt=False, ray_already_exists=False)
    Ph = r.find_actual_dot(d, Ph, radius=24)
    P1 = r.lay_off_on_ray(d, Ph, Sdir, ra_mid, lra, hide_ray=True, hide_dir_pt=True, ray_already_exists=False)
    P1 = r.find_actual_dot(d, P1, radius=24)
    P2 = r.reflect_point_across_point(d, Ph, P1)
    d.construct_segment(S0, P2); d.style(color="sky", pattern="solid", weight="thin")
    o_r, Xr, lr = _fourth_prop(d, (210, 680), g.lerp(P1, P2, 0.5), lh + 2 * lra, h_mid, lh, ra_mid, lra, dx1=900, dx2=120, dy2=320)

    _build_from_ha_BminusC_r_ra(d, (1120, 820), h_mid, lh, g.midpoint(o_r, Xr), lr, ra_mid, lra, vD, ag1, ag2)

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s151_ex09.png")
    d.drag_vertex(ag2, [(340, 375), (365, 420), ag2], step_dur=0.55)
    d.finish_problem("sketches/ch03/s151_ex09_ha_B_minus_C_ra_alt.gsp")


def build_s151_10(d: GSPDriver) -> None:
    """§151 Ex. 10: Construct triangle ABC given r_a, r, 2p."""
    d.begin_problem("videos/ch03_s151_ex10_ra_r_2p.mp4")
    # r = 85, r_a = 305, 2p = 1140 (p = 570) -> r_a - r = 220 (50px from 2r=170!), h_a = 2*85*305/220 = 235.7, a = 570*170/235.7 = 411.1!
    r1, r2, r_mid, lr = r.add_given_segment(d, (200, 195), (285, 195), labels=("r1", "r2"))
    ra1, ra2, ra_mid, lra = r.add_given_segment(d, (200, 270), (505, 270), labels=("ra1", "ra2"))
    p1, p2, p_mid, l2p = r.add_given_segment(d, (200, 345), (1340, 345), labels=("2p1", "2p2"))

    # Semi-perimeter p = (2p)/2 = 570; r_a - r, (r_a - r)/2, and 2r -> h_a = 2r*r_a/(r_a - r) -> a = p * (2r) / h_a!
    d.construct_midpoint(p_mid)
    d.select_objects(g.lerp(p_mid, p2, 0.5)); d.hide_selected()
    d.construct_segment(p1, p_mid); d.style(color="green", pattern="solid", weight="medium")
    lp_half = l2p / 2.0
    hp_mid = g.midpoint(p1, p_mid)

    o_s, Pr, Pra, _, diff_mid, _ = _sum_and_diff_segments(d, (200, 440), ra_mid, lra, r_mid, lr)
    d.construct_midpoint(diff_mid)
    # 2r directly via reflecting r1 across r2 (completely disjoint from o_s!)
    r2_ext = r.reflect_point_across_point(d, r1, r2)
    d.construct_segment(r1, r2_ext); d.style(color="sky", pattern="solid", weight="thin")

    o_h, Xh, lha = _fourth_prop(d, (200, 560), g.lerp(diff_mid, Pra, 0.5), lra - lr, g.lerp(r2, r2_ext, 0.5), 2 * lr, ra_mid, lra, dx1=340, dx2=100, dy2=340)
    ha_mid = g.midpoint(o_h, Xh)
    o_a, Xa, la = _fourth_prop(d, (660, 600), ha_mid, lha, hp_mid, lp_half, g.lerp(r2, r2_ext, 0.5), 2 * lr, dx1=620, dx2=100, dy2=340)
    a_mid = g.midpoint(o_a, Xa)
    # Hide Pr-Pra before drawing clean half-diff Pr-diff_mid!
    d.select_objects(g.lerp(diff_mid, Pra, 0.5)); d.hide_selected()
    d.construct_segment(Pr, diff_mid); d.style(color="purple", pattern="solid", weight="medium")

    _triangle_from_a_ha_halfdiff(d, (1160, 1020), a_mid, la, ha_mid, lha, g.midpoint(Pr, diff_mid), (lra - lr) / 2.0, k_above=False)

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s151_ex10.png")
    d.drag_vertex(p2, [(1380, 345), (1300, 345), (1340, 345)], step_dur=0.55)
    d.finish_problem("sketches/ch03/s151_ex10_ra_r_2p.gsp")


def build_s151_11(d: GSPDriver) -> None:
    """§151 Ex. 11: Construct triangle ABC given A, r_b, r_c (via external bisector of A and common external tangent to (Ib), (Ic)!)."""
    d.begin_problem("videos/ch03_s151_ex11_A_rb_rc.mp4")
    # r_b = 200, r_c = 140, A = 64 deg -> Ib, Ic on external bisector of A at distances r_b, r_c from sides AC, AB!
    rb1, rb2, rb_mid, lrb = r.add_given_segment(d, (210, 210), (410, 210), labels=("rb1", "rb2"))
    rc1, rc2, rc_mid, lrc = r.add_given_segment(d, (210, 275), (350, 275), labels=("rc1", "rc2"))
    vA, ag1, ag2 = r.add_given_angle(d, (230, 480), len_ray=140.0, deg1=0.0, deg2=-64.0, label="A0")

    # Place angle A at A = (1020, 620) opening downward (ray l_ab down-left at 122 deg, ray l_ac down-right at 58 deg)!
    A = (1020, 620)
    Adir = (1020 + 220 * math.cos(math.radians(58)), 620 + 220 * math.sin(math.radians(58)))
    d.add_point(A, "A"); d.add_point(Adir)
    d.construct_line(A, Adir); d.style(color="sky", pattern="solid", weight="thin")
    l_ac = g.Line(A, Adir)
    # Copy angle A clockwise from ray A->Adir (down-left) -> line AB!
    l_ab = r.copy_angle_to_ray(d, vA, ag1, ag2, A, Adir, same_orientation=False, ray_dst_exists=False)
    d.style(color="sky", pattern="solid", weight="thin")
    bx, by = l_ab.direction()
    if by < 0:
        bx, by = -bx, -by
    Bdir = (A[0] + bx * 220.0, A[1] + by * 220.0)
    d.add_point(Bdir)

    # Internal bisector & external bisector of angle A!
    d.construct_angle_bisector(Adir, A, Bdir); d.style(color="sky", pattern="solid", weight="thin")
    l_int = g.angle_bisector(Adir, A, Bdir)
    d.construct_perp(A, g.pick_safe_click_on_line(l_int, [A, Adir, Bdir], bounds=BOUNDS)); d.style(color="green", pattern="solid", weight="thin")
    l_ext = g.perp_line(A, l_int)

    # Ib on l_ext (right side) at distance r_b from line AC -> parallel to AC at dist r_b (up-right)!
    d.construct_perp(A, g.midpoint(A, Adir)); d.style(color="sky", pattern="solid", weight="thin")
    p_ac = g.perp_line(A, l_ac)
    nx, ny = p_ac.direction()
    if nx < 0:
        nx, ny = -nx, -ny
    Pb = (A[0] + nx * lrb, A[1] + ny * lrb)
    d.construct_circle_by_radius(A, rb_mid); d.style(color="sky", pattern="solid", weight="thin")
    c_rb = g.Circle(A, lrb)
    d.construct_intersection(g.pick_safe_click_on_line(p_ac, [A, Adir, Pb], bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_rb, [A, Adir, Pb], bounds=BOUNDS))
    d.select_objects(g.pick_safe_click_on_circle(c_rb, [A, Adir, Pb], bounds=BOUNDS)); d.hide_selected()
    d.construct_parallel(Pb, g.midpoint(A, Adir)); d.style(color="sky", pattern="solid", weight="thin")
    par_b = g.parallel_line(Pb, l_ac)
    Ib = g.line_line_intersect(par_b, l_ext)
    d.construct_intersection(g.midpoint(Pb, Ib), g.midpoint(A, Ib), "Ib")

    # Ic on l_ext (left side) at distance r_c from line AB -> parallel to AB at dist r_c (up-left)!
    d.construct_perp(A, g.midpoint(A, Bdir)); d.style(color="sky", pattern="solid", weight="thin")
    p_ab = g.perp_line(A, l_ab)
    mx, my = p_ab.direction()
    if mx > 0:
        mx, my = -mx, -my
    Pc = (A[0] + mx * lrc, A[1] + my * lrc)
    d.construct_circle_by_radius(A, rc_mid); d.style(color="sky", pattern="solid", weight="thin")
    c_rc = g.Circle(A, lrc)
    d.construct_intersection(g.pick_safe_click_on_line(p_ab, [A, Bdir, Pc], bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_rc, [A, Bdir, Pc], bounds=BOUNDS))
    d.select_objects(g.pick_safe_click_on_circle(c_rc, [A, Bdir, Pc], bounds=BOUNDS)); d.hide_selected()
    d.construct_parallel(Pc, g.midpoint(A, Bdir)); d.style(color="sky", pattern="solid", weight="thin")
    par_c = g.parallel_line(Pc, l_ab)
    Ic = g.line_line_intersect(par_c, l_ext)
    d.construct_intersection(g.midpoint(Pc, Ic), g.midpoint(A, Ic), "Ic")

    # Draw excircles (Ib, r_b) and (Ic, r_c)!
    d.construct_circle_by_radius(Ib, rb_mid); d.style(color="purple", pattern="solid", weight="medium")
    d.construct_circle_by_radius(Ic, rc_mid); d.style(color="purple", pattern="solid", weight="medium")

    # Lower common external tangent to (Ib, r_b) and (Ic, r_c):
    # Auxiliary circle (Ib, r_b - r_c) + Tangents from Ic -> radius Ib->T0 hits (Ib, r_b) at Xb -> perp is BC!!
    _, _, _, _, diff_mid, _ = _sum_and_diff_segments(d, (210, 620), rb_mid, lrb, rc_mid, lrc)
    d.construct_circle_by_radius(Ib, diff_mid); d.style(color="sky", pattern="solid", weight="thin")
    c_diff = g.Circle(Ib, lrb - lrc)
    P_aux = c_diff.point_at_angle(90.0)
    d.add_point(P_aux)
    d.invoke_tool("Tangents (Pt to Circle)", Ib, P_aux, Ic)
    t_pts = g.tangent_points_from_point(Ic, c_diff)
    T0 = t_pts[0] if t_pts[0][1] > t_pts[1][1] else t_pts[1]  # lower tangent!
    d.construct_ray(Ib, T0); d.style(color="sky", pattern="solid", weight="thin")
    l_rad = g.Line(Ib, T0)
    c_ib = g.Circle(Ib, lrb)
    xb_pts = g.line_circle_intersect(l_rad, c_ib)
    Xb = xb_pts[0] if xb_pts[0][1] > xb_pts[1][1] else xb_pts[1]
    d.construct_intersection(g.midpoint(T0, Xb), g.pick_safe_click_on_circle(c_ib, [Ib, T0, Xb], bounds=BOUNDS))
    d.construct_perp(Xb, g.midpoint(Ib, Xb)); d.style(color="sky", pattern="solid", weight="thin")
    l_bc = g.perp_line(Xb, l_rad)

    B = g.line_line_intersect(l_bc, l_ab)
    C = g.line_line_intersect(l_bc, l_ac)
    avoid = [A, Adir, Bdir, Ib, Ic, Xb, B, C]
    d.construct_intersection(g.pick_safe_click_on_line(l_bc, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_line(l_ab, avoid, bounds=BOUNDS), "B")
    d.construct_intersection(g.pick_safe_click_on_line(l_bc, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_line(l_ac, avoid, bounds=BOUNDS), "C")
    for U, V in [(A, B), (B, C), (C, A)]:
        d.construct_segment(U, V); d.style(color="blue", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s151_ex11.png")
    d.drag_vertex(rb2, [(440, 210), (380, 210), (410, 210)], step_dur=0.55)
    d.finish_problem("sketches/ch03/s151_ex11_A_rb_rc.gsp")


def build_s151_12(d: GSPDriver) -> None:
    """§151 Ex. 12: Construct triangle ABC given a, r_b, r_c (via A'K' = (r_b+r_c)/2 and h_a = 2 r_b r_c / (r_b+r_c)!)."""
    d.begin_problem("videos/ch03_s151_ex12_a_rb_rc.mp4")
    # a = 380, r_b = 460, r_c = 220 -> r_b + r_c = 680, (r_b+r_c)/2 = 340, h_a = 2*460*220/680 = 297.6 (42.4px below K'!)
    a1, a2, a_mid, la = r.add_given_segment(d, (210, 200), (590, 200), labels=("a1", "a2"))
    rb1, rb2, rb_mid, lrb = r.add_given_segment(d, (210, 275), (670, 275), labels=("rb1", "rb2"))
    rc1, rc2, rc_mid, lrc = r.add_given_segment(d, (210, 350), (430, 350), labels=("rc1", "rc2"))

    # Sum r_b + r_c -> h_a = (2 r_c * r_b) / (r_b + r_c) first, THEN hide o_s-P_sum and draw half (r_b+r_c)/2!
    o_s, _, _, P_sum, _, sum_mid = _sum_and_diff_segments(d, (210, 440), rb_mid, lrb, rc_mid, lrc, need_sum=True)
    M_sum = g.midpoint(o_s, P_sum); d.construct_midpoint(M_sum)
    # 2*r_c directly via reflecting rc1 across rc2!
    rc2_ext = r.reflect_point_across_point(d, rc1, rc2)
    d.construct_segment(rc1, rc2_ext); d.style(color="sky", pattern="solid", weight="thin")
    o_h, Xh, lha = _fourth_prop(d, (210, 560), g.lerp(M_sum, P_sum, 0.5), lrb + lrc, g.lerp(rc2, rc2_ext, 0.5), 2 * lrc, rb_mid, lrb, dx1=760, dx2=120, dy2=380)
    # Now hide full o_s-P_sum and draw clean half-sum o_s-M_sum!
    d.select_objects(g.lerp(M_sum, P_sum, 0.5)); d.hide_selected()
    d.construct_segment(o_s, M_sum); d.style(color="purple", pattern="solid", weight="medium")
    hk_mid = g.midpoint(o_s, M_sum)

    _triangle_from_a_ha_halfdiff(d, (1120, 1020), a_mid, la, g.midpoint(o_h, Xh), lha, hk_mid, (lrb + lrc) / 2.0, k_above=True)

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s151_ex12.png")
    d.drag_vertex(rb2, [(685, 275), (610, 275), (650, 275)], step_dur=0.55)
    d.finish_problem("sketches/ch03/s151_ex12_a_rb_rc.gsp")


def build_s151_13(d: GSPDriver) -> None:
    """§151 Ex. 13: Variable triangle with fixed incircle (I, r) has constant 1/r_a + 1/r_b + 1/r_c = 1/r."""
    d.begin_problem("videos/ch03_s151_ex13_fixed_incircle_exradii_reciprocals.mp4")
    # Fixed incircle (I, r=135), 3 movable tangency points X, Y, Z -> tangents form variable triangle ABC -> show all 3 excenters & excircles!
    I = (1020, 760)
    R = 135.0
    Rpt = (I[0] + R, I[1])
    d.add_point(I, "I"); d.add_point(Rpt)
    d.construct_circle(I, Rpt); d.style(color="red", pattern="solid", weight="thick")
    c_i = g.Circle(I, R)

    X = c_i.point_at_angle(90.0)
    Y = c_i.point_at_angle(-32.0)
    Z = c_i.point_at_angle(-146.0)
    d.add_point(X, "X"); d.add_point(Y, "Y"); d.add_point(Z, "Z")

    tlines = []
    for P in (X, Y, Z):
        d.construct_segment(I, P); d.style(color="sky", pattern="solid", weight="thin")
        d.construct_perp(P, g.midpoint(I, P)); d.style(color="sky", pattern="solid", weight="thin")
        tlines.append(g.perp_line(P, g.Line(I, P)))
    tX, tY, tZ = tlines
    A = g.line_line_intersect(tY, tZ)
    B = g.line_line_intersect(tZ, tX)
    C = g.line_line_intersect(tX, tY)
    avoid = [I, Rpt, X, Y, Z, A, B, C]
    d.construct_intersection(g.pick_safe_click_on_line(tY, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_line(tZ, avoid, bounds=BOUNDS), "A")
    d.construct_intersection(g.pick_safe_click_on_line(tZ, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_line(tX, avoid, bounds=BOUNDS), "B")
    d.construct_intersection(g.pick_safe_click_on_line(tX, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_line(tY, avoid, bounds=BOUNDS), "C")
    for U, V in [(A, B), (B, C), (C, A)]:
        d.construct_segment(U, V); d.style(color="blue", pattern="solid", weight="thick")

    # Construct the 3 external bisectors (perps to IA, IB, IC at A, B, C) -> excenters Ia, Ib, Ic -> 3 excircles!
    ext_lines = []
    for V in (A, B, C):
        d.construct_line(I, V); d.style(color="sky", pattern="solid", weight="thin")
        d.construct_perp(V, g.midpoint(I, V)); d.style(color="green", pattern="solid", weight="thin")
        ext_lines.append(g.perp_line(V, g.Line(I, V)))
    eA, eB, eC = ext_lines
    Ia = g.line_line_intersect(eB, eC)
    Ib = g.line_line_intersect(eC, eA)
    Ic = g.line_line_intersect(eA, eB)
    avoid2 = avoid + [Ia, Ib, Ic]
    d.construct_intersection(g.pick_safe_click_on_line(eB, avoid2, bounds=BOUNDS),
                             g.pick_safe_click_on_line(eC, avoid2, bounds=BOUNDS), "Ia")
    d.construct_intersection(g.pick_safe_click_on_line(eC, avoid2, bounds=BOUNDS),
                             g.pick_safe_click_on_line(eA, avoid2, bounds=BOUNDS), "Ib")
    d.construct_intersection(g.pick_safe_click_on_line(eA, avoid2, bounds=BOUNDS),
                             g.pick_safe_click_on_line(eB, avoid2, bounds=BOUNDS), "Ic")

    # Drop 1 perp from each excenter to its side to draw all 3 excircles!
    for (Ex, side_l) in [(Ia, tX), (Ib, tY), (Ic, tZ)]:
        ft = side_l.project(Ex)
        d.construct_perp(Ex, g.pick_safe_click_on_line(side_l, avoid2 + [ft], bounds=BOUNDS))
        d.style(color="sky", pattern="solid", weight="thin")
        d.construct_intersection(g.midpoint(Ex, ft), g.pick_safe_click_on_line(side_l, avoid2 + [ft], bounds=BOUNDS))
        d.construct_circle(Ex, ft); d.style(color="purple", pattern="solid", weight="medium")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s151_ex13.png")
    d.drag_vertex(X, [c_i.point_at_angle(75.0), c_i.point_at_angle(105.0), X], step_dur=0.6)
    d.finish_problem("sketches/ch03/s151_ex13_fixed_incircle_exradii_reciprocals.gsp")


ALL_BUILDERS = {
    "s115_01": build_s115_01,
    "s115_02": build_s115_02,
    "s115_03": build_s115_03,
    "s115_04": build_s115_04,
    "s130_01": build_s130_01,
    "s130_02": build_s130_02,
    "s130_03": build_s130_03,
    "s130_04": build_s130_04,
    "s130_05": build_s130_05,
    "s130_06": build_s130_06,
    "s130_07": build_s130_07,
    "s151_01": build_s151_01,
    "s151_02": build_s151_02,
    "s151_03": build_s151_03,
    "s151_04": build_s151_04,
    "s151_05": build_s151_05,
    "s151_06": build_s151_06,
    "s151_07": build_s151_07,
    "s151_08": build_s151_08,
    "s151_09": build_s151_09,
    "s151_10": build_s151_10,
    "s151_11": build_s151_11,
    "s151_12": build_s151_12,
    "s151_13": build_s151_13,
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

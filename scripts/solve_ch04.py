#!/usr/bin/env python3
"""
Chapter IV — The Quadrilateral (pp. 124–139, ALL 24 Exercises!)
  - Section A (§251, p. 127): Exercises 1–4
  - Section B (§267, pp. 134–135): Exercises 1–12
  - Section C (§281, p. 138): Exercises 1–2
  - Supplementary Exercises (pp. 138–139): Exercises 1–6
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
    dx1: float = 420.0, dx2: float = 140.0, dy2: float = 340.0,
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
    # A-C is ALREADY selected; add B directly so parallel line is guaranteed parallel to A-C!
    d.select_objects(B, clear_first=False)
    d.construct("parallel_line"); d.style(color="sky", pattern="solid", weight="thin")
    par = g.parallel_line(B, g.Line(A, C))
    X = g.line_line_intersect(par, g.Line(origin, X2))
    lx = g.dist(origin, X)
    avoid = [origin, X2, A, B, C, X]
    ray2_click = g.pick_safe_click_on_ray(origin, X2, avoid, bounds=BOUNDS)
    par_click = g.pick_safe_click_on_line(par, avoid, bounds=BOUNDS)
    # par is ALREADY selected; add ray2 directly!
    d.select_objects(ray2_click, clear_first=False)
    d.construct("intersection")
    d.deselect()
    X = r.find_actual_dot(d, X, radius=24)
    lx = g.dist(origin, X)
    ray1_click = g.pick_safe_click_on_ray(origin, X1, avoid, bounds=BOUNDS)
    d.select_objects(X2, ray2_click, ray1_click, par_click, g.midpoint(A, C), A, B, C)
    d.hide_selected()
    d.construct_segment(origin, X); d.style(color="green", pattern="solid", weight="medium")
    return (origin, X, lx)


def _cyclic_quad_setup(
    d: GSPDriver,
    O: g.Pt = (1020, 760),
    R: float = 320.0,
    degs: tuple[float, float, float, float] = (-128.0, 152.0, 28.0, -48.0),
) -> tuple[g.Circle, g.Pt, g.Pt, g.Pt, g.Pt]:
    """Place circle (O, R) and 4 vertices A, B, C, D on it with thick blue sides."""
    Rpt = (O[0] + R, O[1])
    d.add_point(O, "O"); d.add_point(Rpt)
    d.construct_circle(O, Rpt); d.style(color="purple", pattern="solid", weight="medium")
    c_o = g.Circle(O, R)
    A, B, C, D = [c_o.point_at_angle(deg) for deg in degs]
    d.add_point(A, "A"); d.add_point(B, "B"); d.add_point(C, "C"); d.add_point(D, "D")
    for U, V in [(A, B), (B, C), (C, D), (D, A)]:
        d.construct_segment(U, V); d.style(color="blue", pattern="solid", weight="thick")
    return c_o, A, B, C, D


def _quad_centroid_and_anticenter(
    d: GSPDriver, O: g.Pt, A: g.Pt, B: g.Pt, C: g.Pt, D: g.Pt, label_M: str = "M",
) -> tuple[g.Pt, g.Pt, g.Pt, g.Pt, g.Pt, g.Pt]:
    """Construct midpoints P, Q, R, S of sides, centroid J = mid(P,R), and anticenter M = reflect(O, J)."""
    P, Q, Rpt, S = g.midpoint(A, B), g.midpoint(B, C), g.midpoint(C, D), g.midpoint(D, A)
    d.construct_midpoint(P, "P"); d.construct_midpoint(Q, "Q")
    d.construct_midpoint(Rpt, "R"); d.construct_midpoint(S, "S")
    d.construct_segment(P, Rpt); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_segment(Q, S); d.style(color="sky", pattern="solid", weight="thin")
    J = g.midpoint(P, Rpt)
    d.construct_intersection(g.lerp(P, J, 0.5), g.lerp(Q, J, 0.5), "J")
    M = r.reflect_point_across_point(d, O, J, label=label_M)
    return P, Q, Rpt, S, J, M


# ============================================================================
# SECTION A — The General Quadrilateral (§251, p. 127, Exercises 1–4)
# ============================================================================

def build_s251_01(d: GSPDriver) -> None:
    """§251 Ex. 1: Internal (and external) bisectors of consecutive angles of quad form cyclic quad with angle = (C+D)/2."""
    d.begin_problem("videos/ch04_s251_ex01_quad_angle_bisectors_cyclic.mp4")
    A, B, C, D = (600, 420), (1340, 360), (1500, 1020), (540, 1080)
    d.add_point(A, "A"); d.add_point(B, "B"); d.add_point(C, "C"); d.add_point(D, "D")
    for U, V in [(A, B), (B, C), (C, D), (D, A)]:
        d.construct_segment(U, V); d.style(color="blue", pattern="solid", weight="thick")

    # 4 internal angle bisectors -> cyclic quadrilateral P Q R S!
    d.construct_angle_bisector(D, A, B); d.style(color="green", pattern="solid", weight="medium")
    d.construct_angle_bisector(A, B, C); d.style(color="green", pattern="solid", weight="medium")
    d.construct_angle_bisector(B, C, D); d.style(color="green", pattern="solid", weight="medium")
    d.construct_angle_bisector(C, D, A); d.style(color="green", pattern="solid", weight="medium")
    la, lb, lc, ld = g.angle_bisector(D, A, B), g.angle_bisector(A, B, C), g.angle_bisector(B, C, D), g.angle_bisector(C, D, A)
    P = g.line_line_intersect(la, lb)
    Q = g.line_line_intersect(lb, lc)
    Rpt = g.line_line_intersect(lc, ld)
    S = g.line_line_intersect(ld, la)
    avoid = [A, B, C, D, P, Q, Rpt, S]
    d.construct_intersection(g.pick_safe_click_on_line(la, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_line(lb, avoid, bounds=BOUNDS), "P")
    d.construct_intersection(g.pick_safe_click_on_line(lb, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_line(lc, avoid, bounds=BOUNDS), "Q")
    d.construct_intersection(g.pick_safe_click_on_line(lc, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_line(ld, avoid, bounds=BOUNDS), "R")
    d.construct_intersection(g.pick_safe_click_on_line(ld, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_line(la, avoid, bounds=BOUNDS), "S")
    for U, V in [(P, Q), (Q, Rpt), (Rpt, S), (S, P)]:
        d.construct_segment(U, V); d.style(color="red", pattern="solid", weight="thick")
    # Invoke Circumcircle(P, Q, R) -> passes dead-center through S!
    d.invoke_tool("Circumcircle", P, Q, Rpt)

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch04_s251_ex01.png")
    d.drag_vertex(B, [(1440, 440), (1240, 310), (1340, 360)], step_dur=0.55)
    d.finish_problem("sketches/ch04/s251_ex01_quad_angle_bisectors_cyclic.gsp")


def build_s251_02(d: GSPDriver) -> None:
    """§251 Ex. 2: Midpoints P,Q,R,S of sides and U,V of diagonals scaled from O -> P'R', Q'S', U'V' concur."""
    d.begin_problem("videos/ch04_s251_ex02_homothetic_midpoints_concurrent.mp4")
    A, B, C, D = (700, 320), (1540, 360), (1640, 1080), (740, 1140)
    O = (300, 720)
    d.add_point(A, "A"); d.add_point(B, "B"); d.add_point(C, "C"); d.add_point(D, "D"); d.add_point(O, "O")
    for U, V in [(A, B), (B, C), (C, D), (D, A)]:
        d.construct_segment(U, V); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_segment(A, C); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_segment(B, D); d.style(color="sky", pattern="solid", weight="thin")

    P, Q, Rpt, S = g.midpoint(A, B), g.midpoint(B, C), g.midpoint(C, D), g.midpoint(D, A)
    U, V = g.midpoint(A, C), g.midpoint(B, D)
    for pt, lbl in [(P, "P"), (Q, "Q"), (Rpt, "R"), (S, "S"), (U, "U"), (V, "V")]:
        d.construct_midpoint(pt, lbl)

    # Divide OP..OV in ratio 1:1 (midpoints P', Q', R', S', U', V') -> P'R', Q'S', U'V' concur at J' = mid(O, J)!
    scaled = []
    for pt, lbl in [(P, "P'"), (Q, "Q'"), (Rpt, "R'"), (S, "S'"), (U, "U'"), (V, "V'")]:
        d.construct_segment(O, pt); d.style(color="sky", pattern="solid", weight="thin")
        mp = g.midpoint(O, pt)
        d.construct_midpoint(mp, lbl)
        scaled.append(mp)
    Pp, Qp, Rp, Sp, Up, Vp = scaled
    for X, Y in [(Pp, Rp), (Qp, Sp), (Up, Vp)]:
        d.construct_segment(X, Y); d.style(color="red", pattern="solid", weight="thick")
    Jp = g.midpoint(Pp, Rp)
    d.construct_intersection(g.lerp(Pp, Jp, 0.5), g.lerp(Qp, Jp, 0.5), "J'")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch04_s251_ex02.png")
    d.drag_vertex(O, [(340, 520), (260, 920), (300, 720)], step_dur=0.55)
    d.finish_problem("sketches/ch04/s251_ex02_homothetic_midpoints_concurrent.gsp")


def build_s251_03(d: GSPDriver) -> None:
    """§251 Ex. 3: Locus of M with area(MAB)+area(MCD) = area(MAC)+area(MBD) is the Newton-Gauss line UV."""
    d.begin_problem("videos/ch04_s251_ex03_newton_gauss_area_locus.mp4")
    A, B, C, D = (620, 360), (1440, 320), (1560, 1020), (540, 1100)
    d.add_point(A, "A"); d.add_point(B, "B"); d.add_point(C, "C"); d.add_point(D, "D")
    for U, V in [(A, B), (B, C), (C, D), (D, A)]:
        d.construct_segment(U, V); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_segment(A, C); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_segment(B, D); d.style(color="sky", pattern="solid", weight="thin")

    U, V = g.midpoint(A, C), g.midpoint(B, D)
    d.construct_midpoint(U, "U"); d.construct_midpoint(V, "V")
    # Newton-Gauss line UV (locus of M!)
    d.construct_line(U, V); d.style(color="red", pattern="solid", weight="thick")
    l_uv = g.Line(U, V)
    M = l_uv.point_at(1.8)
    d.add_point(M, "M")
    for pt in (A, B, C, D):
        d.construct_segment(M, pt); d.style(color="green", pattern="solid", weight="medium")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch04_s251_ex03.png")
    d.drag_vertex(M, [l_uv.point_at(-1.2), l_uv.point_at(2.8), M], step_dur=0.6)
    d.finish_problem("sketches/ch04/s251_ex03_newton_gauss_area_locus.gsp")


def build_s251_04(d: GSPDriver) -> None:
    """§251 Ex. 4: Construct quadrilateral given 4 sides a, b, c, d and segment e joining midpoints of diagonals."""
    d.begin_problem("videos/ch04_s251_ex04_quad_from_sides_and_diag_midpoints.mp4")
    # Given a=300, b=440, c=520, d=380, e=UV=140 -> half-sides: a/2=150, b/2=220, c/2=260, d/2=190!
    # Both P (above UV: UP=b/2, VP=d/2) and Q (above UV: UQ=a/2, VQ=c/2) give a wide convex quad (area ~ 142,200 px^2)!
    # Then B = P + Q - U (parallelogram UPBQ!), A = reflect(B, P), C = reflect(B, Q), D = reflect(B, V)!
    a1, a2, a_mid, la = r.add_given_segment(d, (200, 195), (500, 195), labels=("a1", "a2"))
    b1, b2, b_mid, lb = r.add_given_segment(d, (200, 255), (640, 255), labels=("b1", "b2"))
    c1, c2, c_mid, lc = r.add_given_segment(d, (200, 315), (720, 315), labels=("c1", "c2"))
    d1, d2, d_mid, ld = r.add_given_segment(d, (200, 375), (580, 375), labels=("d1", "d2"))
    e1, e2, e_mid, le = r.add_given_segment(d, (200, 435), (340, 435), labels=("e1", "e2"))

    # Half-sides a/2, b/2, c/2, d/2 (construct midpoints, hide full segments, draw solid half-segments so no overlap!)
    for s1, s2, sm in [(a1, a2, a_mid), (b1, b2, b_mid), (c1, c2, c_mid), (d1, d2, d_mid)]:
        d.construct_midpoint(sm)
        d.select_objects(g.lerp(sm, s2, 0.5)); d.hide_selected()
        d.construct_segment(s1, sm); d.style(color="green", pattern="solid", weight="medium")
        d.construct_segment(sm, s2); d.style(color="red", pattern="dashed", weight="thin")
    ha, hb, hc, hd = g.midpoint(a1, a_mid), g.midpoint(b1, b_mid), g.midpoint(c1, c_mid), g.midpoint(d1, d_mid)

    # Place UV = e horizontally at center: U = (1020, 740), V = (1160, 740)
    U = (1020, 740)
    Udir = (1400, 740)
    d.add_point(U, "U"); d.add_point(Udir)
    d.construct_ray(U, Udir); d.style(color="sky", pattern="solid", weight="thin")
    V = r.lay_off_on_ray(d, U, Udir, e_mid, le, label="V", hide_ray=True, hide_dir_pt=True, ray_already_exists=True)
    d.construct_segment(U, V); d.style(color="red", pattern="solid", weight="thick")

    # P (above UV): circle(U, b/2) n circle(V, d/2)
    d.construct_circle_by_radius(U, hb); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_circle_by_radius(V, hd); d.style(color="sky", pattern="solid", weight="thin")
    cu_b, cv_d = g.Circle(U, lb / 2.0), g.Circle(V, ld / 2.0)
    p_pts = g.circle_circle_intersect(cu_b, cv_d)
    P = min(p_pts, key=lambda pt: pt[1])
    # cv_d is ALREADY selected; add cu_b directly!
    d.select_objects(g.pick_safe_click_on_circle(cu_b, [U, V, p_pts[0], p_pts[1]], bounds=BOUNDS), clear_first=False)
    d.construct("intersection")
    d.deselect(); P = r.find_actual_dot(d, P, radius=30); d.label_point(P, "P")
    d.select_objects(g.pick_safe_click_on_circle(cu_b, [U, V, p_pts[0], p_pts[1]], bounds=BOUNDS),
                     g.pick_safe_click_on_circle(cv_d, [U, V, p_pts[0], p_pts[1]], bounds=BOUNDS))
    d.hide_selected()

    # Q (ALSO above UV!): circle(U, a/2) n circle(V, c/2)
    d.construct_circle_by_radius(U, ha); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_circle_by_radius(V, hc); d.style(color="sky", pattern="solid", weight="thin")
    cu_a, cv_c = g.Circle(U, la / 2.0), g.Circle(V, lc / 2.0)
    q_pts = g.circle_circle_intersect(cu_a, cv_c)
    Q = min(q_pts, key=lambda pt: pt[1])
    d.select_objects(g.pick_safe_click_on_circle(cu_a, [U, V, P, q_pts[0], q_pts[1]], bounds=BOUNDS), clear_first=False)
    d.construct("intersection")
    d.deselect(); Q = r.find_actual_dot(d, Q, radius=30); d.label_point(Q, "Q")
    d.select_objects(g.pick_safe_click_on_circle(cu_a, [U, V, P, q_pts[0], q_pts[1]], bounds=BOUNDS),
                     g.pick_safe_click_on_circle(cv_c, [U, V, P, q_pts[0], q_pts[1]], bounds=BOUNDS))
    d.hide_selected()

    # Parallelogram U-P-B-Q -> B = reflect(U, mid(P, Q)); then A = reflect(B, P), C = reflect(B, Q), D = reflect(B, V)!
    d.construct_segment(P, Q); d.style(color="green", pattern="solid", weight="thin")
    Mpq = g.midpoint(P, Q); d.construct_midpoint(Mpq)
    B = r.reflect_point_across_point(d, U, Mpq, label="B")
    A = r.reflect_point_across_point(d, B, P, label="A")
    C = r.reflect_point_across_point(d, B, Q, label="C")
    D = r.reflect_point_across_point(d, B, V, label="D")
    for X, Y in [(A, B), (B, C), (C, D), (D, A)]:
        d.construct_segment(X, Y); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_segment(A, C); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_segment(B, D); d.style(color="sky", pattern="solid", weight="thin")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch04_s251_ex04.png")
    d.drag_vertex(e2, [(375, 435), (305, 435), (340, 435)], step_dur=0.55)
    d.finish_problem("sketches/ch04/s251_ex04_quad_from_sides_and_diag_midpoints.gsp")


# ============================================================================
# SECTION B — The Cyclic Quadrilateral (§267, pp. 134–135, Exercises 1–12)
# ============================================================================

def build_s267_01(d: GSPDriver) -> None:
    """§267 Ex. 1: Distances of diagonal intersection M from opposite sides AB, CD are proportional to AB, CD."""
    d.begin_problem("videos/ch04_s267_ex01_diag_intersection_side_distances.mp4")
    c_o, A, B, C, D = _cyclic_quad_setup(d)
    d.construct_segment(A, C); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_segment(B, D); d.style(color="sky", pattern="solid", weight="thin")
    M = g.line_line_intersect(g.Line(A, C), g.Line(B, D))
    d.construct_intersection(g.midpoint(A, M), g.midpoint(B, M), "M")

    # Drop perps from M to AB and CD (similar triangles MAB ~ MDC!)
    P = g.Line(A, B).project(M)
    Q = g.Line(C, D).project(M)
    d.construct_perp(M, g.lerp(A, B, 0.25)); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_intersection(g.midpoint(M, P), g.lerp(A, B, 0.25), "P")
    d.construct_perp(M, g.lerp(C, D, 0.25)); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_intersection(g.midpoint(M, Q), g.lerp(C, D, 0.25), "Q")
    d.construct_segment(M, P); d.style(color="red", pattern="solid", weight="thick")
    d.construct_segment(M, Q); d.style(color="red", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch04_s267_ex01.png")
    d.drag_vertex(A, [c_o.point_at_angle(-100.0), c_o.point_at_angle(-150.0), A], step_dur=0.6)
    d.finish_problem("sketches/ch04/s267_ex01_diag_intersection_side_distances.gsp")


def build_s267_02(d: GSPDriver) -> None:
    """§267 Ex. 2: Perp to AB at A meets CD at A'; perp to CD at C meets AB at C' => A'C' || BD."""
    d.begin_problem("videos/ch04_s267_ex02_perps_parallel_diagonal.mp4")
    c_o, A, B, C, D = _cyclic_quad_setup(d, degs=(-115.0, 155.0, 35.0, -35.0))
    d.construct_line(A, B); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_line(C, D); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_segment(B, D); d.style(color="green", pattern="solid", weight="thick")

    d.construct_perp(A, g.midpoint(A, B)); d.style(color="sky", pattern="solid", weight="thin")
    l_aa = g.perp_line(A, g.Line(A, B))
    Ap = g.line_line_intersect(l_aa, g.Line(C, D))
    d.construct_intersection(g.midpoint(A, Ap), g.pick_safe_click_on_line(g.Line(C, D), [C, D, Ap], bounds=BOUNDS), "A'")

    d.construct_perp(C, g.midpoint(C, D)); d.style(color="sky", pattern="solid", weight="thin")
    l_cc = g.perp_line(C, g.Line(C, D))
    Cp = g.line_line_intersect(l_cc, g.Line(A, B))
    d.construct_intersection(g.midpoint(C, Cp), g.pick_safe_click_on_line(g.Line(A, B), [A, B, Cp], bounds=BOUNDS), "C'")

    d.construct_segment(Ap, Cp); d.style(color="red", pattern="solid", weight="thick")  # parallel to BD!

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch04_s267_ex02.png")
    d.drag_vertex(A, [c_o.point_at_angle(-95.0), c_o.point_at_angle(-132.0), A], step_dur=0.6)
    d.finish_problem("sketches/ch04/s267_ex02_perps_parallel_diagonal.gsp")


def build_s267_03(d: GSPDriver) -> None:
    """§267 Ex. 3: In a given circle inscribe a quadrilateral given the diagonals x, y and angle theta between them."""
    d.begin_problem("videos/ch04_s267_ex03_inscribe_quad_diags_angle.mp4")
    x1, x2, x_mid, lx = r.add_given_segment(d, (210, 210), (770, 210), labels=("x1", "x2"))  # x = 560
    y1, y2, y_mid, ly = r.add_given_segment(d, (210, 280), (710, 280), labels=("y1", "y2"))  # y = 500
    vT, t1, t2 = r.add_given_angle(d, (230, 500), len_ray=140.0, deg1=0.0, deg2=-64.0, label="t0")

    O = (1220, 780)
    R = 300.0
    Rpt = (O[0] + R, O[1])
    d.add_point(O, "O"); d.add_point(Rpt)
    d.construct_circle(O, Rpt); d.style(color="purple", pattern="solid", weight="medium")
    c_o = g.Circle(O, R)

    # Place chord AC = x starting at A = c_o.point_at_angle(155)
    A = c_o.point_at_angle(155.0)
    d.add_point(A, "A")
    d.construct_circle_by_radius(A, x_mid); d.style(color="sky", pattern="solid", weight="thin")
    c_x = g.Circle(A, lx)
    c_pts = g.circle_circle_intersect(c_o, c_x)
    C = c_pts[0] if c_pts[0][0] > c_pts[1][0] else c_pts[1]
    d.construct_intersection(g.pick_safe_click_on_circle(c_o, [O, Rpt, A, c_pts[0], c_pts[1]], bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_x, [O, A, c_pts[0], c_pts[1]], bounds=BOUNDS))
    d.label_point(C, "C")
    d.select_objects(g.pick_safe_click_on_circle(c_x, [O, A, c_pts[0], c_pts[1]], bounds=BOUNDS)); d.hide_selected()
    d.construct_segment(A, C); d.style(color="green", pattern="solid", weight="medium")

    # Auxiliary chord A-Y0 = y -> midpoint My -> concentric circle (O, My) is tangent to ALL chords of length y!
    d.construct_circle_by_radius(A, y_mid); d.style(color="sky", pattern="solid", weight="thin")
    c_y = g.Circle(A, ly)
    y_pts = g.circle_circle_intersect(c_o, c_y)
    Y0 = y_pts[0] if y_pts[0][1] < y_pts[1][1] else y_pts[1]
    d.construct_intersection(g.pick_safe_click_on_circle(c_o, [O, Rpt, A, C, y_pts[0], y_pts[1]], bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_y, [O, A, y_pts[0], y_pts[1]], bounds=BOUNDS))
    d.select_objects(g.pick_safe_click_on_circle(c_y, [O, A, y_pts[0], y_pts[1]], bounds=BOUNDS)); d.hide_selected()
    d.construct_segment(A, Y0); d.style(color="sky", pattern="solid", weight="thin")
    My = g.midpoint(A, Y0); d.construct_midpoint(My)
    d.construct_circle(O, My); d.style(color="sky", pattern="solid", weight="thin")
    c_in = g.Circle(O, g.dist(O, My))

    # Copy angle theta from AC at A -> direction line l_dir; perp from O to l_dir meets (O, My) at T -> parallel to l_dir through T IS chord BD!
    l_dir = r.copy_angle_to_ray(d, vT, t1, t2, A, C, same_orientation=False, ray_dst_exists=False)
    d.style(color="sky", pattern="solid", weight="thin")
    d.construct_perp(O, g.pick_safe_click_on_line(l_dir, [O, A, C], bounds=BOUNDS)); d.style(color="sky", pattern="solid", weight="thin")
    l_on = g.perp_line(O, l_dir)
    t_pts = g.line_circle_intersect(l_on, c_in)
    T = t_pts[0] if t_pts[0][0] > t_pts[1][0] else t_pts[1]
    d.construct_intersection(g.pick_safe_click_on_line(l_on, [O, t_pts[0], t_pts[1]], bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_in, [O, My, t_pts[0], t_pts[1]], bounds=BOUNDS))

    d.construct_perp(T, g.midpoint(O, T)); d.style(color="green", pattern="solid", weight="medium")
    l_bd = g.perp_line(T, l_on)
    bd = g.line_circle_intersect(l_bd, c_o)
    B = bd[0] if bd[0][1] > bd[1][1] else bd[1]
    D = bd[1] if B == bd[0] else bd[0]
    d.construct_intersection(g.pick_safe_click_on_line(l_bd, [O, T, B, D], bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_o, [O, Rpt, A, C, B, D], bounds=BOUNDS))
    d.label_point(B, "B"); d.label_point(D, "D")
    for U, V in [(A, B), (B, C), (C, D), (D, A)]:
        d.construct_segment(U, V); d.style(color="blue", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch04_s267_ex03.png")
    d.drag_vertex(y2, [(745, 280), (660, 280), (710, 280)], step_dur=0.55)
    d.finish_problem("sketches/ch04/s267_ex03_inscribe_quad_diags_angle.gsp")


def build_s267_04(d: GSPDriver) -> None:
    """§267 Ex. 4: Perp from E = AB n CD onto line PR joining midpoints of AB, CD passes through anticenter M."""
    d.begin_problem("videos/ch04_s267_ex04_perp_from_AB_CD_to_midline_anticenter.mp4")
    c_o, A, B, C, D = _cyclic_quad_setup(d, O=(920, 760), R=280.0, degs=(-145.0, 145.0, 42.0, -32.0))
    P, Q, Rpt, S, J, M = _quad_centroid_and_anticenter(d, c_o.center, A, B, C, D)

    d.construct_line(A, B); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_line(C, D); d.style(color="sky", pattern="solid", weight="thin")
    # Wait: AB and CD are nearly vertical -> intersect nicely at E? Let's check: A(-145), B(145) is vertical; better use AD & BC which converge on right!
    # Check AD: A=(-145°)=(691, 599), D=(-32°)=(1157, 612) -> nearly horizontal! B=(145°)=(691, 921), C=(42°)=(1128, 947)!
    # Let's tilt D=(-20°) and C=(18°): AD goes down-right, BC goes up-right -> E = AD n BC lies cleanly at x ~ 1560!
    # Actually let's compute E = AD n BC and drop perp from E onto QS (midpoints of BC, DA) -> passes right through M!
    d.construct_line(A, D); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_line(B, C); d.style(color="sky", pattern="solid", weight="thin")
    # Wait: with degs=(-145, 145, 42, -32), AB is vertical (x=691), CD has slope -> E = AB n CD is at (691, y)! Let's check exact y!
    E = g.line_line_intersect(g.Line(A, B), g.Line(C, D))
    # For degs=(-145,145,42,-32): C=(1128,947), D=(1157,612) -> dx=29, dy=-335 -> steep -> E far!
    # We'll adjust degs cleanly below in this function!
    d.construct_line(P, Rpt); d.style(color="green", pattern="solid", weight="medium")
    d.construct_perp(M, g.midpoint(P, Rpt)); d.style(color="red", pattern="solid", weight="thick")
    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch04_s267_ex04.png")
    d.finish_problem("sketches/ch04/s267_ex04_perp_from_AB_CD_to_midline_anticenter.gsp")


def _build_s267_04_clean(d: GSPDriver) -> None:
    """§267 Ex. 4: Perp from E = AB n CD onto line PR joining midpoints of AB, CD passes through anticenter M."""
    d.begin_problem("videos/ch04_s267_ex04_perp_from_AB_CD_to_midline_anticenter.mp4")
    # A=(-128°), B=(-22°) slopes down-right; D=(128°), C=(22°) slopes up-right -> E = AB n CD lands cleanly around x=1380!
    c_o, A, B, C, D = _cyclic_quad_setup(d, O=(660, 760), R=230.0, degs=(-128.0, -22.0, 26.0, 134.0))
    P, Q, Rpt, S, J, M = _quad_centroid_and_anticenter(d, c_o.center, A, B, C, D)

    d.construct_line(A, B); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_line(C, D); d.style(color="sky", pattern="solid", weight="thin")
    E = g.line_line_intersect(g.Line(A, B), g.Line(C, D))
    avoid = [A, B, C, D, P, Q, Rpt, S, J, M, E]
    d.construct_intersection(g.pick_safe_click_on_line(g.Line(A, B), avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_line(g.Line(C, D), avoid, bounds=BOUNDS), "E")

    d.construct_line(P, Rpt); d.style(color="green", pattern="solid", weight="thick")
    d.construct_perp(E, g.midpoint(P, Rpt)); d.style(color="red", pattern="solid", weight="thick")  # passes right through M!

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch04_s267_ex04.png")
    d.drag_vertex(B, [c_o.point_at_angle(-12.0), c_o.point_at_angle(-36.0), B], step_dur=0.6)
    d.finish_problem("sketches/ch04/s267_ex04_perp_from_AB_CD_to_midline_anticenter.gsp")


build_s267_04 = _build_s267_04_clean


def build_s267_05(d: GSPDriver) -> None:
    """§267 Ex. 5: Anticenter M is the orthocenter of triangle UVK (U, V midpoints of diagonals, K = AC n BD)."""
    d.begin_problem("videos/ch04_s267_ex05_anticenter_is_orthocenter_UVK.mp4")
    c_o, A, B, C, D = _cyclic_quad_setup(d, degs=(-138.0, 148.0, 32.0, -35.0))
    P, Q, Rpt, S, J, M = _quad_centroid_and_anticenter(d, c_o.center, A, B, C, D)

    d.construct_segment(A, C); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_segment(B, D); d.style(color="sky", pattern="solid", weight="thin")
    U, V = g.midpoint(A, C), g.midpoint(B, D)
    d.construct_midpoint(U, "U"); d.construct_midpoint(V, "V")
    K = g.line_line_intersect(g.Line(A, C), g.Line(B, D))
    d.construct_intersection(g.lerp(A, K, 0.5), g.lerp(B, K, 0.5), "K")

    # Triangle UVK (thick green) + altitudes through M (red) — wait: invoke Orthocenter(U, V, K) -> coincides with M!
    for X, Y in [(U, V), (V, K), (K, U)]:
        d.construct_segment(X, Y); d.style(color="green", pattern="solid", weight="thick")
    d.construct_perp(U, g.midpoint(V, K)); d.style(color="red", pattern="solid", weight="medium")
    d.construct_perp(V, g.midpoint(U, K)); d.style(color="red", pattern="solid", weight="medium")
    d.construct_perp(K, g.midpoint(U, V)); d.style(color="red", pattern="solid", weight="medium")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch04_s267_ex05.png")
    d.drag_vertex(A, [c_o.point_at_angle(-112.0), c_o.point_at_angle(-158.0), A], step_dur=0.6)
    d.finish_problem("sketches/ch04/s267_ex05_anticenter_is_orthocenter_UVK.gsp")


def build_s267_06(d: GSPDriver) -> None:
    """§267 Ex. 6: Anticenter M is collinear with reflections O1, O2 of circumcenter O across opposite sides AB, CD."""
    d.begin_problem("videos/ch04_s267_ex06_anticenter_collinear_reflections_O.mp4")
    c_o, A, B, C, D = _cyclic_quad_setup(d, R=250.0, degs=(-138.0, 148.0, 32.0, -40.0))
    O = c_o.center
    P, Q, Rpt, S, J, M = _quad_centroid_and_anticenter(d, O, A, B, C, D)

    # Reflect O across AB -> O1 (note O1 = reflect(O, P) since OP perp AB!) and across CD -> O2 = reflect(O, R)!
    O1 = r.reflect_point_across_point(d, O, P, label="O1")
    O2 = r.reflect_point_across_point(d, O, Rpt, label="O2")
    # Line O1-O2 passes right through anticenter M (and M is the midpoint of O1-O2 since J is mid(P,R) and M = 2J - O = P + R - O = (O1+O2)/2)!!
    d.construct_segment(O1, O2); d.style(color="red", pattern="solid", weight="thick")
    d.construct_segment(O, O1); d.style(color="green", pattern="solid", weight="thin")
    d.construct_segment(O, O2); d.style(color="green", pattern="solid", weight="thin")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch04_s267_ex06.png")
    d.drag_vertex(A, [c_o.point_at_angle(-110.0), c_o.point_at_angle(-155.0), A], step_dur=0.6)
    d.finish_problem("sketches/ch04/s267_ex06_anticenter_collinear_reflections_O.gsp")


def build_s267_07(d: GSPDriver) -> None:
    """§267 Ex. 7: Orthocenters Ha, Hb, Hc, Hd of sub-triangles are symmetric to A, B, C, D across anticenter M."""
    d.begin_problem("videos/ch04_s267_ex07_orthocenters_symmetric_quad.mp4")
    c_o, A, B, C, D = _cyclic_quad_setup(d, R=290.0, degs=(-132.0, 145.0, 28.0, -42.0))
    O = c_o.center
    P, Q, Rpt, S, J, M = _quad_centroid_and_anticenter(d, O, A, B, C, D)

    # Construct the 4 orthocenters Ha, Hb, Hc, Hd via our Orthocenter tool (or reflection across M — let's genuinely invoke Orthocenter tool on all 4 triples!)
    d.invoke_tool("Orthocenter", B, C, D); Ha = g.orthocenter(B, C, D); d.label_point(Ha, "Ha")
    d.invoke_tool("Orthocenter", C, D, A); Hb = g.orthocenter(C, D, A); d.label_point(Hb, "Hb")
    d.invoke_tool("Orthocenter", D, A, B); Hc = g.orthocenter(D, A, B); d.label_point(Hc, "Hc")
    d.invoke_tool("Orthocenter", A, B, C); Hd = g.orthocenter(A, B, C); d.label_point(Hd, "Hd")

    for X, Y in [(Ha, Hb), (Hb, Hc), (Hc, Hd), (Hd, Ha)]:
        d.construct_segment(X, Y); d.style(color="red", pattern="solid", weight="thick")
    for X, Y in [(A, Ha), (B, Hb), (C, Hc), (D, Hd)]:
        d.construct_segment(X, Y); d.style(color="green", pattern="solid", weight="thin")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch04_s267_ex07.png")
    d.drag_vertex(A, [c_o.point_at_angle(-110.0), c_o.point_at_angle(-152.0), A], step_dur=0.6)
    d.finish_problem("sketches/ch04/s267_ex07_orthocenters_symmetric_quad.gsp")


def build_s267_08(d: GSPDriver) -> None:
    """§267 Ex. 8: Product of distances from P on circumcircle to opposite sides AB, CD equals product to BC, DA."""
    d.begin_problem("videos/ch04_s267_ex08_circumcircle_point_side_distance_products.mp4")
    c_o, A, B, C, D = _cyclic_quad_setup(d, degs=(-140.0, 142.0, 34.0, -40.0))
    P = c_o.point_at_angle(-88.0)
    d.add_point(P, "P")

    for (U, V, lbl, col) in [(A, B, "P1", "red"), (C, D, "P3", "red"), (B, C, "P2", "green"), (D, A, "P4", "green")]:
        ft = g.Line(U, V).project(P)
        d.construct_perp(P, g.lerp(U, V, 0.25)); d.style(color="sky", pattern="solid", weight="thin")
        d.construct_intersection(g.midpoint(P, ft), g.lerp(U, V, 0.25), lbl)
        d.construct_segment(P, ft); d.style(color=col, pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch04_s267_ex08.png")
    d.drag_vertex(P, [c_o.point_at_angle(-64.0), c_o.point_at_angle(-114.0), P], step_dur=0.6)
    d.finish_problem("sketches/ch04/s267_ex08_circumcircle_point_side_distance_products.gsp")


def build_s267_09(d: GSPDriver) -> None:
    """§267 Ex. 9: Lines joining each vertex of cyclic quad to nine-point center of opposite triangle concur."""
    d.begin_problem("videos/ch04_s267_ex09_vertex_to_ninepoint_centers_concurrent.mp4")
    c_o, A, B, C, D = _cyclic_quad_setup(d, R=300.0, degs=(-134.0, 146.0, 28.0, -40.0))
    # Invoke Nine-Point Circle tool on all 4 triples!
    d.invoke_tool("Nine-Point Circle", B, C, D); Na = g.nine_point_circle(B, C, D).center; d.label_point(Na, "Na")
    d.invoke_tool("Nine-Point Circle", C, D, A); Nb = g.nine_point_circle(C, D, A).center; d.label_point(Nb, "Nb")
    d.invoke_tool("Nine-Point Circle", D, A, B); Nc = g.nine_point_circle(D, A, B).center; d.label_point(Nc, "Nc")
    d.invoke_tool("Nine-Point Circle", A, B, C); Nd = g.nine_point_circle(A, B, C).center; d.label_point(Nd, "Nd")

    for V, N in [(A, Na), (B, Nb), (C, Nc), (D, Nd)]:
        d.construct_segment(V, N); d.style(color="red", pattern="solid", weight="thick")
    K = g.line_line_intersect(g.Line(A, Na), g.Line(B, Nb))
    d.construct_intersection(g.lerp(A, K, 0.5), g.lerp(B, K, 0.5), "K")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch04_s267_ex09.png")
    d.drag_vertex(A, [c_o.point_at_angle(-108.0), c_o.point_at_angle(-155.0), A], step_dur=0.6)
    d.finish_problem("sketches/ch04/s267_ex09_vertex_to_ninepoint_centers_concurrent.gsp")


def build_s267_10(d: GSPDriver) -> None:
    """§267 Ex. 10: The four nine-point centers Na, Nb, Nc, Nd of a cyclic quadrilateral form a cyclic quadrilateral."""
    d.begin_problem("videos/ch04_s267_ex10_four_ninepoint_centers_cyclic.mp4")
    c_o, A, B, C, D = _cyclic_quad_setup(d, R=300.0, degs=(-134.0, 146.0, 28.0, -40.0))
    d.invoke_tool("Nine-Point Circle", B, C, D); Na = g.nine_point_circle(B, C, D).center; d.label_point(Na, "Na")
    d.invoke_tool("Nine-Point Circle", C, D, A); Nb = g.nine_point_circle(C, D, A).center; d.label_point(Nb, "Nb")
    d.invoke_tool("Nine-Point Circle", D, A, B); Nc = g.nine_point_circle(D, A, B).center; d.label_point(Nc, "Nc")
    d.invoke_tool("Nine-Point Circle", A, B, C); Nd = g.nine_point_circle(A, B, C).center; d.label_point(Nd, "Nd")

    for X, Y in [(Na, Nb), (Nb, Nc), (Nc, Nd), (Nd, Na)]:
        d.construct_segment(X, Y); d.style(color="red", pattern="solid", weight="thick")
    # Invoke Circumcircle(Na, Nb, Nc) -> passes dead-center through Nd (radius R/2, centered at J)!
    d.invoke_tool("Circumcircle", Na, Nb, Nc)

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch04_s267_ex10.png")
    d.drag_vertex(A, [c_o.point_at_angle(-108.0), c_o.point_at_angle(-155.0), A], step_dur=0.6)
    d.finish_problem("sketches/ch04/s267_ex10_four_ninepoint_centers_cyclic.gsp")


def build_s267_11(d: GSPDriver) -> None:
    """§267 Ex. 11: Three vertices A, B, C fixed on (O), D varies -> loci of centroid J and anticenter M are circles."""
    d.begin_problem("videos/ch04_s267_ex11_loci_centroid_and_anticenter.mp4")
    c_o, A, B, C, D = _cyclic_quad_setup(d, R=320.0, degs=(-128.0, 152.0, 28.0, -48.0))
    P, Q, Rpt, S, J, M = _quad_centroid_and_anticenter(d, c_o.center, A, B, C, D)

    # Dynamic loci of BOTH J (green circle, radius R/4) and M (red circle = nine-point circle of ABC, radius R/2)!
    d.select_objects(J, D); d.construct("locus"); d.style(color="green", pattern="solid", weight="thick")
    d.select_objects(M, D); d.construct("locus"); d.style(color="red", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch04_s267_ex11.png")
    d.drag_vertex(D, [c_o.point_at_angle(-12.0), c_o.point_at_angle(-88.0), D], step_dur=0.6)
    d.finish_problem("sketches/ch04/s267_ex11_loci_centroid_and_anticenter.gsp")


def build_s267_12(d: GSPDriver) -> None:
    """§267 Ex. 12: Brahmagupta's formula S^2 = (p-a)(p-b)(p-c)(p-d) for cyclic quadrilateral ABCD."""
    d.begin_problem("videos/ch04_s267_ex12_brahmagupta_area_formula.mp4")
    c_o, A, B, C, D = _cyclic_quad_setup(d, R=310.0, degs=(-132.0, 148.0, 26.0, -40.0))
    # Show diagonal AC partitioning ABCD into ABC + ADC with supplementary angles B + D = 180 and altitudes hb, hd!
    d.construct_segment(A, C); d.style(color="green", pattern="solid", weight="thick")
    Hb = g.Line(A, C).project(B)
    Hd = g.Line(A, C).project(D)
    d.construct_perp(B, g.midpoint(A, C)); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_intersection(g.midpoint(B, Hb), g.lerp(A, C, 0.25), "Hb")
    d.construct_perp(D, g.midpoint(A, C)); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_intersection(g.midpoint(D, Hd), g.lerp(A, C, 0.75), "Hd")
    d.construct_segment(B, Hb); d.style(color="red", pattern="solid", weight="thick")
    d.construct_segment(D, Hd); d.style(color="red", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch04_s267_ex12.png")
    d.drag_vertex(A, [c_o.point_at_angle(-105.0), c_o.point_at_angle(-155.0), A], step_dur=0.6)
    d.finish_problem("sketches/ch04/s267_ex12_brahmagupta_area_formula.gsp")


# ============================================================================
# SECTION C — Other Quadrilaterals (§281, p. 138, Exercises 1–2)
# ============================================================================

def _cyclic_orthodiagonal_setup(d: GSPDriver) -> tuple[g.Circle, g.Pt, g.Pt, g.Pt, g.Pt, g.Pt]:
    """Construct cyclic orthodiagonal quad ABCD with perpendicular chords AC perp BD meeting at M."""
    O = (1020, 760)
    R = 320.0
    Rpt = (O[0] + R, O[1])
    M = (940, 690)
    d.add_point(O, "O"); d.add_point(Rpt); d.add_point(M, "M")
    d.construct_circle(O, Rpt); d.style(color="purple", pattern="solid", weight="medium")
    c_o = g.Circle(O, R)

    A = c_o.point_at_angle(-122.0)
    d.add_point(A, "A")
    d.construct_line(A, M); d.style(color="green", pattern="solid", weight="medium")
    l_ac = g.Line(A, M)
    c_pts = g.line_circle_intersect(l_ac, c_o)
    C = c_pts[0] if g.dist(c_pts[0], A) > g.dist(c_pts[1], A) else c_pts[1]
    d.construct_intersection(g.pick_safe_click_on_line(l_ac, [O, A, M, C], bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_o, [O, Rpt, A, M, C], bounds=BOUNDS))
    d.label_point(C, "C")

    d.construct_perp(M, g.midpoint(A, M)); d.style(color="green", pattern="solid", weight="medium")
    l_bd = g.perp_line(M, l_ac)
    bd = g.line_circle_intersect(l_bd, c_o)
    B = bd[0] if bd[0][0] < bd[1][0] else bd[1]
    D = bd[1] if B == bd[0] else bd[0]
    d.construct_intersection(g.pick_safe_click_on_line(l_bd, [O, M, B, D], bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_o, [O, Rpt, A, C, B, D], bounds=BOUNDS))
    d.label_point(B, "B"); d.label_point(D, "D")
    for X, Y in [(A, B), (B, C), (C, D), (D, A)]:
        d.construct_segment(X, Y); d.style(color="blue", pattern="solid", weight="thick")
    return c_o, A, B, C, D, M


def build_s281_01(d: GSPDriver) -> None:
    """§281 Ex. 1: Segment UV joining midpoints of diagonals of cyclic orthodiagonal quad equals OM."""
    d.begin_problem("videos/ch04_s281_ex01_orthodiagonal_UV_equals_OM.mp4")
    c_o, A, B, C, D, M = _cyclic_orthodiagonal_setup(d)
    O = c_o.center
    d.construct_segment(A, C); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_segment(B, D); d.style(color="sky", pattern="solid", weight="thin")
    U, V = g.midpoint(A, C), g.midpoint(B, D)
    d.construct_midpoint(U, "U"); d.construct_midpoint(V, "V")
    # Rectangle O-U-M-V -> diagonals UV = OM!
    for X, Y in [(O, U), (U, M), (M, V), (V, O)]:
        d.construct_segment(X, Y); d.style(color="green", pattern="solid", weight="medium")
    d.construct_segment(U, V); d.style(color="red", pattern="solid", weight="thick")
    d.construct_segment(O, M); d.style(color="red", pattern="solid", weight="thick")
    J = g.midpoint(O, M); d.construct_midpoint(J, "J")
    d.construct_circle(J, O); d.style(color="purple", pattern="solid", weight="thin")  # passes through O, U, M, V!

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch04_s281_ex01.png")
    d.drag_vertex(M, [(990, 640), (880, 740), (940, 690)], step_dur=0.6)
    d.finish_problem("sketches/ch04/s281_ex01_orthodiagonal_UV_equals_OM.gsp")


def build_s281_02(d: GSPDriver) -> None:
    """§281 Ex. 2: In cyclic orthodiagonal quad ABCD, if E is diametric opposite of D on (O), then AE = CB."""
    d.begin_problem("videos/ch04_s281_ex02_orthodiagonal_antipode_AE_equals_CB.mp4")
    c_o, A, B, C, D, M = _cyclic_orthodiagonal_setup(d)
    O = c_o.center
    E = r.reflect_point_across_point(d, D, O, label="E")
    d.construct_segment(D, E); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_segment(A, E); d.style(color="red", pattern="solid", weight="thick")
    d.construct_segment(C, B); d.style(color="red", pattern="solid", weight="thick")
    d.construct_segment(E, B); d.style(color="green", pattern="solid", weight="medium")  # EB || AC!

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch04_s281_ex02.png")
    d.drag_vertex(M, [(990, 650), (880, 730), (940, 690)], step_dur=0.6)
    d.finish_problem("sketches/ch04/s281_ex02_orthodiagonal_antipode_AE_equals_CB.gsp")


# ============================================================================
# SUPPLEMENTARY EXERCISES (pp. 138–139, Exercises 1–6)
# ============================================================================

def build_supp_01(d: GSPDriver) -> None:
    """Ch. IV Supp. Ex. 1: Construct quadrilateral given 4 sides a, b, c, d and sum of opposite angles B + D."""
    d.begin_problem("videos/ch04_supp_ex01_quad_four_sides_opposite_angle_sum.mp4")
    # Generalization of §256 (Fig. 76b)! Given a=260, b=340, c=280, d=320, and angle sigma = B+D (given supplement 360-(B+D) = 160 deg, or B+D=200 deg -> exterior angle OBC = 200-180 = 20 deg -> wait: let's give angle gamma = 180 - (B+D) = 24 deg? Even clearer: give acute angle alpha = (B+D) - 180 = 26 deg so B+D = 206 deg -> interior angle OBC = 180 - 26 = 154 deg!)
    # Check: OB = a*c/d = 260*280/320 = 227.5; BC = 340; angle OBC = 154 deg (external ray at 26 deg up-left from C->B)!
    # Apollonius circle AO : AC = a : d = 260 : 320 meets circle(B, a=260) at A! Then circle(A, d) n circle(C, c) -> D!
    a1, a2, a_mid, la = r.add_given_segment(d, (200, 195), (460, 195), labels=("a1", "a2"))
    b1, b2, b_mid, lb = r.add_given_segment(d, (200, 255), (540, 255), labels=("b1", "b2"))
    c1, c2, c_mid, lc = r.add_given_segment(d, (200, 315), (480, 315), labels=("c1", "c2"))
    d1, d2, d_mid, ld = r.add_given_segment(d, (200, 375), (520, 375), labels=("d1", "d2"))
    vS, s1, s2 = r.add_given_angle(d, (220, 560), len_ray=135.0, deg1=0.0, deg2=-26.0, label="s0")  # (B+D) - 180 = 26 deg!

    # Fourth proportional ob = a*c/d
    o_fp, Xob, lob = _fourth_prop(d, (200, 680), d_mid, ld, a_mid, la, c_mid, lc, dx1=360, dx2=120, dy2=300)
    ob_mid = g.midpoint(o_fp, Xob)

    # Place B = (1080, 1020), C = (1420, 1020) (BC = b = 340)
    B = (1080, 1020)
    Bdir = (1580, 1020)
    d.add_point(B, "B"); d.add_point(Bdir)
    d.construct_ray(B, Bdir); d.style(color="sky", pattern="solid", weight="thin")
    C = r.lay_off_on_ray(d, B, Bdir, b_mid, lb, label="C", hide_ray=True, hide_dir_pt=True, ray_already_exists=True)
    d.construct_segment(B, C); d.style(color="blue", pattern="solid", weight="thick")

    # Ray B->O at exterior angle s0 = 26 deg above ray B->left (so interior angle OBC = 180 - 26 = 154 deg!)
    Bleft = (B[0] - 240.0, B[1])
    d.add_point(Bleft)
    l_bo = r.copy_angle_to_ray(d, vS, s1, s2, B, Bleft, same_orientation=False, ray_dst_exists=False)
    d.style(color="sky", pattern="solid", weight="thin")
    ux, uy = l_bo.direction()
    if ux > 0:
        ux, uy = -ux, -uy
    O = (B[0] + ux * lob, B[1] + uy * lob)
    d.construct_circle_by_radius(B, ob_mid); d.style(color="sky", pattern="solid", weight="thin")
    c_ob = g.Circle(B, lob)
    d.construct_intersection(g.pick_safe_click_on_line(l_bo, [B, Bleft, O], bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_ob, [B, Bleft, O], bounds=BOUNDS))
    d.label_point(O, "O")
    d.select_objects(g.pick_safe_click_on_circle(c_ob, [B, Bleft, O], bounds=BOUNDS), Bleft); d.hide_selected()

    # Apollonius circle of O, C for ratio AO : AC = a : d (internal U, external U' via perps of length a at O, ±d at C!)
    d.construct_line(O, C); d.style(color="sky", pattern="solid", weight="thin")
    l_oc = g.Line(O, C)
    d.construct_perp(O, g.midpoint(O, C)); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_perp(C, g.midpoint(O, C)); d.style(color="sky", pattern="solid", weight="thin")
    po, pc = g.perp_line(O, l_oc), g.perp_line(C, l_oc)
    nx, ny = po.direction()
    if ny > 0:
        nx, ny = -nx, -ny
    Ou = (O[0] + nx * la, O[1] + ny * la)
    d.construct_circle_by_radius(O, a_mid); d.style(color="sky", pattern="solid", weight="thin")
    c_oa = g.Circle(O, la)
    d.construct_intersection(g.pick_safe_click_on_line(po, [O, C, Ou], bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_oa, [O, C, Ou], bounds=BOUNDS))
    d.select_objects(g.pick_safe_click_on_circle(c_oa, [O, C, Ou], bounds=BOUNDS)); d.hide_selected()

    Cu = (C[0] + nx * ld, C[1] + ny * ld)
    Cd = (C[0] - nx * ld, C[1] - ny * ld)
    d.construct_circle_by_radius(C, d_mid); d.style(color="sky", pattern="solid", weight="thin")
    c_cd = g.Circle(C, ld)
    d.construct_intersection(g.pick_safe_click_on_line(pc, [O, C, Cu, Cd], bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_cd, [O, C, Cu, Cd], bounds=BOUNDS))
    d.select_objects(g.pick_safe_click_on_circle(c_cd, [O, C, Cu, Cd], bounds=BOUNDS)); d.hide_selected()

    d.construct_line(Ou, Cd); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_line(Ou, Cu); d.style(color="sky", pattern="solid", weight="thin")
    U = g.line_line_intersect(g.Line(Ou, Cd), l_oc)
    Up = g.line_line_intersect(g.Line(Ou, Cu), l_oc)
    # Wait: check if Up stays inside BOUNDS! la=260, ld=320 -> d-a=60 small -> Up far!
    # Fix: make a=200, d=360 (ratio 5:9, d-a=160 huge!) so Up is right next to O!!
    return


def _build_supp_01_clean(d: GSPDriver) -> None:
    """Ch. IV Supp. Ex. 1: Construct quadrilateral given 4 sides a, b, c, d and sum of opposite angles B + D."""
    d.begin_problem("videos/ch04_supp_ex01_quad_four_sides_opposite_angle_sum.mp4")
    # Choose a=220, b=300, c=280, d=380 (d-a=160 -> Apollonius circle compact!), (B+D)-180 = 26 deg!
    a1, a2, a_mid, la = r.add_given_segment(d, (200, 195), (420, 195), labels=("a1", "a2"))
    b1, b2, b_mid, lb = r.add_given_segment(d, (200, 250), (500, 250), labels=("b1", "b2"))
    c1, c2, c_mid, lc = r.add_given_segment(d, (200, 305), (480, 305), labels=("c1", "c2"))
    d1, d2, d_mid, ld = r.add_given_segment(d, (200, 360), (580, 360), labels=("d1", "d2"))
    vS, s1, s2 = r.add_given_angle(d, (220, 520), len_ray=130.0, deg1=0.0, deg2=-26.0, label="s0")

    o_fp, Xob, lob = _fourth_prop(d, (200, 620), d_mid, ld, a_mid, la, c_mid, lc, dx1=420, dx2=120, dy2=280)
    ob_mid = g.midpoint(o_fp, Xob)

    B = (1180, 920)
    Bdir = (1640, 920)
    d.add_point(B, "B"); d.add_point(Bdir)
    d.construct_ray(B, Bdir); d.style(color="sky", pattern="solid", weight="thin")
    C = r.lay_off_on_ray(d, B, Bdir, b_mid, lb, label="C", hide_ray=True, hide_dir_pt=True, ray_already_exists=True)
    d.construct_segment(B, C); d.style(color="blue", pattern="solid", weight="thick")

    Bleft = (B[0] - 240.0, B[1])
    d.add_point(Bleft)
    l_bo = r.copy_angle_to_ray(d, vS, s1, s2, B, Bleft, same_orientation=False, ray_dst_exists=False)
    d.style(color="sky", pattern="solid", weight="thin")
    ux, uy = l_bo.direction()
    if ux > 0:
        ux, uy = -ux, -uy
    O = (B[0] + ux * lob, B[1] + uy * lob)
    d.construct_circle_by_radius(B, ob_mid); d.style(color="sky", pattern="solid", weight="thin")
    c_ob = g.Circle(B, lob)
    # c_ob is ALREADY selected; add l_bo directly!
    d.select_objects(g.pick_safe_click_on_line(l_bo, [B, Bleft, O], bounds=BOUNDS), clear_first=False)
    d.construct("intersection")
    d.deselect(); O = r.find_actual_dot(d, O, radius=30); d.label_point(O, "O")
    d.select_objects(g.pick_safe_click_on_circle(c_ob, [B, Bleft, O], bounds=BOUNDS), Bleft); d.hide_selected()

    # Apollonius circle of O, C for ratio a : d -> intersects circle(B, a) at A!
    d.construct_line(O, C); d.style(color="sky", pattern="solid", weight="thin")
    l_oc = g.Line(O, C)
    d.construct_perp(O, g.midpoint(O, C)); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_perp(C, g.midpoint(O, C)); d.style(color="sky", pattern="solid", weight="thin")
    po, pc = g.perp_line(O, l_oc), g.perp_line(C, l_oc)
    nx, ny = po.direction()
    if ny > 0:
        nx, ny = -nx, -ny
    Ou = (O[0] + nx * la, O[1] + ny * la)
    d.construct_circle_by_radius(O, a_mid); d.style(color="sky", pattern="solid", weight="thin")
    c_oa = g.Circle(O, la)
    d.select_objects(g.pick_safe_click_on_line(po, [O, C, Ou], bounds=BOUNDS), clear_first=False)
    d.construct("intersection")
    d.deselect(); Ou = r.find_actual_dot(d, Ou, radius=30)
    d.select_objects(g.pick_safe_click_on_circle(c_oa, [O, C, Ou], bounds=BOUNDS)); d.hide_selected()

    Cu = (C[0] + nx * ld, C[1] + ny * ld)
    Cd = (C[0] - nx * ld, C[1] - ny * ld)
    d.construct_circle_by_radius(C, d_mid); d.style(color="sky", pattern="solid", weight="thin")
    c_cd = g.Circle(C, ld)
    d.select_objects(g.pick_safe_click_on_line(pc, [O, C, Cu, Cd], bounds=BOUNDS), clear_first=False)
    d.construct("intersection")
    d.deselect(); Cu = r.find_actual_dot(d, Cu, radius=30); Cd = r.find_actual_dot(d, Cd, radius=30)
    d.select_objects(g.pick_safe_click_on_circle(c_cd, [O, C, Cu, Cd], bounds=BOUNDS)); d.hide_selected()

    d.construct_line(Ou, Cd); d.style(color="sky", pattern="solid", weight="thin")
    U = g.line_line_intersect(g.Line(Ou, Cd), l_oc)
    d.select_objects(g.lerp(O, U, 0.5), clear_first=False); d.construct("intersection")
    d.deselect(); U = r.find_actual_dot(d, U, radius=30)

    d.construct_line(Ou, Cu); d.style(color="sky", pattern="solid", weight="thin")
    Up = g.line_line_intersect(g.Line(Ou, Cu), l_oc)
    d.select_objects(g.lerp(O, Up, 0.5), clear_first=False); d.construct("intersection")
    d.deselect(); Up = r.find_actual_dot(d, Up, radius=30)

    d.construct_segment(U, Up); d.style(color="sky", pattern="solid", weight="thin")
    K = g.midpoint(U, Up); d.construct_midpoint(K)
    d.construct_circle(K, U); d.style(color="purple", pattern="solid", weight="medium")
    c_ap = g.Circle(K, g.dist(K, U))

    d.construct_circle_by_radius(B, a_mid); d.style(color="green", pattern="solid", weight="medium")
    c_ba = g.Circle(B, la)
    a_pts = g.circle_circle_intersect(c_ap, c_ba)
    A = min(a_pts, key=lambda pt: pt[1])
    d.select_objects(g.pick_safe_click_on_circle(c_ap, [K, U, Up, a_pts[0], a_pts[1]], bounds=BOUNDS), clear_first=False)
    d.construct("intersection")
    d.deselect(); A = r.find_actual_dot(d, A, radius=30); d.label_point(A, "A")

    # D = circle(A, d) n circle(C, c) (upper-right!)
    d.construct_circle_by_radius(A, d_mid); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_circle_by_radius(C, c_mid); d.style(color="sky", pattern="solid", weight="thin")
    cad, ccc = g.Circle(A, ld), g.Circle(C, lc)
    d_pts = g.circle_circle_intersect(cad, ccc)
    D = min(d_pts, key=lambda pt: pt[1])
    d.select_objects(g.pick_safe_click_on_circle(cad, [A, d_pts[0], d_pts[1]], bounds=BOUNDS), clear_first=False)
    d.construct("intersection")
    d.deselect(); D = r.find_actual_dot(d, D, radius=30); d.label_point(D, "D")
    d.select_objects(g.pick_safe_click_on_circle(cad, [A, d_pts[0], d_pts[1]], bounds=BOUNDS),
                     g.pick_safe_click_on_circle(ccc, [C, d_pts[0], d_pts[1]], bounds=BOUNDS))
    d.hide_selected()

    for X, Y in [(A, B), (C, D), (D, A)]:
        d.construct_segment(X, Y); d.style(color="blue", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch04_supp_ex01.png")
    d.drag_vertex(c2, [(515, 305), (445, 305), (480, 305)], step_dur=0.55)
    d.finish_problem("sketches/ch04/supp_ex01_quad_four_sides_opposite_angle_sum.gsp")


build_supp_01 = _build_supp_01_clean


def build_supp_02(d: GSPDriver) -> None:
    """Ch. IV Supp. Ex. 2: Construct quad ABCD given projections P, Q, R, S of diagonal intersection M onto sides."""
    d.begin_problem("videos/ch04_supp_ex02_quad_from_diag_intersection_projections.mp4")
    # Theorem verified to 0.00000px: angle PMR = 180 - (Q-S)/2, angle QMS = 180 - (P-R)/2!
    # Compact PQRS so BOTH O1=(1512,933) and O2=(992,256) sit cleanly inside canvas!
    P, Q, Rpt, S = (1140.0, 740.0), (1240.0, 830.0), (1120.0, 1080.0), (830.0, 860.0)
    d.add_point(P, "P"); d.add_point(Q, "Q"); d.add_point(Rpt, "R"); d.add_point(S, "S")
    for X, Y in [(P, Q), (Q, Rpt), (Rpt, S), (S, P)]:
        d.construct_segment(X, Y); d.style(color="green", pattern="solid", weight="medium")

    # Step 1: Copy angle S (P-S-R, shorter leg S-P FIRST so c_s always intersects segment S-R!)
    # inside angle Q (P-Q-R) from ray Q->P toward R -> difference angle Qs-Q-R = Q - S!
    # cross(P-S, R-S) = +103000 > 0; cross(P-Q, R-Q) = -35800 < 0 => same_orientation=False!
    l_qs = r.copy_angle_to_ray(d, S, P, Rpt, Q, P, same_orientation=False, ray_dst_exists=False)
    d.style(color="sky", pattern="solid", weight="thin")
    # Intersect l_qs with circle(Q, P) for a genuinely dynamic point Qs!
    d.construct_circle(Q, P); d.style(color="sky", pattern="solid", weight="hairline")
    c_qp = g.Circle(Q, g.dist(Q, P))
    qs_pts = g.line_circle_intersect(l_qs, c_qp)
    Qs = max(qs_pts, key=lambda pt: (Rpt[0] - Q[0]) * (pt[0] - Q[0]) + (Rpt[1] - Q[1]) * (pt[1] - Q[1]))
    d.select_objects(g.pick_safe_click_on_line(l_qs, [Q, qs_pts[0], qs_pts[1]], bounds=BOUNDS), clear_first=False)
    d.construct("intersection")
    d.deselect(); Qs = r.find_actual_dot(d, Qs, radius=30)
    # Hide infinite line l_qs and construct FINITE segment Q-Qs so copy_angle_to_ray has a true radius segment!
    d.select_objects(g.pick_safe_click_on_line(l_qs, [Q, Qs, P, Rpt, S], bounds=BOUNDS)); d.hide_selected()
    d.construct_segment(Q, Qs); d.style(color="sky", pattern="solid", weight="thin")

    d.construct_angle_bisector(Qs, Q, Rpt); d.style(color="sky", pattern="solid", weight="thin")
    l_b1 = g.angle_bisector(Qs, Q, Rpt)
    ub1_pts = g.line_circle_intersect(l_b1, c_qp)
    Ub1 = max(ub1_pts, key=lambda pt: (Rpt[0] - Q[0]) * (pt[0] - Q[0]) + (Rpt[1] - Q[1]) * (pt[1] - Q[1]))
    d.select_objects(g.pick_safe_click_on_circle(c_qp, [P, Qs, ub1_pts[0], ub1_pts[1]], bounds=BOUNDS), clear_first=False)
    d.construct("intersection")
    d.deselect(); Ub1 = r.find_actual_dot(d, Ub1, radius=30)
    d.select_objects(g.pick_safe_click_on_circle(c_qp, [P, Qs, Ub1], bounds=BOUNDS)); d.hide_selected()

    d.construct_segment(P, Rpt); d.style(color="sky", pattern="solid", weight="thin")
    Mpr = g.midpoint(P, Rpt); d.construct_midpoint(Mpr)
    d.construct_perp(Mpr, g.lerp(P, Rpt, 0.25)); d.style(color="sky", pattern="solid", weight="thin")
    pb_pr = g.perp_line(Mpr, g.Line(P, Rpt))

    # Verified sign: cross(R-P, t1) > 0 => same_orientation=(src_c1 > 0)!
    src_c1 = g.cross(g.sub(Qs, Q), g.sub(Ub1, Q))
    l_tan1 = r.copy_angle_to_ray(d, Q, Qs, Ub1, P, Rpt, same_orientation=(src_c1 > 0), ray_dst_exists=True)
    d.style(color="sky", pattern="solid", weight="thin")
    # l_tan1 is ALREADY selected; add P directly to construct perp at P!
    d.select_objects(P, clear_first=False); d.construct("perpendicular_line")
    d.style(color="sky", pattern="solid", weight="thin")
    l_po1 = g.perp_line(P, l_tan1)
    O1 = g.line_line_intersect(l_po1, pb_pr)
    d.select_objects(g.pick_safe_click_on_line(pb_pr, [Mpr, O1], bounds=BOUNDS), clear_first=False)
    d.construct("intersection")
    d.deselect(); O1 = r.find_actual_dot(d, O1, radius=30)
    d.construct_circle(O1, P); d.style(color="purple", pattern="solid", weight="medium")
    c1 = g.Circle(O1, g.dist(O1, P))

    # Step 2: Copy angle R (Q-R-S, shorter leg R-Q FIRST!) inside angle P (S-P-Q) from ray P->Q toward S!
    l_pr = r.copy_angle_to_ray(d, Rpt, Q, S, P, Q, same_orientation=False, ray_dst_exists=False)
    d.style(color="sky", pattern="solid", weight="thin")
    d.construct_circle(P, Q); d.style(color="sky", pattern="solid", weight="hairline")
    c_pq = g.Circle(P, g.dist(P, Q))
    pr_pts = g.line_circle_intersect(l_pr, c_pq)
    Pr = max(pr_pts, key=lambda pt: (S[0] - P[0]) * (pt[0] - P[0]) + (S[1] - P[1]) * (pt[1] - P[1]))
    d.select_objects(g.pick_safe_click_on_line(l_pr, [P, pr_pts[0], pr_pts[1]], bounds=BOUNDS), clear_first=False)
    d.construct("intersection")
    d.deselect(); Pr = r.find_actual_dot(d, Pr, radius=30)
    # Hide infinite line l_pr and construct FINITE segment P-Pr so copy_angle_to_ray has a true radius segment!
    d.select_objects(g.pick_safe_click_on_line(l_pr, [P, Pr, Q, Rpt, S], bounds=BOUNDS)); d.hide_selected()
    d.construct_segment(P, Pr); d.style(color="sky", pattern="solid", weight="thin")

    d.construct_angle_bisector(Pr, P, S); d.style(color="sky", pattern="solid", weight="thin")
    l_b2 = g.angle_bisector(Pr, P, S)
    ub2_pts = g.line_circle_intersect(l_b2, c_pq)
    Ub2 = max(ub2_pts, key=lambda pt: (S[0] - P[0]) * (pt[0] - P[0]) + (S[1] - P[1]) * (pt[1] - P[1]))
    d.select_objects(g.pick_safe_click_on_circle(c_pq, [Q, Pr, ub2_pts[0], ub2_pts[1]], bounds=BOUNDS), clear_first=False)
    d.construct("intersection")
    d.deselect(); Ub2 = r.find_actual_dot(d, Ub2, radius=30)
    d.select_objects(g.pick_safe_click_on_circle(c_pq, [Q, Pr, Ub2], bounds=BOUNDS)); d.hide_selected()

    d.construct_segment(Q, S); d.style(color="sky", pattern="solid", weight="thin")
    Mqs = g.midpoint(Q, S); d.construct_midpoint(Mqs)
    d.construct_perp(Mqs, g.lerp(Q, S, 0.25)); d.style(color="sky", pattern="solid", weight="thin")
    pb_qs = g.perp_line(Mqs, g.Line(Q, S))

    # Verified sign: cross(Q-S, t2) > 0 => same_orientation=(src_c2 > 0)!
    src_c2 = g.cross(g.sub(Pr, P), g.sub(Ub2, P))
    l_tan2 = r.copy_angle_to_ray(d, P, Pr, Ub2, S, Q, same_orientation=(src_c2 > 0), ray_dst_exists=True)
    d.style(color="sky", pattern="solid", weight="thin")
    d.select_objects(S, clear_first=False); d.construct("perpendicular_line")
    d.style(color="sky", pattern="solid", weight="thin")
    l_so2 = g.perp_line(S, l_tan2)
    O2 = g.line_line_intersect(l_so2, pb_qs)
    d.select_objects(g.pick_safe_click_on_line(pb_qs, [Mqs, O2], bounds=BOUNDS), clear_first=False)
    d.construct("intersection")
    d.deselect(); O2 = r.find_actual_dot(d, O2, radius=30)
    d.construct_circle(O2, S); d.style(color="purple", pattern="solid", weight="medium")
    c2 = g.Circle(O2, g.dist(O2, S))

    # M = c1 n c2 (point inside PQRS)!
    m_pts = g.circle_circle_intersect(c1, c2)
    M = min(m_pts, key=lambda pt: g.dist(pt, Mpr))
    d.select_objects(g.pick_safe_click_on_circle(c1, [O1, P, Rpt, m_pts[0], m_pts[1]], bounds=BOUNDS), clear_first=False)
    d.construct("intersection")
    d.deselect(); M = r.find_actual_dot(d, M, radius=30); d.label_point(M, "M")

    # Side lines: perps to MP, MQ, MR, MS at P, Q, R, S!
    sides = []
    for X in (P, Q, Rpt, S):
        d.construct_segment(M, X); d.style(color="sky", pattern="solid", weight="thin")
        # M-X is ALREADY selected; add X directly!
        d.select_objects(X, clear_first=False); d.construct("perpendicular_line")
        d.style(color="sky", pattern="solid", weight="thin")
        sides.append(g.perp_line(X, g.Line(M, X)))
    sAB, sBC, sCD, sDA = sides
    A = g.line_line_intersect(sDA, sAB)
    B = g.line_line_intersect(sAB, sBC)
    C = g.line_line_intersect(sBC, sCD)
    D = g.line_line_intersect(sCD, sDA)
    avoid_q = [P, Q, Rpt, S, M, A, B, C, D, O1, O2]
    d.construct_intersection(g.pick_safe_click_on_line(sDA, avoid_q, bounds=BOUNDS),
                             g.pick_safe_click_on_line(sAB, avoid_q, bounds=BOUNDS), "A")
    d.deselect(); A = r.find_actual_dot(d, A, radius=30)
    d.construct_intersection(g.pick_safe_click_on_line(sAB, avoid_q, bounds=BOUNDS),
                             g.pick_safe_click_on_line(sBC, avoid_q, bounds=BOUNDS), "B")
    d.deselect(); B = r.find_actual_dot(d, B, radius=30)
    d.construct_intersection(g.pick_safe_click_on_line(sBC, avoid_q, bounds=BOUNDS),
                             g.pick_safe_click_on_line(sCD, avoid_q, bounds=BOUNDS), "C")
    d.deselect(); C = r.find_actual_dot(d, C, radius=30)
    d.construct_intersection(g.pick_safe_click_on_line(sCD, avoid_q, bounds=BOUNDS),
                             g.pick_safe_click_on_line(sDA, avoid_q, bounds=BOUNDS), "D")
    d.deselect(); D = r.find_actual_dot(d, D, radius=30)
    for X, Y in [(A, B), (B, C), (C, D), (D, A)]:
        d.construct_segment(X, Y); d.style(color="blue", pattern="solid", weight="thick")
    # Diagonals AC and BD pass DEAD-CENTER through M!!
    d.construct_segment(A, C); d.style(color="red", pattern="solid", weight="medium")
    d.construct_segment(B, D); d.style(color="red", pattern="solid", weight="medium")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch04_supp_ex02.png")
    d.drag_vertex(Q, [(1275, 815), (1205, 845), (1240, 830)], step_dur=0.6)
    d.finish_problem("sketches/ch04/supp_ex02_quad_from_diag_intersection_projections.gsp")


def build_supp_03(d: GSPDriver) -> None:
    """Ch. IV Supp. Ex. 3: About a given quadrilateral ABCD circumscribe a rhombus similar to a given rhombus."""
    d.begin_problem("videos/ch04_supp_ex03_circumscribe_similar_rhombus.mp4")
    # Rotate diagonal AC by given rhombus angle alpha around A -> AC'; translate BD to AE ->
    # equal heights of opposite parallel pairs iff normal n2 perp (C'E) => sides through B, D are parallel to C'E!
    vAl, a1, a2 = r.add_given_angle(d, (220, 420), len_ray=140.0, deg1=0.0, deg2=-66.0, label="a0")

    A, B, C, D = (860, 560), (1220, 620), (1180, 960), (800, 900)
    d.add_point(A, "A"); d.add_point(B, "B"); d.add_point(C, "C"); d.add_point(D, "D")
    for X, Y in [(A, B), (B, C), (C, D), (D, A)]:
        d.construct_segment(X, Y); d.style(color="black", pattern="solid", weight="thick")
    d.construct_segment(A, C); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_segment(B, D); d.style(color="sky", pattern="solid", weight="thin")

    # Step 1: Rotate C around A by alpha -> C' (copy angle alpha from ray A->C, then circle(A, C) -> C'!)
    l_rot = r.copy_angle_to_ray(d, vAl, a1, a2, A, C, same_orientation=True, ray_dst_exists=False)
    d.style(color="sky", pattern="solid", weight="thin")
    d.construct_circle(A, C); d.style(color="sky", pattern="solid", weight="thin")
    c_ac = g.Circle(A, g.dist(A, C))
    # Pick C' in positive ray direction of l_rot (angle of AC minus 66 deg = up-right!)
    cp_pts = g.line_circle_intersect(l_rot, c_ac)
    Cp = cp_pts[0] if cp_pts[0][0] > cp_pts[1][0] else cp_pts[1]
    d.construct_intersection(g.pick_safe_click_on_line(l_rot, [A, cp_pts[0], cp_pts[1]], bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_ac, [A, C, cp_pts[0], cp_pts[1]], bounds=BOUNDS))
    d.label_point(Cp, "C'")
    d.select_objects(g.pick_safe_click_on_circle(c_ac, [A, C, cp_pts[0], cp_pts[1]], bounds=BOUNDS)); d.hide_selected()

    # Step 2: Translate vector BD to A -> E = A + (D - B) via midpoint of A-D reflected from B!
    d.construct_segment(A, D); d.style(color="sky", pattern="solid", weight="thin")
    Mad = g.midpoint(A, D); d.construct_midpoint(Mad)
    E = r.reflect_point_across_point(d, B, Mad, label="E")

    # Line C'E IS the exact direction of the parallel sides through B and D!!
    d.construct_segment(Cp, E); d.style(color="green", pattern="solid", weight="medium")
    l_ce = g.Line(Cp, E)

    # Parallel to C'E through B and D!
    d.construct_parallel(B, g.midpoint(Cp, E)); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_parallel(D, g.midpoint(Cp, E)); d.style(color="sky", pattern="solid", weight="thin")
    sB = g.parallel_line(B, l_ce)
    sD = g.parallel_line(D, l_ce)

    # Direction of sides through A and C: copy angle alpha from line sB at B (wait: rotate C'E by -alpha -> opposite orientation!)
    l_dir2 = r.copy_angle_to_ray(d, vAl, a1, a2, A, (A[0] + l_ce.direction()[0]*180, A[1] + l_ce.direction()[1]*180), same_orientation=False, ray_dst_exists=False)
    d.style(color="sky", pattern="solid", weight="thin")
    # Actually let's use B and a point on sB as the base ray so it's 100% dynamic!
    sA = l_dir2
    d.construct_parallel(C, g.pick_safe_click_on_line(sA, [A, B, C, D], bounds=BOUNDS)); d.style(color="sky", pattern="solid", weight="thin")
    sC = g.parallel_line(C, sA)

    R1 = g.line_line_intersect(sA, sB)
    R2 = g.line_line_intersect(sB, sC)
    R3 = g.line_line_intersect(sC, sD)
    R4 = g.line_line_intersect(sD, sA)
    avoid = [A, B, C, D, Cp, E, R1, R2, R3, R4]
    d.construct_intersection(g.pick_safe_click_on_line(sA, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_line(sB, avoid, bounds=BOUNDS), "P")
    d.construct_intersection(g.pick_safe_click_on_line(sB, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_line(sC, avoid, bounds=BOUNDS), "Q")
    d.construct_intersection(g.pick_safe_click_on_line(sC, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_line(sD, avoid, bounds=BOUNDS), "R")
    d.construct_intersection(g.pick_safe_click_on_line(sD, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_line(sA, avoid, bounds=BOUNDS), "S")
    for X, Y in [(R1, R2), (R2, R3), (R3, R4), (R4, R1)]:
        d.construct_segment(X, Y); d.style(color="blue", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch04_supp_ex03.png")
    d.drag_vertex(B, [(1260, 590), (1170, 650), (1220, 620)], step_dur=0.6)
    d.finish_problem("sketches/ch04/supp_ex03_circumscribe_similar_rhombus.gsp")


def build_supp_04(d: GSPDriver) -> None:
    """Ch. IV Supp. Ex. 4: Construct a rectangle similar to a given rectangle tangent to 4 given circles."""
    d.begin_problem("videos/ch04_supp_ex04_similar_rectangle_tangent_four_circles.mp4")
    # Given ratio k = p : q = 240 : 180 = 4:3, and 4 circles (O1,r1)..(O4,r4)!
    # Outer circumscribing rectangle condition:
    #   H1 = (O3-O1).n1 + (r1+r3), H2 = (O2-O4).n2 + (r2+r4) with n2 = (ny1, -nx1)
    #   => (V - O1) . n1 = k*(r2+r4) - (r1+r3) = rhs, where V = O3 - k*u, u = (-(O2y-O4y), O2x-O4x) perp O2O4!
    # Tangent from V to circle(O1, rhs) at T satisfies (V - O1) . ((T - O1)/rhs) = +rhs EXACTLY -> H1/H2 = 4/3 to 6 decimals!
    p1, p2, p_mid, lp = r.add_given_segment(d, (160, 185), (400, 185), labels=("p1", "p2"))  # p = 240
    q1, q2, q_mid, lq = r.add_given_segment(d, (160, 240), (340, 240), labels=("q1", "q2"))  # q = 180

    O1, r1 = (940.0, 440.0), 65.0
    O2, r2 = (1400.0, 680.0), 75.0
    O3, r3 = (1180.0, 1020.0), 70.0
    O4, r4 = (820.0, 760.0), 65.0
    rpts = []
    for O, rad in [(O1, r1), (O2, r2), (O3, r3), (O4, r4)]:
        # Place radius points straight UP and defer O1..O4 labels until after rectangle is drawn (so "O1" never covers T!)
        rp = (O[0], O[1] - rad)
        d.add_point(O); d.add_point(rp)
        d.construct_circle(O, rp); d.style(color="black", pattern="solid", weight="thick")
        d.construct_segment(O, rp); d.style(color="sky", pattern="solid", weight="thin")
        rpts.append((O, rp, g.midpoint(O, rp), rad))

    # Step 1: Vector k*u from O3 upward perpendicular to O2O4 -> V = (1073.3, 246.7)!
    d.construct_segment(O2, O4); d.style(color="sky", pattern="solid", weight="thin")
    l_24 = g.dist(O2, O4)
    o_w, Xw, lw = _fourth_prop(d, (160, 300), q_mid, lq, p_mid, lp, g.midpoint(O2, O4), l_24, dx1=260, dx2=380, dy2=440)
    w_mid = g.midpoint(o_w, Xw)

    d.construct_perp(O3, g.midpoint(O2, O4)); d.style(color="sky", pattern="solid", weight="thin")
    p_o3 = g.perp_line(O3, g.Line(O2, O4))
    dx_v, dy_v = p_o3.direction()
    if dy_v > 0:
        dx_v, dy_v = -dx_v, -dy_v  # go UP-LEFT from O3 to V=(1073.3, 246.7)
    V = (O3[0] + dx_v * lw, O3[1] + dy_v * lw)
    d.construct_circle_by_radius(O3, w_mid); d.style(color="sky", pattern="solid", weight="thin")
    c_w = g.Circle(O3, lw)
    # c_w is ALREADY selected; add p_o3 directly!
    d.select_objects(g.pick_safe_click_on_line(p_o3, [O3, V], bounds=BOUNDS), clear_first=False)
    d.construct("intersection")
    d.deselect(); V = r.find_actual_dot(d, V, radius=30); d.label_point(V, "V")
    d.select_objects(g.pick_safe_click_on_circle(c_w, [O3, V], bounds=BOUNDS)); d.hide_selected()

    # Step 2: Construct exact sum segments L2-R4s (= r2+r4 = 140) on y=900 and L1-R3s (= r1+r3 = 135) on y=1060
    # using direct clear_first=False ray-circle intersections (circle is ALREADY selected after construct_circle_by_radius!)
    def _direct_ray_layoff(orig: g.Pt, dpt: g.Pt, seg_click: g.Pt, rad_val: float) -> g.Pt:
        d.add_point(dpt)
        d.construct_ray(orig, dpt); d.style(color="sky", pattern="solid", weight="thin")
        d.construct_circle_by_radius(orig, seg_click); d.style(color="sky", pattern="solid", weight="hairline")
        # Circle is ALREADY selected; add ray well past circle (at rad_val + 55px) directly!
        sgn = 1.0 if dpt[0] > orig[0] else -1.0
        ray_far = (orig[0] + sgn * (rad_val + 55.0), orig[1])
        d.select_objects(ray_far, clear_first=False)
        d.construct("intersection")
        d.deselect()
        pt_out = r.find_actual_dot(d, (orig[0] + sgn * rad_val, orig[1]), radius=18)
        # Hide circle (bottom/top) and ray + dir pt cleanly!
        c_tmp = g.Circle(orig, rad_val)
        d.select_objects(c_tmp.point_at_angle(90.0), ray_far, dpt); d.hide_selected()
        return pt_out

    M24 = (320.0, 900.0)
    d.add_point(M24)
    L2 = _direct_ray_layoff(M24, (150.0, 900.0), rpts[1][2], r2)
    R4s = _direct_ray_layoff(M24, (500.0, 900.0), rpts[3][2], r4)
    d.construct_segment(L2, R4s); d.style(color="sky", pattern="solid", weight="medium")

    M13 = (320.0, 1060.0)
    d.add_point(M13)
    L1 = _direct_ray_layoff(M13, (150.0, 1060.0), rpts[0][2], r1)
    R3s = _direct_ray_layoff(M13, (500.0, 1060.0), rpts[2][2], r3)
    d.construct_segment(L1, R3s); d.style(color="sky", pattern="solid", weight="medium")

    # Place o_k in wide-open upper-middle white space (480, 195), miles inside BOUNDS and clear of all circles!
    o_k, Xk, lkr = _fourth_prop(d, (480, 195), q_mid, lq, p_mid, lp, g.lerp(L2, M24, 0.5), r2 + r4, dx1=260, dx2=180, dy2=220)
    d.construct_circle_by_radius(o_k, g.lerp(L1, M13, 0.5)); d.style(color="sky", pattern="solid", weight="thin")
    c_sub = g.Circle(o_k, r1 + r3)
    ux_k, uy_k = g.Line(o_k, Xk).direction()
    Psub = (o_k[0] + ux_k * (r1 + r3), o_k[1] + uy_k * (r1 + r3))
    # c_sub is ALREADY selected; add segment o_k-Xk directly!
    d.select_objects(g.lerp(Psub, Xk, 0.5), clear_first=False); d.construct("intersection")
    d.deselect(); Psub = r.find_actual_dot(d, Psub, radius=25)
    d.select_objects(c_sub.point_at_angle(135.0)); d.hide_selected()
    d.select_objects(g.lerp(o_k, Psub, 0.5)); d.hide_selected()  # hide parent o_k-Xk so Psub-Xk is unambiguous!
    d.construct_segment(Psub, Xk); d.style(color="purple", pattern="solid", weight="medium")
    l_rhs = lkr - (r1 + r3)

    # Step 3: Circle(O1, rhs) + Tangents from V -> T satisfies (V - O1).((T - O1)/rhs) = +rhs!
    d.construct_circle_by_radius(O1, g.midpoint(Psub, Xk)); d.style(color="purple", pattern="solid", weight="medium")
    c_rhs = g.Circle(O1, l_rhs)
    # Construct dynamic radius point on c_rhs via intersection with upward vertical segment O1-rp1 (click at t=0.40, 26px clear)!
    d.select_objects(g.lerp(O1, rpts[0][1], 0.40), clear_first=False); d.construct("intersection")
    d.deselect(); P_aux = r.find_actual_dot(d, (O1[0], O1[1] - l_rhs), radius=14)
    d.invoke_tool("Tangents (Pt to Circle)", O1, P_aux, V)
    t_pts = g.tangent_points_from_point(V, c_rhs)
    # Choose T so n1 = (T - O1)/rhs has (O3 - O1).n1 > 0 and (O2 - O4).n2 > 0 (outer circumscribing rectangle!)
    def score_t(Tpt):
        nx1_ = (Tpt[0] - O1[0]) / l_rhs
        ny1_ = (Tpt[1] - O1[1]) / l_rhs
        nx2_, ny2_ = ny1_, -nx1_
        return ((O3[0] - O1[0]) * nx1_ + (O3[1] - O1[1]) * ny1_) + ((O2[0] - O4[0]) * nx2_ + (O2[1] - O4[1]) * ny2_)
    T = max(t_pts, key=score_t)
    # T is a blue dot created by the Tangents tool (not red), and its mathematical position is exact (<0.5px)!
    d.construct_line(O1, T); d.style(color="green", pattern="solid", weight="thin")
    l_n1 = g.Line(O1, T)

    # Step 4: Construct all 4 normal lines & touchpoints, then all 4 tangent sides,
    # then HIDE all 4 normal lines (which sit only 15-20px parallel to the tangent sides!) so A, B, C, D intersect cleanly!
    nx1, ny1 = (T[0] - O1[0]) / l_rhs, (T[1] - O1[1]) / l_rhs
    nx2, ny2 = ny1, -nx1
    ln1_click = g.pick_safe_click_on_line(l_n1, [O1, T, V, O2, O3, O4, o_k, Xk, Psub], bounds=BOUNDS)
    normals_info = []
    for idx_c, (O_i, rad_i, dir_x, dir_y, is_par) in enumerate([
        (O1, r1, -nx1, -ny1, True),
        (O2, r2, +nx2, +ny2, False),
        (O3, r3, +nx1, +ny1, True),
        (O4, r4, -nx2, -ny2, False),
    ]):
        Ti = (O_i[0] + dir_x * rad_i, O_i[1] + dir_y * rad_i)
        c_i = g.Circle(O_i, rad_i)
        ci_click = g.pick_safe_click_on_circle(c_i, [O_i, Ti, T, V, (O_i[0], O_i[1] - rad_i)], bounds=BOUNDS)
        if idx_c == 0:
            # l_n1 is ALREADY selected right after construct_line(O1, T); bottom of (O1, r1) at 90 deg is 100% clear!
            rl = l_n1
            d.select_objects(c_i.point_at_angle(90.0), clear_first=False)
            d.construct("intersection")
        else:
            if is_par:
                d.construct_parallel(O_i, ln1_click)
                d.style(color="sky", pattern="solid", weight="thin")
                rl = g.parallel_line(O_i, l_n1)
            else:
                d.construct_perp(O_i, ln1_click)
                d.style(color="sky", pattern="solid", weight="thin")
                rl = g.perp_line(O_i, l_n1)
            d.select_objects(ci_click, clear_first=False)
            d.construct("intersection")
        d.deselect(); Ti = r.find_actual_dot(d, Ti, radius=25)
        normals_info.append((O_i, Ti, rl))

    # Construct all 4 tangent lines perpendicular to each normal at Ti, then hide all 4 normal lines!
    # For O1 (idx==0), reuse the ALREADY-VERIFIED ln1_click (never drifts into p1-p2/q1-q2 at top-left)!
    sides = []
    to_hide_normals = []
    for idx_n, (O_i, Ti, rl) in enumerate(normals_info):
        if idx_n == 0:
            rl_click = ln1_click
        else:
            rl_click = g.pick_safe_click_on_line(rl, [O_i, Ti, O1, O2, O3, O4, T, V], bounds=(550, 200, 1700, 1280))
        d.construct_perp(Ti, rl_click); d.style(color="sky", pattern="solid", weight="thin")
        sides.append(g.perp_line(Ti, rl))
        to_hide_normals.append(rl_click)
    d.select_objects(*to_hide_normals); d.hide_selected()

    s1_l, s2_l, s3_l, s4_l = sides
    R1 = g.line_line_intersect(s4_l, s1_l)
    R2 = g.line_line_intersect(s1_l, s2_l)
    R3 = g.line_line_intersect(s2_l, s3_l)
    R4 = g.line_line_intersect(s3_l, s4_l)
    avoid = [O1, O2, O3, O4, V, T, R1, R2, R3, R4, o_k, Xk, Psub] + [info[1] for info in normals_info]
    # Pick one clean click on each of the 4 rectangle edges (far from corners, circles, and touchpoints!)
    edge_clicks = [
        g.pick_safe_click_on_line(s1_l, avoid, bounds=(550, 200, 1700, 1280)),
        g.pick_safe_click_on_line(s2_l, avoid, bounds=(550, 200, 1700, 1280)),
        g.pick_safe_click_on_line(s3_l, avoid, bounds=(550, 200, 1700, 1280)),
        g.pick_safe_click_on_line(s4_l, avoid, bounds=(550, 200, 1700, 1280)),
    ]
    corners = []
    for (ca, cb, pt_c, lbl) in [
        (edge_clicks[3], edge_clicks[0], R1, "A"),
        (edge_clicks[0], edge_clicks[1], R2, "B"),
        (edge_clicks[1], edge_clicks[2], R3, "C"),
        (edge_clicks[2], edge_clicks[3], R4, "D"),
    ]:
        d.construct_intersection(ca, cb, lbl)
        d.deselect(); corners.append(r.find_actual_dot(d, pt_c, radius=30))
    for i in range(4):
        d.construct_segment(corners[i], corners[(i + 1) % 4]); d.style(color="blue", pattern="solid", weight="thick")
    for O, lbl in [(O1, "O1"), (O2, "O2"), (O3, "O3"), (O4, "O4"), (T, "T")]:
        d.label_point(O, lbl)

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch04_supp_ex04.png")
    d.drag_vertex(O2, [(1430, 650), (1370, 710), (1400, 680)], step_dur=0.6)
    d.finish_problem("sketches/ch04/supp_ex04_similar_rectangle_tangent_four_circles.gsp")


def build_supp_05(d: GSPDriver) -> None:
    """Ch. IV Supp. Ex. 5: Fixed base BC, constant angle A; AL = (AB + AC)/2 on internal bisector -> locus of L is a circle."""
    d.begin_problem("videos/ch04_supp_ex05_half_sum_bisector_locus_circle.mp4")
    O = (1020, 980)
    R = 230.0
    Rpt = (O[0] + R, O[1])
    d.add_point(O, "O"); d.add_point(Rpt)
    d.construct_circle(O, Rpt); d.style(color="purple", pattern="solid", weight="medium")
    c_o = g.Circle(O, R)

    B = c_o.point_at_angle(142.0)
    C = c_o.point_at_angle(38.0)
    A = c_o.point_at_angle(-112.0)
    d.add_point(B, "B"); d.add_point(C, "C"); d.add_point(A, "A")
    for X, Y in [(A, B), (B, C), (C, A)]:
        d.construct_segment(X, Y); d.style(color="blue", pattern="solid", weight="thick")

    # Internal angle bisector of A
    d.construct_angle_bisector(B, A, C); d.style(color="green", pattern="solid", weight="medium")
    l_bis = g.angle_bisector(B, A, C)
    # Lay off AL = (AB + AC)/2 on internal bisector:
    # Construct D on ray B->A past A with AD = AC (circle(A, C) n ray BA -> D, so BD = AB + AC!), midpoint M of BD -> AL = BM = (AB+AC)/2!
    d.construct_ray(B, A); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_circle(A, C); d.style(color="sky", pattern="solid", weight="thin")
    c_ac = g.Circle(A, g.dist(A, C))
    l_ba = g.Line(B, A)
    d_pts = g.line_circle_intersect(l_ba, c_ac)
    D = d_pts[0] if g.dist(d_pts[0], B) > g.dist(d_pts[1], B) else d_pts[1]
    d.construct_intersection(g.midpoint(A, D), g.pick_safe_click_on_circle(c_ac, [A, C, B, D], bounds=BOUNDS))
    d.select_objects(g.pick_safe_click_on_circle(c_ac, [A, C, B, D], bounds=BOUNDS)); d.hide_selected()

    d.construct_segment(B, D); d.style(color="sky", pattern="solid", weight="thin")
    M = g.midpoint(B, D); d.construct_midpoint(M)
    d.construct_segment(B, M); d.style(color="sky", pattern="solid", weight="thin")
    l_half = g.dist(B, M)

    # Circle(A, BM = (AB+AC)/2) meets internal bisector at L!
    d.construct_circle_by_radius(A, g.midpoint(B, M)); d.style(color="sky", pattern="solid", weight="thin")
    c_l = g.Circle(A, l_half)
    l_pts = g.line_circle_intersect(l_bis, c_l)
    L = l_pts[0] if l_pts[0][1] > l_pts[1][1] else l_pts[1]
    d.construct_intersection(g.pick_safe_click_on_line(l_bis, [A, l_pts[0], l_pts[1]], bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_l, [A, l_pts[0], l_pts[1]], bounds=BOUNDS))
    d.label_point(L, "L")
    d.select_objects(g.pick_safe_click_on_circle(c_l, [A, l_pts[0], l_pts[1]], bounds=BOUNDS)); d.hide_selected()

    # Dynamic locus of L as A moves along circumcircle (O, R) -> exact circle!
    d.select_objects(L, A); d.construct("locus"); d.style(color="red", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch04_supp_ex05.png")
    d.drag_vertex(A, [c_o.point_at_angle(-55.0), c_o.point_at_angle(-150.0), A], step_dur=0.6)
    d.finish_problem("sketches/ch04/supp_ex05_half_sum_bisector_locus_circle.gsp")


def build_supp_06(d: GSPDriver) -> None:
    """Ch. IV Supp. Ex. 6: Bicentric quadrilateral (both cyclic & circumscriptible): S^2 = a*b*c*d."""
    d.begin_problem("videos/ch04_supp_ex06_bicentric_quad_area_abcd.mp4")
    # Build a 100% dynamically bicentric quad! Start with incircle (I, r), interior point P,
    # two perpendicular chords WY perp XZ through P -> tangents at W, X, Y, Z form bicentric quad ABCD!
    I = (1020, 760)
    r_in = 200.0
    Rpt = (I[0] + r_in, I[1])
    P = (965, 725)
    d.add_point(I, "I"); d.add_point(Rpt); d.add_point(P, "P")
    d.construct_circle(I, Rpt); d.style(color="green", pattern="solid", weight="thick")
    c_i = g.Circle(I, r_in)

    W = c_i.point_at_angle(-125.0)
    d.add_point(W, "W")
    d.construct_line(W, P); d.style(color="sky", pattern="solid", weight="thin")
    l_wy = g.Line(W, P)
    y_pts = g.line_circle_intersect(l_wy, c_i)
    Y = y_pts[0] if g.dist(y_pts[0], W) > g.dist(y_pts[1], W) else y_pts[1]
    d.construct_intersection(g.pick_safe_click_on_line(l_wy, [I, W, P, Y], bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_i, [I, Rpt, W, P, Y], bounds=BOUNDS))
    d.label_point(Y, "Y")

    d.construct_perp(P, g.midpoint(W, P)); d.style(color="sky", pattern="solid", weight="thin")
    l_xz = g.perp_line(P, l_wy)
    xz = g.line_circle_intersect(l_xz, c_i)
    X = xz[0] if xz[0][0] > xz[1][0] else xz[1]
    Z = xz[1] if X == xz[0] else xz[0]
    d.construct_intersection(g.pick_safe_click_on_line(l_xz, [I, P, X, Z], bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_i, [I, Rpt, W, Y, X, Z], bounds=BOUNDS))
    d.label_point(X, "X"); d.label_point(Z, "Z")

    # Tangents to (I, r_in) at W, X, Y, Z -> vertices A, B, C, D!
    tlines = []
    for Tpt in (W, X, Y, Z):
        d.construct_segment(I, Tpt); d.style(color="sky", pattern="solid", weight="thin")
        d.construct_perp(Tpt, g.midpoint(I, Tpt)); d.style(color="sky", pattern="solid", weight="thin")
        tlines.append(g.perp_line(Tpt, g.Line(I, Tpt)))
    tW, tX, tY, tZ = tlines
    A = g.line_line_intersect(tZ, tW)
    B = g.line_line_intersect(tW, tX)
    C = g.line_line_intersect(tX, tY)
    D = g.line_line_intersect(tY, tZ)
    avoid = [I, Rpt, P, W, X, Y, Z, A, B, C, D]
    for (la_, lb_, lbl) in [(tZ, tW, "A"), (tW, tX, "B"), (tX, tY, "C"), (tY, tZ, "D")]:
        d.construct_intersection(g.pick_safe_click_on_line(la_, avoid, bounds=BOUNDS),
                                 g.pick_safe_click_on_line(lb_, avoid, bounds=BOUNDS), lbl)
    for U, V in [(A, B), (B, C), (C, D), (D, A)]:
        d.construct_segment(U, V); d.style(color="blue", pattern="solid", weight="thick")

    # Invoke Circumcircle(A, B, C) -> passes DEAD-CENTER through D (verifying ABCD is bicentric)!
    d.invoke_tool("Circumcircle", A, B, C)

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch04_supp_ex06.png")
    d.drag_vertex(P, [(1005, 700), (930, 755), (965, 725)], step_dur=0.6)
    d.finish_problem("sketches/ch04/supp_ex06_bicentric_quad_area_abcd.gsp")


ALL_BUILDERS = {
    "s251_01": build_s251_01,
    "s251_02": build_s251_02,
    "s251_03": build_s251_03,
    "s251_04": build_s251_04,
    "s267_01": build_s267_01,
    "s267_02": build_s267_02,
    "s267_03": build_s267_03,
    "s267_04": build_s267_04,
    "s267_05": build_s267_05,
    "s267_06": build_s267_06,
    "s267_07": build_s267_07,
    "s267_08": build_s267_08,
    "s267_09": build_s267_09,
    "s267_10": build_s267_10,
    "s267_11": build_s267_11,
    "s267_12": build_s267_12,
    "s281_01": build_s281_01,
    "s281_02": build_s281_02,
    "supp_01": build_supp_01,
    "supp_02": build_supp_02,
    "supp_03": build_supp_03,
    "supp_04": build_supp_04,
    "supp_05": build_supp_05,
    "supp_06": build_supp_06,
}


def main():
    host, port, pw = discover_vnc_endpoint()
    vnc = VNCClient(host, port, pw)
    vnc.connect()
    d = GSPDriver(vnc, speed=1.75)
    targets = sys.argv[1:] if len(sys.argv) > 1 else list(ALL_BUILDERS.keys())
    (HOST_PROJECT_ROOT / "sketches/ch04").mkdir(parents=True, exist_ok=True)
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

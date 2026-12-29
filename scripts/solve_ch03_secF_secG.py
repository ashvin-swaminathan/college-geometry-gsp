#!/usr/bin/env python3
"""
Chapter III — Sections F & G (pp. 108–115, ALL 31 Exercises!)
  Sec. F: The Nine-Point Circle — §219 (pp. 108–109, Ex. 1–18)
  Sec. G: The Orthocentric Quadrilateral — §228 (p. 111, Ex. 1–10) & §239 (p. 115, Ex. 1–3)
31 dynamic Euclidean constructions built live in Geometer's Sketchpad 5.11.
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


def _tri(
    d: GSPDriver,
    A: g.Pt = (920, 310),
    B: g.Pt = (560, 1020),
    C: g.Pt = (1460, 980),
) -> tuple[g.Pt, g.Pt, g.Pt]:
    d.add_point(A, "A"); d.add_point(B, "B"); d.add_point(C, "C")
    for U, V in [(A, B), (B, C), (C, A)]:
        d.construct_segment(U, V); d.style(color="blue", pattern="solid", weight="thick")
    return A, B, C


def _centroid(d: GSPDriver, P: g.Pt, Q: g.Pt, R: g.Pt, label: str, sides_exist: bool = False) -> g.Pt:
    """Construct genuine dynamic centroid of triangle PQR via two medians (from Q & R when sides_exist=False so QR stays untouched!)."""
    if sides_exist:
        M1 = g.midpoint(Q, R); d.construct_midpoint(g.lerp(Q, R, 0.32))
        M2 = g.midpoint(R, P); d.construct_midpoint(g.lerp(R, P, 0.32))
        d.construct_segment(P, M1); d.style(color="sky", weight="hairline")
        d.construct_segment(Q, M2); d.style(color="sky", weight="hairline")
        G = g.centroid(P, Q, R)
        d.construct_intersection(g.lerp(P, M1, 0.35), g.lerp(Q, M2, 0.35), label)
        d.select_objects(g.lerp(P, M1, 0.2), g.lerp(Q, M2, 0.2), M1, M2)
        d.hide_selected()
        return G
    # Construct sides P-Q and P-R only (leaves base Q-R untouched if it belongs to triangle ABC!)
    d.construct_segment(P, Q); d.style(color="sky", weight="hairline")
    d.construct_segment(P, R); d.style(color="sky", weight="hairline")
    M1 = g.midpoint(P, R); d.construct_midpoint(g.lerp(P, R, 0.32))
    M2 = g.midpoint(P, Q); d.construct_midpoint(g.lerp(P, Q, 0.32))
    d.construct_segment(Q, M1); d.style(color="sky", weight="hairline")
    d.construct_segment(R, M2); d.style(color="sky", weight="hairline")
    G = g.centroid(P, Q, R)
    d.construct_intersection(g.lerp(Q, M1, 0.35), g.lerp(R, M2, 0.35), label)
    d.select_objects(g.lerp(Q, M1, 0.2), g.lerp(R, M2, 0.2), M1, M2, g.lerp(P, Q, 0.2), g.lerp(P, R, 0.2))
    d.hide_selected()
    return G


def _nine_point_setup(d: GSPDriver, A: g.Pt, B: g.Pt, C: g.Pt):
    """Build O, H, N, midpoints A',B',C', feet D,E,F, Euler points P,Q,R, and nine-point circle."""
    d.invoke_tool("Circumcircle", A, B, C)
    O = g.circumcenter(A, B, C)
    d.label_point(O, "O")
    d.invoke_tool("Orthocenter", A, B, C)
    H = g.orthocenter(A, B, C)
    D = g.Line(B, C).project(A)
    E = g.Line(C, A).project(B)
    F = g.Line(A, B).project(C)
    d.label_point(H, "H"); d.label_point(D, "D"); d.label_point(E, "E"); d.label_point(F, "F")
    d.construct_segment(O, H); d.style(color="orange", pattern="solid", weight="thin")
    N = g.midpoint(O, H); d.construct_midpoint(N, "N")
    Ap = g.midpoint(B, C); d.construct_midpoint(Ap, "A'")
    Bp = g.midpoint(C, A); d.construct_midpoint(Bp, "B'")
    Cp = g.midpoint(A, B); d.construct_midpoint(Cp, "C'")
    d.construct_circle(N, Ap); d.style(color="purple", pattern="solid", weight="medium")
    return O, H, N, Ap, Bp, Cp, D, E, F


# ============================================================================
# §219 (pp. 108–109, Exercises 1–18 — The Nine-Point Circle)
# ============================================================================

def build_s219_01(d: GSPDriver) -> None:
    """§219 Ex. 1: Complementary triangle A'B'C' and Euler triangle PQR are congruent."""
    d.begin_problem("videos/ch03_s219_ex01_complementary_euler_congruent.mp4")
    A, B, C = _tri(d)
    O, H, N, Ap, Bp, Cp, D, E, F = _nine_point_setup(d, A, B, C)

    d.construct_segment(H, A); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_segment(H, B); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_segment(H, C); d.style(color="sky", pattern="solid", weight="thin")
    P = g.midpoint(H, A); d.construct_midpoint(P, "P")
    Q = g.midpoint(H, B); d.construct_midpoint(Q, "Q")
    R = g.midpoint(H, C); d.construct_midpoint(R, "R")

    for U, V in [(Ap, Bp), (Bp, Cp), (Cp, Ap)]:
        d.construct_segment(U, V); d.style(color="green", pattern="solid", weight="thick")
    for U, V in [(P, Q), (Q, R), (R, P)]:
        d.construct_segment(U, V); d.style(color="red", pattern="solid", weight="thick")
    for U, V in [(Ap, P), (Bp, Q), (Cp, R)]:
        d.construct_segment(U, V); d.style(color="orange", pattern="dashed", weight="thin")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s219_ex01.png")
    d.drag_vertex(A, [(1060, 290), (800, 350), A], step_dur=0.55)
    d.finish_problem("sketches/ch03/s219_ex01_complementary_euler_congruent.gsp")


def build_s219_02(d: GSPDriver) -> None:
    """§219 Ex. 2: Triangle DB'C' is congruent to the Euler triangle PQR."""
    d.begin_problem("videos/ch03_s219_ex02_DBpCp_congruent_euler.mp4")
    A, B, C = _tri(d)
    O, H, N, Ap, Bp, Cp, D, E, F = _nine_point_setup(d, A, B, C)

    d.construct_segment(H, A); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_segment(H, B); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_segment(H, C); d.style(color="sky", pattern="solid", weight="thin")
    P = g.midpoint(H, A); d.construct_midpoint(P, "P")
    Q = g.midpoint(H, B); d.construct_midpoint(Q, "Q")
    R = g.midpoint(H, C); d.construct_midpoint(R, "R")

    for U, V in [(D, Bp), (Bp, Cp), (Cp, D)]:
        d.construct_segment(U, V); d.style(color="green", pattern="solid", weight="thick")
    for U, V in [(P, Q), (Q, R), (R, P)]:
        d.construct_segment(U, V); d.style(color="red", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s219_ex02.png")
    d.drag_vertex(A, [(1060, 290), (800, 350), A], step_dur=0.55)
    d.finish_problem("sketches/ch03/s219_ex02_DBpCp_congruent_euler.gsp")


def build_s219_03(d: GSPDriver) -> None:
    """§219 Ex. 3: Segment OP is bisected by median AA' (OAPA' is a parallelogram)."""
    d.begin_problem("videos/ch03_s219_ex03_OP_bisected_by_median.mp4")
    A, B, C = _tri(d)
    d.invoke_tool("Circumcircle", A, B, C)
    O = g.circumcenter(A, B, C); d.label_point(O, "O")
    d.invoke_tool("Orthocenter", A, B, C)
    H = g.orthocenter(A, B, C); d.label_point(H, "H")
    Ap = g.midpoint(B, C); d.construct_midpoint(Ap, "A'")
    d.construct_segment(H, A); d.style(color="sky", pattern="solid", weight="thin")
    P = g.midpoint(H, A); d.construct_midpoint(P, "P")

    # Parallelogram O - A' - P - A? Wait: OA' || AP and OA' = AP -> O A' A P has diagonals OP and AA'
    d.construct_segment(O, Ap); d.style(color="green", pattern="solid", weight="thick")
    d.construct_segment(A, P); d.style(color="green", pattern="solid", weight="thick")
    d.construct_segment(O, A); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_segment(Ap, P); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_segment(A, Ap); d.style(color="red", pattern="solid", weight="thick")
    d.construct_segment(O, P); d.style(color="purple", pattern="solid", weight="thick")
    M0 = g.midpoint(O, P)
    d.construct_intersection(g.lerp(A, Ap, 0.25), g.lerp(O, P, 0.25), "M")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s219_ex03.png")
    d.drag_vertex(A, [(1070, 290), (800, 350), A], step_dur=0.55)
    d.finish_problem("sketches/ch03/s219_ex03_OP_bisected_by_median.gsp")


def build_s219_04(d: GSPDriver) -> None:
    """§219 Ex. 4: P = symmetric of A across BC => HP = 4 * dist(N, BC)."""
    d.begin_problem("videos/ch03_s219_ex04_HP_equals_4_dist_N_BC.mp4")
    A, B, C = _tri(d, (920, 250), (540, 860), (1460, 830))
    O, H, N, Ap, Bp, Cp, D, E, F = _nine_point_setup(d, A, B, C)

    P = r.reflect_point_across_point(d, A, D, label="P")
    d.construct_segment(H, P); d.style(color="red", pattern="solid", weight="thick")
    d.construct_perp(N, g.lerp(B, C, 0.25)); d.style(color="sky", pattern="solid", weight="thin")
    Nd = g.Line(B, C).project(N)
    d.construct_intersection(g.midpoint(N, Nd), g.lerp(B, C, 0.72), "Nd")
    d.construct_segment(N, Nd); d.style(color="green", pattern="solid", weight="thick")
    # Show midpoints M1 = mid(H, P) and M2 = mid(H, M1) so HM2 = NN_d = HP/4!
    M1 = g.midpoint(H, P); d.construct_midpoint(M1, "M1")
    d.construct_segment(H, M1); d.style(color="orange", pattern="solid", weight="thin")
    M2 = g.midpoint(H, M1); d.construct_midpoint(M2, "M2")
    d.construct_circle(H, M2); d.style(color="orange", pattern="dashed", weight="thin")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s219_ex04.png")
    d.drag_vertex(A, [(1060, 250), (800, 290), A], step_dur=0.55)
    d.finish_problem("sketches/ch03/s219_ex04_HP_equals_4_dist_N_BC.gsp")


def build_s219_05(d: GSPDriver) -> None:
    """§219 Ex. 5: Tangent AT from A to nine-point circle satisfies AT^2 = AD * OA'."""
    d.begin_problem("videos/ch03_s219_ex05_tangent_to_ninepoint_circle.mp4")
    A, B, C = _tri(d, (920, 260), (520, 1040), (1480, 990))
    O, H, N, Ap, Bp, Cp, D, E, F = _nine_point_setup(d, A, B, C)

    d.construct_segment(A, H); d.style(color="sky", pattern="solid", weight="thin")
    P = g.midpoint(A, H); d.construct_midpoint(P, "P")
    d.construct_segment(O, Ap); d.style(color="green", pattern="solid", weight="thick")
    d.construct_segment(A, D); d.style(color="orange", pattern="solid", weight="medium")

    # Tangent AT from A to nine-point circle (N, NA') via circle on diameter AN
    d.construct_segment(A, N); d.style(color="sky", pattern="solid", weight="thin")
    Man = g.midpoint(A, N); d.construct_midpoint(Man, "M")
    d.construct_circle(Man, A); d.style(color="sky", pattern="solid", weight="thin")
    c_an = g.Circle(Man, g.dist(Man, A))
    c_n = g.Circle(N, g.dist(N, Ap))
    ts = g.circle_circle_intersect(c_an, c_n)
    T = ts[0] if ts[0][0] < ts[1][0] else ts[1]
    d.construct_intersection(
        g.pick_safe_click_on_circle(c_an, [A, N, ts[0], ts[1]], bounds=BOUNDS),
        g.pick_safe_click_on_circle(c_n, [Ap, Bp, Cp, D, E, F, P, ts[0], ts[1]], bounds=BOUNDS),
    )
    d.label_point(T, "T")
    d.construct_segment(A, T); d.style(color="red", pattern="solid", weight="thick")
    d.construct_segment(N, T); d.style(color="purple", pattern="dashed", weight="thin")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s219_ex05.png")
    d.drag_vertex(A, [(1060, 260), (800, 310), A], step_dur=0.55)
    d.finish_problem("sketches/ch03/s219_ex05_tangent_to_ninepoint_circle.gsp")


def build_s219_06(d: GSPDriver) -> None:
    """§219 Ex. 6: HA' passes through the diametric opposite A1 of A on the circumcircle."""
    d.begin_problem("videos/ch03_s219_ex06_HAp_antipode_A1.mp4")
    A, B, C = _tri(d, (880, 320), (580, 960), (1400, 930))
    d.invoke_tool("Circumcircle", A, B, C)
    O = g.circumcenter(A, B, C); d.label_point(O, "O")
    d.invoke_tool("Orthocenter", A, B, C)
    H = g.orthocenter(A, B, C); d.label_point(H, "H")
    Ap = g.midpoint(B, C); d.construct_midpoint(Ap, "A'")

    # Diameter AA1 through O
    A1 = r.reflect_point_across_point(d, A, O, label="A1")
    d.construct_segment(A, A1); d.style(color="purple", pattern="solid", weight="medium")
    d.construct_segment(H, A1); d.style(color="red", pattern="solid", weight="thick")
    d.construct_segment(O, Ap); d.style(color="green", pattern="solid", weight="thick")
    d.construct_segment(A, H); d.style(color="green", pattern="solid", weight="medium")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s219_ex06.png")
    d.drag_vertex(A, [(1020, 310), (770, 360), A], step_dur=0.55)
    d.finish_problem("sketches/ch03/s219_ex06_HAp_antipode_A1.gsp")


def build_s219_07(d: GSPDriver) -> None:
    """§219 Ex. 7: Three rectangles with diagonals BC, CA, AB along arbitrary direction: other diagonals concur on (N)."""
    d.begin_problem("videos/ch03_s219_ex07_three_rectangles_ninepoint.mp4")
    A, B, C = _tri(d, (920, 340), (560, 1020), (1440, 960))
    O, H, N, Ap, Bp, Cp, D, E, F = _nine_point_setup(d, A, B, C)

    # Free direction point U defining direction line AU
    U = (1280, 260)
    d.add_point(U, "U")
    d.construct_line(A, U); d.style(color="sky", pattern="solid", weight="thin")
    l_dir = g.Line(A, U)
    dir_click = g.lerp(A, U, 0.5)

    # Parallels through B, C and perpendiculars through A, B, C
    d.construct_parallel(B, dir_click); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_parallel(C, dir_click); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_perp(A, dir_click); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_perp(B, dir_click); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_perp(C, dir_click); d.style(color="sky", pattern="solid", weight="thin")

    lpA, lpB, lpC = l_dir, g.parallel_line(B, l_dir), g.parallel_line(C, l_dir)
    lqA, lqB, lqC = g.perp_line(A, l_dir), g.perp_line(B, l_dir), g.perp_line(C, l_dir)

    # Rectangle on BC: X1 = lpB n lqC, X2 = lqB n lpC -> diagonal X1X2
    X1 = g.line_line_intersect(lpB, lqC)
    X2 = g.line_line_intersect(lqB, lpC)
    d.construct_intersection(g.lerp(B, X1, 0.5), g.lerp(C, X1, 0.5), "X1")
    d.construct_intersection(g.lerp(B, X2, 0.5), g.lerp(C, X2, 0.5), "X2")
    d.construct_line(X1, X2); d.style(color="red", pattern="solid", weight="thick")

    # Rectangle on CA: Y1 = lpC n lqA, Y2 = lqC n lpA -> diagonal Y1Y2
    Y1 = g.line_line_intersect(lpC, lqA)
    Y2 = g.line_line_intersect(lqC, lpA)
    d.construct_intersection(g.lerp(C, Y1, 0.5), g.lerp(A, Y1, 0.5), "Y1")
    d.construct_intersection(g.lerp(C, Y2, 0.5), g.lerp(A, Y2, 0.5), "Y2")
    d.construct_line(Y1, Y2); d.style(color="green", pattern="solid", weight="thick")

    # Rectangle on AB: Z1 = lpA n lqB, Z2 = lqA n lpB -> diagonal Z1Z2
    Z1 = g.line_line_intersect(lpA, lqB)
    Z2 = g.line_line_intersect(lqA, lpB)
    d.construct_intersection(g.lerp(A, Z1, 0.5), g.lerp(B, Z1, 0.5), "Z1")
    d.construct_intersection(g.lerp(A, Z2, 0.5), g.lerp(B, Z2, 0.5), "Z2")
    d.construct_line(Z1, Z2); d.style(color="orange", pattern="solid", weight="thick")

    # Concurrency point K on nine-point circle!
    K = g.line_line_intersect(g.Line(X1, X2), g.Line(Y1, Y2))
    d.construct_intersection(
        g.pick_safe_click_on_line(g.Line(X1, X2), [X1, X2, Ap, K], bounds=BOUNDS),
        g.pick_safe_click_on_line(g.Line(Y1, Y2), [Y1, Y2, Bp, K], bounds=BOUNDS),
        "K",
    )

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s219_ex07.png")
    d.drag_vertex(U, [(1340, 420), (1180, 210), U], step_dur=0.55)
    d.finish_problem("sketches/ch03/s219_ex07_three_rectangles_ninepoint.gsp")


def build_s219_08(d: GSPDriver) -> None:
    """§219 Ex. 8: Construct triangle ABC given in position vertex A, orthocenter H, and nine-point center N."""
    d.begin_problem("videos/ch03_s219_ex08_given_A_H_N.mp4")
    A, H, N = (900, 320), (960, 720), (1010, 770)
    d.add_point(A, "A"); d.add_point(H, "H"); d.add_point(N, "N")

    # O = reflect(H, N); circumcircle (O, OA); P = mid(A, H); A' = reflect(P, N); perp at A' to OA' meets (O) at B, C
    O = r.reflect_point_across_point(d, H, N, label="O")
    d.construct_circle(O, A); d.style(color="purple", pattern="solid", weight="medium")
    c_o = g.Circle(O, g.dist(O, A))

    d.construct_segment(A, H); d.style(color="green", pattern="solid", weight="thin")
    P = g.midpoint(A, H); d.construct_midpoint(P, "P")
    Ap = r.reflect_point_across_point(d, P, N, label="A'")
    d.construct_circle(N, P); d.style(color="orange", pattern="solid", weight="thin")

    d.construct_segment(O, Ap); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_perp(Ap, g.midpoint(O, Ap)); d.style(color="sky", pattern="solid", weight="thin")
    l_bc = g.perp_line(Ap, g.Line(O, Ap))
    bc = g.line_circle_intersect(l_bc, c_o)
    B = bc[0] if bc[0][0] < bc[1][0] else bc[1]
    C = bc[1] if B == bc[0] else bc[0]
    d.construct_intersection(
        g.pick_safe_click_on_line(l_bc, [Ap, B, C], bounds=BOUNDS),
        g.pick_safe_click_on_circle(c_o, [O, A, B, C], bounds=BOUNDS),
    )
    d.label_point(B, "B"); d.label_point(C, "C")
    for U, V in [(A, B), (B, C), (C, A)]:
        d.construct_segment(U, V); d.style(color="blue", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s219_ex08.png")
    d.drag_vertex(N, [(1050, 740), (970, 810), N], step_dur=0.55)
    d.finish_problem("sketches/ch03/s219_ex08_given_A_H_N.gsp")


def build_s219_09(d: GSPDriver) -> None:
    """§219 Ex. 9: Construct triangle ABC given in position vertices B, C and nine-point center N."""
    d.begin_problem("videos/ch03_s219_ex09_given_B_C_N.mp4")
    B, C, N = (580, 1020), (1440, 1000), (960, 790)
    d.add_point(B, "B"); d.add_point(C, "C"); d.add_point(N, "N")
    d.construct_segment(B, C); d.style(color="blue", pattern="solid", weight="thick")

    # A' = mid(B, C); nine-point circle (N, NA') has radius r9; P = reflect(A', N) so A'P = 2*r9 = R!
    Ap = g.midpoint(B, C); d.construct_midpoint(Ap, "A'")
    d.construct_circle(N, Ap); d.style(color="orange", pattern="solid", weight="medium")
    P = r.reflect_point_across_point(d, Ap, N, label="P")
    d.construct_segment(Ap, P); d.style(color="sky", pattern="solid", weight="thin")

    # O is on perp bisector of BC at distance R = A'P from B!
    d.construct_perp(Ap, g.lerp(B, C, 0.25)); d.style(color="sky", pattern="solid", weight="thin")
    l_pb = g.perp_line(Ap, g.Line(B, C))
    d.construct_circle_by_radius(B, g.lerp(Ap, P, 0.25)); d.style(color="sky", pattern="solid", weight="thin")
    c_bR = g.Circle(B, g.dist(Ap, P))
    os_pts = g.line_circle_intersect(l_pb, c_bR)
    O = min(os_pts, key=lambda pt: pt[1])  # upper circumcenter
    d.construct_intersection(
        g.pick_safe_click_on_line(l_pb, [Ap, os_pts[0], os_pts[1]], bounds=BOUNDS),
        g.pick_safe_click_on_circle(c_bR, [B, os_pts[0], os_pts[1]], bounds=BOUNDS),
    )
    d.label_point(O, "O")
    d.construct_circle(O, B); d.style(color="purple", pattern="solid", weight="medium")

    # H = reflect(O, N), and A = reflect(H, P) (lies on circumcircle and perp to BC through H!)
    H = r.reflect_point_across_point(d, O, N, label="H")
    A = r.reflect_point_across_point(d, H, P, label="A")
    d.construct_segment(A, B); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_segment(C, A); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_segment(A, H); d.style(color="green", pattern="solid", weight="thin")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s219_ex09.png")
    d.drag_vertex(N, [(1020, 760), (910, 820), N], step_dur=0.55)
    d.finish_problem("sketches/ch03/s219_ex09_given_B_C_N.gsp")


def build_s219_10(d: GSPDriver) -> None:
    """§219 Ex. 10: Construct triangle ABC given O, A in position and distances AH (dH) and AG (dG)."""
    d.begin_problem("videos/ch03_s219_ex10_given_O_A_AH_AG.mp4")
    # Given O, A -> circumcircle (O, OA). OA' = dH/2, AA' = 3/2 * dG -> A' = circle(O, dH/2) n circle(A, 3/2 dG)!
    O, A = (1080, 800), (960, 380)
    h1, h2 = (140, 220), (480, 220)   # dH = 340 -> OA' = 170
    g1, g2 = (140, 310), (500, 310)   # dG = 360 -> AA' = 540 (clean ~60 deg intersection with c_oh!)
    d.add_point(h1, "h1"); d.add_point(h2, "h2")
    d.construct_segment(h1, h2); d.style(color="green", pattern="solid", weight="medium")
    d.add_point(g1, "g1"); d.add_point(g2, "g2")
    d.construct_segment(g1, g2); d.style(color="orange", pattern="solid", weight="medium")

    # Half of dH: midpoint Mh of h1h2 -> segment h1Mh = dH/2
    Mh = g.midpoint(h1, h2); d.construct_midpoint(Mh, "Mh")
    d.construct_segment(h1, Mh); d.style(color="green", pattern="solid", weight="thin")
    # 3/2 of dG: midpoint Mg of g1g2, reflect Mg across g2 -> g3 has g1g3 = 3/2 dG!
    Mg = g.midpoint(g1, g2); d.construct_midpoint(Mg, "Mg")
    g3 = r.reflect_point_across_point(d, Mg, g2, label="g3")
    d.construct_segment(g1, g3); d.style(color="orange", pattern="solid", weight="thin")

    d.add_point(O, "O"); d.add_point(A, "A")
    d.construct_circle(O, A); d.style(color="purple", pattern="solid", weight="medium")
    c_o = g.Circle(O, g.dist(O, A))

    d.construct_circle_by_radius(O, g.lerp(h1, Mh, 0.5)); d.style(color="green", pattern="solid", weight="thin")
    d.construct_circle_by_radius(A, g.lerp(g2, g3, 0.5)); d.style(color="orange", pattern="solid", weight="thin")
    # Wait: click on segment g1g3 away from g2 and Mg -> lerp(g2, g3, 0.5) is on segment g1g3!
    c_oh = g.Circle(O, g.dist(h1, Mh))
    c_ag = g.Circle(A, g.dist(g1, g3))
    aps = g.circle_circle_intersect(c_oh, c_ag)
    Ap = max(aps, key=lambda pt: pt[1])  # lower A'
    d.construct_intersection(
        g.pick_safe_click_on_circle(c_oh, [aps[0], aps[1]], bounds=BOUNDS),
        g.pick_safe_click_on_circle(c_ag, [aps[0], aps[1]], bounds=BOUNDS),
    )
    Ap = r.find_actual_dot(d, Ap, radius=30)
    d.label_point(Ap, "A'")

    d.construct_segment(O, Ap); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_perp(Ap, g.midpoint(O, Ap)); d.style(color="sky", pattern="solid", weight="thin")
    l_bc = g.perp_line(Ap, g.Line(O, Ap))
    bc = g.line_circle_intersect(l_bc, c_o)
    B = bc[0] if bc[0][0] < bc[1][0] else bc[1]
    C = bc[1] if B == bc[0] else bc[0]
    d.construct_intersection(
        g.pick_safe_click_on_line(l_bc, [Ap, B, C], bounds=BOUNDS),
        g.pick_safe_click_on_circle(c_o, [A, B, C], bounds=BOUNDS),
    )
    B = r.find_actual_dot(d, B, radius=30)
    C = r.find_actual_dot(d, C, radius=30)
    d.label_point(B, "B"); d.label_point(C, "C")
    for U, V in [(A, B), (B, C), (C, A)]:
        d.construct_segment(U, V); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_segment(A, Ap); d.style(color="orange", pattern="dashed", weight="thin")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s219_ex10.png")
    d.drag_vertex(h2, [(540, 220), (420, 220), h2], step_dur=0.55)
    d.finish_problem("sketches/ch03/s219_ex10_given_O_A_AH_AG.gsp")


def build_s219_11(d: GSPDriver) -> None:
    """§219 Ex. 11: Construct triangle ABC given nine-point circle (N, r9), centroid G, and B - C."""
    d.begin_problem("videos/ch03_s219_ex11_given_ninepoint_G_BminusC.mp4")
    # Given nine-point circle (N, K), centroid G, and angle delta = B - C at W
    N, K, G = (1040, 810), (1040 + 210, 810), (1075, 830)
    W = (180, 310)
    d1 = (430, 310)
    delta_deg = 24.0
    d2 = (W[0] + 250 * math.cos(math.radians(delta_deg)), W[1] - 250 * math.sin(math.radians(delta_deg)))
    d.add_point(W, "W"); d.add_point(d1, "d1"); d.add_point(d2, "d2")
    d.construct_segment(W, d1); d.style(color="green", pattern="solid", weight="medium")
    d.construct_segment(W, d2); d.style(color="green", pattern="solid", weight="medium")

    d.add_point(N, "N"); d.add_point(K, "K"); d.add_point(G, "G")
    d.construct_circle(N, K); d.style(color="orange", pattern="solid", weight="medium")
    # Diameter KK' = 2*r9 = R
    Kp = r.reflect_point_across_point(d, K, N, label="K'")
    d.construct_segment(K, Kp); d.style(color="sky", pattern="solid", weight="thin")

    # Euler line: O = N + 3*(G - N), H = reflect(O, N)
    M1 = r.reflect_point_across_point(d, N, G, label="M1")
    O = r.reflect_point_across_point(d, G, M1, label="O")
    H = r.reflect_point_across_point(d, O, N, label="H")
    d.construct_circle_by_radius(O, g.lerp(K, Kp, 0.25)); d.style(color="purple", pattern="solid", weight="medium")
    c_o = g.Circle(O, g.dist(K, Kp))

    # Locus of A with <OAH = delta: center U on perp bisector of OH (through N) with <Q_o O U = delta where OQ_o perp OH
    d.construct_line(O, H); d.style(color="sky", pattern="solid", weight="thin")
    l_oh = g.Line(O, H)
    oh_safe = g.pick_safe_click_on_line(l_oh, [O, H, N, G, M1, K, Kp], bounds=BOUNDS)
    d.construct_perp(N, oh_safe); d.style(color="sky", pattern="solid", weight="thin")
    l_pb = g.perp_line(N, l_oh)
    d.construct_perp(O, oh_safe); d.style(color="sky", pattern="solid", weight="thin")
    l_o_perp = g.perp_line(O, l_oh)
    # Pick upper point Qo on l_o_perp
    v_oh = g.sub(H, O)
    v_perp = (-v_oh[1], v_oh[0]) if -v_oh[1] < 0 else (v_oh[1], -v_oh[0])
    # Wait: ensure v_perp points UP (negative y)
    if v_perp[1] > 0:
        v_perp = (-v_perp[0], -v_perp[1])
    u_perp = g.unit(v_perp)
    Qo = g.add(O, g.scale(u_perp, 160))
    d.add_point(Qo, "Qo")
    # Copy angle delta from ray O->Qo toward the side of H (which is CCW on screen = same orientation as W->d1 to W->d2!)
    sign_src = g.cross(g.sub(d1, W), g.sub(d2, W))
    sign_h = g.cross(g.sub(Qo, O), g.sub(H, O))
    same_ori = (sign_src * sign_h) > 0
    l_ou = r.copy_angle_to_ray(d, W, d1, d2, O, Qo, same_orientation=same_ori, ray_dst_exists=False)
    U = g.line_line_intersect(l_ou, l_pb)
    d.construct_intersection(
        g.pick_safe_click_on_ray(O, U, [O, Qo, U], bounds=BOUNDS),
        g.pick_safe_click_on_line(l_pb, [N, U], bounds=BOUNDS),
        "U",
    )
    U = r.find_actual_dot(d, U)
    d.construct_circle(U, O); d.style(color="green", pattern="solid", weight="thin")
    c_u = g.Circle(U, g.dist(U, O))

    # A = intersection of (U, UO) with circumcircle (O, R)
    as_pts = g.circle_circle_intersect(c_u, c_o)
    A = min(as_pts, key=lambda pt: pt[1])  # upper vertex A
    d.construct_intersection(
        g.pick_safe_click_on_circle(c_u, [O, H, as_pts[0], as_pts[1]], bounds=BOUNDS),
        g.pick_safe_click_on_circle(c_o, [as_pts[0], as_pts[1]], bounds=BOUNDS),
    )
    d.label_point(A, "A")
    A = r.find_actual_dot(d, A)

    d.construct_segment(A, H); d.style(color="sky", pattern="solid", weight="thin")
    P = g.midpoint(A, H); d.construct_midpoint(P, "P")
    Ap = r.reflect_point_across_point(d, P, N, label="A'")
    d.construct_segment(O, Ap); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_perp(Ap, g.midpoint(O, Ap)); d.style(color="sky", pattern="solid", weight="thin")
    l_bc = g.perp_line(Ap, g.Line(O, Ap))
    bc = g.line_circle_intersect(l_bc, c_o)
    B = bc[0] if bc[0][0] < bc[1][0] else bc[1]
    C = bc[1] if B == bc[0] else bc[0]
    # l_bc is ALREADY selected right after construct_perp+style; add c_o at bottom (95 deg) directly!
    co_click = c_o.point_at_angle(95.0)
    d.select_objects(co_click, clear_first=False)
    d.construct("intersection")
    B = r.find_actual_dot(d, B, radius=70)
    C = r.find_actual_dot(d, C, radius=70)
    d.label_point(B, "B"); d.label_point(C, "C")
    for U_p, V_p in [(A, B), (B, C), (C, A)]:
        d.construct_segment(U_p, V_p); d.style(color="blue", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s219_ex11.png")
    d.drag_vertex(d2, [(d2[0] - 25, d2[1] - 35), (d2[0] + 25, d2[1] + 25), d2], step_dur=0.55)
    d.finish_problem("sketches/ch03/s219_ex11_given_ninepoint_G_BminusC.gsp")


def build_s219_12(d: GSPDriver) -> None:
    """§219 Ex. 12: Construct triangle ABC given nine-point center N, vertex A, and foot E of altitude BE on AC."""
    d.begin_problem("videos/ch03_s219_ex12_given_N_A_E.mp4")
    # Pick clean coordinates from a real acute triangle: A=(900,320), B=(560,1040), C=(1440,980)
    A_ref, B_ref, C_ref = (900, 320), (560, 1040), (1440, 980)
    N = g.midpoint(g.circumcenter(A_ref, B_ref, C_ref), g.orthocenter(A_ref, B_ref, C_ref))
    E = g.Line(C_ref, A_ref).project(B_ref)
    A = A_ref
    d.add_point(N, "N"); d.add_point(A, "A"); d.add_point(E, "E")

    # Nine-point circle (N, NE); second intersection with line AE is B' = mid(A, C) -> C = reflect(A, B')!
    d.construct_circle(N, E); d.style(color="orange", pattern="solid", weight="medium")
    c_n = g.Circle(N, g.dist(N, E))
    d.construct_line(A, E); d.style(color="sky", pattern="solid", weight="thin")
    l_ac = g.Line(A, E)
    pts_ac = g.line_circle_intersect(l_ac, c_n)
    Bp = max(pts_ac, key=lambda pt: g.dist(pt, E))
    d.construct_intersection(
        g.pick_safe_click_on_line(l_ac, [A, E, Bp], bounds=BOUNDS),
        g.pick_safe_click_on_circle(c_n, [E, Bp], bounds=BOUNDS),
    )
    d.label_point(Bp, "B'")
    C = r.reflect_point_across_point(d, A, Bp, label="C")

    # Diameter Q'B' of (N) has length 2*r9 = R -> O is intersection of perp bisector of AC with circle(A, R)
    Q = r.reflect_point_across_point(d, Bp, N, label="Q")
    d.construct_segment(Bp, Q); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_perp(Bp, g.lerp(A, E, 0.5)); d.style(color="sky", pattern="solid", weight="thin")
    l_pb = g.perp_line(Bp, l_ac)
    d.construct_circle_by_radius(A, g.lerp(Bp, Q, 0.25)); d.style(color="sky", pattern="solid", weight="thin")
    c_aR = g.Circle(A, g.dist(Bp, Q))
    os_pts = g.line_circle_intersect(l_pb, c_aR)
    O = min(os_pts, key=lambda pt: g.dist(pt, N))  # circumcenter closest to N (actually O_ref!)
    d.construct_intersection(
        g.pick_safe_click_on_line(l_pb, [Bp, os_pts[0], os_pts[1]], bounds=BOUNDS),
        g.pick_safe_click_on_circle(c_aR, [A, os_pts[0], os_pts[1]], bounds=BOUNDS),
    )
    d.label_point(O, "O")
    d.construct_circle(O, A); d.style(color="purple", pattern="solid", weight="medium")

    # H = reflect(O, N), B = reflect(H, Q) (since Q = mid(H, B)!)
    H = r.reflect_point_across_point(d, O, N, label="H")
    B = r.reflect_point_across_point(d, H, Q, label="B")
    for U_p, V_p in [(A, B), (B, C), (C, A)]:
        d.construct_segment(U_p, V_p); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_segment(B, E); d.style(color="green", pattern="solid", weight="medium")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s219_ex12.png")
    d.drag_vertex(E, [(E[0] + 30, E[1] - 25), (E[0] - 25, E[1] + 20), E], step_dur=0.55)
    d.finish_problem("sketches/ch03/s219_ex12_given_N_A_E.gsp")


def build_s219_13(d: GSPDriver) -> None:
    """§219 Ex. 13: Construct triangle ABC given nine-point center N, vertex A, and foot D of altitude AD."""
    d.begin_problem("videos/ch03_s219_ex13_given_N_A_D.mp4")
    A, D, N = (900, 310), (900, 1000), (1010, 770)
    d.add_point(N, "N"); d.add_point(A, "A"); d.add_point(D, "D")

    # Nine-point circle (N, ND); line AD meets (N) again at P = mid(A, H); perp to AD at D is BC!
    d.construct_circle(N, D); d.style(color="orange", pattern="solid", weight="medium")
    c_n = g.Circle(N, g.dist(N, D))
    d.construct_line(A, D); d.style(color="green", pattern="solid", weight="thin")
    l_ad = g.Line(A, D)
    pts_ad = g.line_circle_intersect(l_ad, c_n)
    P = max(pts_ad, key=lambda pt: g.dist(pt, D))
    d.construct_intersection(
        g.pick_safe_click_on_line(l_ad, [A, D, P], bounds=BOUNDS),
        g.pick_safe_click_on_circle(c_n, [D, P], bounds=BOUNDS),
    )
    d.label_point(P, "P")

    # H = reflect(A, P), O = reflect(H, N), circumcircle (O, OA) meets line BC (perp to AD at D) at B, C!
    H = r.reflect_point_across_point(d, A, P, label="H")
    O = r.reflect_point_across_point(d, H, N, label="O")
    d.construct_circle(O, A); d.style(color="purple", pattern="solid", weight="medium")
    c_o = g.Circle(O, g.dist(O, A))

    d.construct_perp(D, g.lerp(A, P, 0.5)); d.style(color="sky", pattern="solid", weight="thin")
    l_bc = g.perp_line(D, l_ad)
    bc = g.line_circle_intersect(l_bc, c_o)
    B = bc[0] if bc[0][0] < bc[1][0] else bc[1]
    C = bc[1] if B == bc[0] else bc[0]
    d.construct_intersection(
        g.pick_safe_click_on_line(l_bc, [D, B, C], bounds=BOUNDS),
        g.pick_safe_click_on_circle(c_o, [A, B, C], bounds=BOUNDS),
    )
    d.label_point(B, "B"); d.label_point(C, "C")
    for U_p, V_p in [(A, B), (B, C), (C, A)]:
        d.construct_segment(U_p, V_p); d.style(color="blue", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s219_ex13.png")
    d.drag_vertex(N, [(1060, 740), (960, 810), N], step_dur=0.55)
    d.finish_problem("sketches/ch03/s219_ex13_given_N_A_D.gsp")


def build_s219_14(d: GSPDriver) -> None:
    """§219 Ex. 14: Construct triangle ABC given midpoint A' of BC, midpoint M of arc BC, and Euler point P of A."""
    d.begin_problem("videos/ch03_s219_ex14_given_Ap_M_P.mp4")
    # Reference triangle A=(880,310), B=(560,960), C=(1440,960) -> A'=(1000,960), O=(1000,740)...
    A_ref, B_ref, C_ref = (860, 310), (560, 960), (1440, 960)
    O_ref = g.circumcenter(A_ref, B_ref, C_ref)
    R_ref = g.dist(O_ref, A_ref)
    H_ref = g.orthocenter(A_ref, B_ref, C_ref)
    Ap = g.midpoint(B_ref, C_ref)
    P = g.midpoint(A_ref, H_ref)
    M = (O_ref[0], O_ref[1] + R_ref)  # midpoint of lower arc BC
    d.add_point(Ap, "A'"); d.add_point(M, "M"); d.add_point(P, "P")

    # N = mid(A', P), nine-point circle (N, NA'), R = A'P!
    d.construct_segment(Ap, P); d.style(color="sky", pattern="solid", weight="thin")
    N = g.midpoint(Ap, P); d.construct_midpoint(N, "N")
    d.construct_circle(N, Ap); d.style(color="orange", pattern="solid", weight="medium")

    # O lies on ray M -> A' at distance R = A'P from M!
    O = r.lay_off_on_ray(d, M, Ap, g.lerp(Ap, P, 0.25), g.dist(Ap, P),
                         label="O", hide_ray=False, hide_dir_pt=False, ray_already_exists=False)
    d.construct_circle(O, M); d.style(color="purple", pattern="solid", weight="medium")
    c_o = g.Circle(O, g.dist(O, M))

    # B, C = perp to MA' at A' intersected with (O, OM); H = reflect(O, N), A = reflect(H, P)
    d.construct_perp(Ap, g.midpoint(M, Ap)); d.style(color="sky", pattern="solid", weight="thin")
    l_bc = g.perp_line(Ap, g.Line(M, Ap))
    bc = g.line_circle_intersect(l_bc, c_o)
    B = bc[0] if bc[0][0] < bc[1][0] else bc[1]
    C = bc[1] if B == bc[0] else bc[0]
    d.construct_intersection(
        g.pick_safe_click_on_line(l_bc, [Ap, B, C], bounds=BOUNDS),
        g.pick_safe_click_on_circle(c_o, [M, B, C], bounds=BOUNDS),
    )
    d.label_point(B, "B"); d.label_point(C, "C")
    H = r.reflect_point_across_point(d, O, N, label="H")
    A = r.reflect_point_across_point(d, H, P, label="A")
    for U_p, V_p in [(A, B), (B, C), (C, A)]:
        d.construct_segment(U_p, V_p); d.style(color="blue", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s219_ex14.png")
    d.drag_vertex(P, [(P[0] + 45, P[1] - 20), (P[0] - 40, P[1] + 20), P], step_dur=0.55)
    d.finish_problem("sketches/ch03/s219_ex14_given_Ap_M_P.gsp")


def build_s219_15(d: GSPDriver) -> None:
    """§219 Ex. 15: Fixed base BC and constant R => nine-point circle is tangent to fixed circle (A', R)."""
    d.begin_problem("videos/ch03_s219_ex15_ninepoint_tangent_fixed_circle.mp4")
    O, R = (1020, 740), 360.0
    K = (O[0] + R, O[1])
    d.add_point(O, "O"); d.add_point(K, "K")
    d.construct_circle(O, K); d.style(color="purple", pattern="solid", weight="medium")
    c_o = g.Circle(O, R)

    # Fixed B, C on (O, K), variable A on (O, K)
    B = g.circle_point_at_angle(O, R, 142)
    C = g.circle_point_at_angle(O, R, 38)
    A = g.circle_point_at_angle(O, R, -112)
    d.add_point(B, "B"); d.add_point(C, "C"); d.add_point(A, "A")
    for U, V in [(A, B), (B, C), (C, A)]:
        d.construct_segment(U, V); d.style(color="blue", pattern="solid", weight="thick")
    Ap = g.midpoint(B, C); d.construct_midpoint(Ap, "A'")

    # Fixed tangent circle (A', R = OK)
    d.construct_segment(O, K); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_circle_by_radius(Ap, g.midpoint(O, K)); d.style(color="red", pattern="solid", weight="thick")

    # Nine-point circle (N, NA') rolls inside (A', R) tangent to it!
    d.invoke_tool("Orthocenter", A, B, C)
    H = g.orthocenter(A, B, C); d.label_point(H, "H")
    d.construct_segment(O, H); d.style(color="sky", pattern="solid", weight="thin")
    N = g.midpoint(O, H); d.construct_midpoint(N, "N")
    d.construct_circle(N, Ap); d.style(color="green", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s219_ex15.png")
    A1 = g.circle_point_at_angle(O, R, -65)
    A2 = g.circle_point_at_angle(O, R, -145)
    d.drag_vertex(A, [A1, A2, A], step_dur=0.6)
    d.finish_problem("sketches/ch03/s219_ex15_ninepoint_tangent_fixed_circle.gsp")


def build_s219_16(d: GSPDriver) -> None:
    """§219 Ex. 16: Fixed vertex A and fixed nine-point circle (N, r9) => H describes circle (refl_N(A), 2*r9)."""
    d.begin_problem("videos/ch03_s219_ex16_locus_H_fixed_A_ninepoint.mp4")
    A, N = (920, 300), (1040, 740)
    K = (1040 + 185, 740)
    d.add_point(A, "A"); d.add_point(N, "N"); d.add_point(K, "K")
    d.construct_circle(N, K); d.style(color="orange", pattern="solid", weight="thick")
    c_n = g.Circle(N, g.dist(N, K))

    # Fixed locus circle for H: center Nh = reflect(A, N), radius 2*r9 = dist(Nh, reflect(A, K))
    Nh = r.reflect_point_across_point(d, A, N, label="Nh")
    Kh = r.reflect_point_across_point(d, A, K, label="Kh")
    d.construct_circle(Nh, Kh); d.style(color="red", pattern="solid", weight="thick")

    # Free Euler point P on nine-point circle -> H = reflect(A, P), O = reflect(H, N), A' = reflect(P, N), B, C!
    P = g.circle_point_at_angle(N, g.dist(N, K), -120)
    d.add_point(P, "P")
    H = r.reflect_point_across_point(d, A, P, label="H")
    O = r.reflect_point_across_point(d, H, N, label="O")
    Ap = r.reflect_point_across_point(d, P, N, label="A'")
    d.construct_circle(O, A); d.style(color="purple", pattern="solid", weight="thin")
    c_o = g.Circle(O, g.dist(O, A))
    d.construct_segment(O, Ap); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_perp(Ap, g.midpoint(O, Ap)); d.style(color="sky", pattern="solid", weight="thin")
    l_bc = g.perp_line(Ap, g.Line(O, Ap))
    bc = g.line_circle_intersect(l_bc, c_o)
    B = bc[0] if bc[0][0] < bc[1][0] else bc[1]
    C = bc[1] if B == bc[0] else bc[0]
    # l_bc is ALREADY selected right after construct_perp+style; add c_o at bottom (95 deg) directly!
    co_click = c_o.point_at_angle(95.0)
    d.select_objects(co_click, clear_first=False)
    d.construct("intersection")
    B = r.find_actual_dot(d, B, radius=70)
    C = r.find_actual_dot(d, C, radius=70)
    d.label_point(B, "B"); d.label_point(C, "C")
    for U, V in [(A, B), (B, C), (C, A)]:
        d.construct_segment(U, V); d.style(color="blue", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s219_ex16.png")
    P1 = g.circle_point_at_angle(N, g.dist(N, K), -85)
    P2 = g.circle_point_at_angle(N, g.dist(N, K), -150)
    d.drag_vertex(P, [P1, P2, P], step_dur=0.6)
    d.finish_problem("sketches/ch03/s219_ex16_locus_H_fixed_A_ninepoint.gsp")


def build_s219_17(d: GSPDriver) -> None:
    """§219 Ex. 17: Fixed H, midpoint A' of BC, and direction of BC => locus of N is perp bisector of A'D."""
    d.begin_problem("videos/ch03_s219_ex17_locus_N_fixed_H_Ap_dirBC.mp4")
    H, Ap, U = (880, 680), (1080, 1020), (1480, 1020)
    d.add_point(H, "H"); d.add_point(Ap, "A'"); d.add_point(U, "U")
    d.construct_line(Ap, U); d.style(color="sky", pattern="solid", weight="thin")
    l_bc = g.Line(Ap, U)

    # Fixed foot D of H on BC, fixed locus line = perp bisector of A'D!
    d.construct_perp(H, g.midpoint(Ap, U)); d.style(color="sky", pattern="solid", weight="thin")
    D = l_bc.project(H)
    d.construct_intersection(g.midpoint(H, D), g.lerp(Ap, U, 0.35), "D")
    d.construct_segment(Ap, D); d.style(color="sky", pattern="solid", weight="thin")
    Md = g.midpoint(Ap, D); d.construct_midpoint(Md, "Md")
    d.construct_perp(Md, g.lerp(Ap, D, 0.25)); d.style(color="red", pattern="solid", weight="thick")

    # Variable O on perp to BC at A' -> N = mid(H, O) stays on the red locus line!
    d.construct_perp(Ap, g.lerp(Ap, U, 0.65)); d.style(color="sky", pattern="solid", weight="thin")
    O = (1080, 760)
    d.add_point(O, "O")
    d.construct_segment(H, O); d.style(color="orange", pattern="solid", weight="thin")
    N = g.midpoint(H, O); d.construct_midpoint(N, "N")
    P = r.reflect_point_across_point(d, Ap, N, label="P")
    A = r.reflect_point_across_point(d, H, P, label="A")
    d.construct_circle(O, A); d.style(color="purple", pattern="solid", weight="thin")
    c_o = g.Circle(O, g.dist(O, A))
    bc = g.line_circle_intersect(l_bc, c_o)
    B = bc[0] if bc[0][0] < bc[1][0] else bc[1]
    C = bc[1] if B == bc[0] else bc[0]
    d.construct_intersection(
        g.pick_safe_click_on_line(l_bc, [D, Ap, U, B, C], bounds=BOUNDS),
        g.pick_safe_click_on_circle(c_o, [A, B, C], bounds=BOUNDS),
    )
    d.label_point(B, "B"); d.label_point(C, "C")
    for U_p, V_p in [(A, B), (B, C), (C, A)]:
        d.construct_segment(U_p, V_p); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_circle(N, Ap); d.style(color="green", pattern="solid", weight="medium")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s219_ex17.png")
    d.drag_vertex(O, [(1080, 660), (1080, 840), O], step_dur=0.55)
    d.finish_problem("sketches/ch03/s219_ex17_locus_N_fixed_H_Ap_dirBC.gsp")


def build_s219_18(d: GSPDriver) -> None:
    """§219 Ex. 18: Fixed circumcircle (O, R) and fixed orthocenter H => nine-point circle is fixed."""
    d.begin_problem("videos/ch03_s219_ex18_fixed_circumcircle_H_fixed_ninepoint.mp4")
    O, R = (1020, 760), 390.0
    K = (O[0] + R, O[1])
    H = (930, 680)
    d.add_point(O, "O"); d.add_point(K, "K"); d.add_point(H, "H")
    d.construct_circle(O, K); d.style(color="purple", pattern="solid", weight="medium")
    c_o = g.Circle(O, R)

    # Fixed nine-point center N = mid(O, H) and fixed nine-point radius = R/2 = OM_k!
    d.construct_segment(O, H); d.style(color="sky", pattern="solid", weight="thin")
    N = g.midpoint(O, H); d.construct_midpoint(N, "N")
    d.construct_segment(O, K); d.style(color="sky", pattern="solid", weight="thin")
    Mk = g.midpoint(O, K); d.construct_midpoint(Mk, "Mk")
    d.construct_segment(O, Mk); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_circle_by_radius(N, g.lerp(O, Mk, 0.5)); d.style(color="red", pattern="solid", weight="thick")

    # Variable A on (O, K) -> P = mid(A, H), A' = reflect(P, N), perp to OA' at A' meets (O) at B, C
    A = g.circle_point_at_angle(O, R, -112)
    d.add_point(A, "A")
    d.construct_segment(A, H); d.style(color="green", pattern="solid", weight="thin")
    P = g.midpoint(A, H); d.construct_midpoint(P, "P")
    Ap = r.reflect_point_across_point(d, P, N, label="A'")
    d.construct_segment(O, Ap); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_perp(Ap, g.midpoint(O, Ap)); d.style(color="sky", pattern="solid", weight="thin")
    l_bc = g.perp_line(Ap, g.Line(O, Ap))
    bc = g.line_circle_intersect(l_bc, c_o)
    B = bc[0] if bc[0][0] < bc[1][0] else bc[1]
    C = bc[1] if B == bc[0] else bc[0]
    d.construct_intersection(
        g.pick_safe_click_on_line(l_bc, [Ap, B, C], bounds=BOUNDS),
        g.pick_safe_click_on_circle(c_o, [K, A, B, C], bounds=BOUNDS),
    )
    d.label_point(B, "B"); d.label_point(C, "C")
    for U, V in [(A, B), (B, C), (C, A)]:
        d.construct_segment(U, V); d.style(color="blue", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s219_ex18.png")
    A1 = g.circle_point_at_angle(O, R, -75)
    A2 = g.circle_point_at_angle(O, R, -145)
    d.drag_vertex(A, [A1, A2, A], step_dur=0.6)
    d.finish_problem("sketches/ch03/s219_ex18_fixed_circumcircle_H_fixed_ninepoint.gsp")


# ============================================================================
# §228 (p. 111, Exercises 1–10 — The Orthocentric Quadrilateral)
# ============================================================================

def build_s228_01(d: GSPDriver) -> None:
    """§228 Ex. 1: Euler lines of the four triangles of an orthocentric group concur at N."""
    d.begin_problem("videos/ch03_s228_ex01_four_euler_lines_concur.mp4")
    A, B, C = _tri(d, (920, 360), (620, 1020), (1400, 980))
    d.invoke_tool("Circumcircle", A, B, C)
    O = g.circumcenter(A, B, C); d.label_point(O, "O")
    d.invoke_tool("Orthocenter", A, B, C)
    H = g.orthocenter(A, B, C); d.label_point(H, "H")
    d.construct_segment(O, H); d.style(color="red", pattern="solid", weight="thick")
    N = g.midpoint(O, H); d.construct_midpoint(N, "N")

    # Circumcenters Oa, Ob, Oc of HBC, HCA, HAB are reflections of A, B, C across N!
    Oa = r.reflect_point_across_point(d, A, N, label="Oa")
    Ob = r.reflect_point_across_point(d, B, N, label="Ob")
    Oc = r.reflect_point_across_point(d, C, N, label="Oc")
    # Four Euler lines: OH, Oa-A, Ob-B, Oc-C all concur at N!
    d.construct_segment(Oa, A); d.style(color="green", pattern="solid", weight="thick")
    d.construct_segment(Ob, B); d.style(color="orange", pattern="solid", weight="thick")
    d.construct_segment(Oc, C); d.style(color="purple", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s228_ex01.png")
    d.drag_vertex(A, [(1050, 340), (800, 400), A], step_dur=0.55)
    d.finish_problem("sketches/ch03/s228_ex01_four_euler_lines_concur.gsp")


def build_s228_02(d: GSPDriver) -> None:
    """§228 Ex. 2: Symmetric of O wrt BC coincides with symmetric of A wrt N."""
    d.begin_problem("videos/ch03_s228_ex02_refl_O_BC_equals_refl_A_N.mp4")
    A, B, C = _tri(d, (920, 320), (580, 960), (1440, 930))
    d.invoke_tool("Circumcircle", A, B, C)
    O = g.circumcenter(A, B, C); d.label_point(O, "O")
    d.invoke_tool("Orthocenter", A, B, C)
    H = g.orthocenter(A, B, C); d.label_point(H, "H")
    d.construct_segment(O, H); d.style(color="orange", pattern="solid", weight="medium")
    N = g.midpoint(O, H); d.construct_midpoint(N, "N")
    Ap = g.midpoint(B, C); d.construct_midpoint(Ap, "A'")

    # Symmetric of O wrt BC is reflect(O, A')!
    Oa = r.reflect_point_across_point(d, O, Ap, label="Oa")
    d.construct_segment(O, Oa); d.style(color="green", pattern="solid", weight="thick")
    d.construct_segment(A, Oa); d.style(color="red", pattern="solid", weight="thick")
    d.construct_circle(Oa, B); d.style(color="purple", pattern="dashed", weight="thin")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s228_ex02.png")
    d.drag_vertex(A, [(1050, 310), (800, 360), A], step_dur=0.55)
    d.finish_problem("sketches/ch03/s228_ex02_refl_O_BC_equals_refl_A_N.gsp")


def build_s228_03(d: GSPDriver) -> None:
    """§228 Ex. 3: Orthocentric group (A,B,C,H) are centroids of another orthocentric group via homothety (N, -3)."""
    d.begin_problem("videos/ch03_s228_ex03_homothety_neg3_centroids.mp4")
    # Compact inner triangle so -3x homothetic image fits comfortably on canvas!
    A, B, C = _tri(d, (980, 620), (880, 820), (1140, 810))
    d.invoke_tool("Circumcircle", A, B, C)
    O = g.circumcenter(A, B, C); d.label_point(O, "O")
    d.invoke_tool("Orthocenter", A, B, C)
    H = g.orthocenter(A, B, C); d.label_point(H, "H")
    d.construct_segment(O, H); d.style(color="orange", pattern="solid", weight="thin")
    N = g.midpoint(O, H); d.construct_midpoint(N, "N")

    # Helper: P1 = N - 3*(P - N) via P' = refl(P, N), P2 = refl(N, P'), P1 = refl(P', P2)
    def hom_neg3(P: g.Pt, lbl: str) -> g.Pt:
        P_r1 = r.reflect_point_across_point(d, P, N)
        P_r2 = r.reflect_point_across_point(d, N, P_r1)
        P_r3 = r.reflect_point_across_point(d, P_r1, P_r2, label=lbl)
        return P_r3

    A1 = hom_neg3(A, "A1")
    B1 = hom_neg3(B, "B1")
    C1 = hom_neg3(C, "C1")
    H1 = hom_neg3(H, "H1")
    for U, V in [(A1, B1), (B1, C1), (C1, A1)]:
        d.construct_segment(U, V); d.style(color="red", pattern="solid", weight="thick")
    for U, V in [(A, A1), (B, B1), (C, C1), (H, H1)]:
        d.construct_segment(U, V); d.style(color="green", pattern="dashed", weight="thin")
    # Verify H is centroid of A1B1C1 by drawing medians of A1B1C1!
    M_a1 = g.midpoint(B1, C1); d.construct_midpoint(M_a1, "M1")
    M_b1 = g.midpoint(C1, A1); d.construct_midpoint(M_b1, "M2")
    d.construct_segment(A1, M_a1); d.style(color="orange", pattern="solid", weight="thin")
    d.construct_segment(B1, M_b1); d.style(color="orange", pattern="solid", weight="thin")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s228_ex03.png")
    d.drag_vertex(A, [(1020, 600), (945, 645), A], step_dur=0.55)
    d.finish_problem("sketches/ch03/s228_ex03_homothety_neg3_centroids.gsp")


def build_s228_04(d: GSPDriver) -> None:
    """§228 Ex. 4: Circumcenters and centroids of orthocentric group are homothetic from N with ratio 3."""
    d.begin_problem("videos/ch03_s228_ex04_circumcenters_centroids_homothety3.mp4")
    A, B, C = _tri(d, (920, 350), (600, 1020), (1400, 980))
    d.invoke_tool("Circumcircle", A, B, C)
    O = g.circumcenter(A, B, C); d.label_point(O, "O")
    d.invoke_tool("Orthocenter", A, B, C)
    H = g.orthocenter(A, B, C); d.label_point(H, "H")
    d.construct_segment(O, H); d.style(color="orange", pattern="solid", weight="thin")
    N = g.midpoint(O, H); d.construct_midpoint(N, "N")

    # 4 centroids FIRST (before OaObOc crosses BC!): G of ABC, Ga of HBC, Gb of HCA, Gc of HAB
    G = _centroid(d, A, B, C, "G", sides_exist=True)
    Ga = _centroid(d, H, B, C, "Ga", sides_exist=False)
    Gb = _centroid(d, H, C, A, "Gb", sides_exist=False)
    Gc = _centroid(d, H, A, B, "Gc", sides_exist=False)
    for U, V in [(Ga, Gb), (Gb, Gc), (Gc, Ga)]:
        d.construct_segment(U, V); d.style(color="green", pattern="solid", weight="thick")

    # 4 circumcenters: O, Oa, Ob, Oc
    Oa = r.reflect_point_across_point(d, A, N, label="Oa")
    Ob = r.reflect_point_across_point(d, B, N, label="Ob")
    Oc = r.reflect_point_across_point(d, C, N, label="Oc")
    for U, V in [(Oa, Ob), (Ob, Oc), (Oc, Oa)]:
        d.construct_segment(U, V); d.style(color="purple", pattern="solid", weight="thick")

    # Homothetic rays from N through (G, O), (Ga, Oa), (Gb, Ob), (Gc, Oc)
    for P_in, P_out in [(G, O), (Ga, Oa), (Gb, Ob), (Gc, Oc)]:
        d.construct_segment(N, P_out); d.style(color="red", pattern="dashed", weight="thin")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s228_ex04.png")
    d.drag_vertex(A, [(1050, 340), (800, 390), A], step_dur=0.55)
    d.finish_problem("sketches/ch03/s228_ex04_circumcenters_centroids_homothety3.gsp")


def build_s228_05(d: GSPDriver) -> None:
    """§228 Ex. 5: OaObOc congruent to ABC, parallel sides, circumcenter H, orthocenter O."""
    d.begin_problem("videos/ch03_s228_ex05_OaObOc_congruent_ABC.mp4")
    A, B, C = _tri(d, (920, 380), (620, 990), (1380, 960))
    d.invoke_tool("Circumcircle", A, B, C)
    O = g.circumcenter(A, B, C); d.label_point(O, "O")
    d.invoke_tool("Orthocenter", A, B, C)
    H = g.orthocenter(A, B, C); d.label_point(H, "H")
    d.construct_segment(O, H); d.style(color="orange", pattern="solid", weight="medium")
    N = g.midpoint(O, H); d.construct_midpoint(N, "N")

    # Build Oa, Ob, Oc via Circumcircle of HBC, HCA, HAB (or reflect A,B,C across N)
    Oa = r.reflect_point_across_point(d, A, N, label="Oa")
    Ob = r.reflect_point_across_point(d, B, N, label="Ob")
    Oc = r.reflect_point_across_point(d, C, N, label="Oc")
    for U, V in [(Oa, Ob), (Ob, Oc), (Oc, Oa)]:
        d.construct_segment(U, V); d.style(color="red", pattern="solid", weight="thick")
    d.construct_circle(H, Oa); d.style(color="green", pattern="solid", weight="medium")
    for U, V in [(A, Oa), (B, Ob), (C, Oc)]:
        d.construct_segment(U, V); d.style(color="sky", pattern="dashed", weight="thin")
    # Show O is orthocenter of OaObOc (OaO perp ObOc etc.)
    d.construct_segment(Oa, O); d.style(color="purple", pattern="solid", weight="thin")
    d.construct_segment(Ob, O); d.style(color="purple", pattern="solid", weight="thin")
    d.construct_segment(Oc, O); d.style(color="purple", pattern="solid", weight="thin")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s228_ex05.png")
    d.drag_vertex(A, [(1050, 360), (800, 410), A], step_dur=0.55)
    d.finish_problem("sketches/ch03/s228_ex05_OaObOc_congruent_ABC.gsp")


def build_s228_06(d: GSPDriver) -> None:
    """§228 Ex. 6: Centroids GaGbGc of HBC, HCA, HAB form triangle similar to ABC with orthocenter G."""
    d.begin_problem("videos/ch03_s228_ex06_GaGbGc_similar_orthocenter_G.mp4")
    A, B, C = _tri(d, (920, 290), (540, 1050), (1460, 1000))
    d.invoke_tool("Orthocenter", A, B, C)
    H = g.orthocenter(A, B, C); d.label_point(H, "H")
    G = _centroid(d, A, B, C, "G", sides_exist=True)
    Ga = _centroid(d, H, B, C, "Ga", sides_exist=False)
    Gb = _centroid(d, H, C, A, "Gb", sides_exist=False)
    Gc = _centroid(d, H, A, B, "Gc", sides_exist=False)

    for U, V in [(Ga, Gb), (Gb, Gc), (Gc, Ga)]:
        d.construct_segment(U, V); d.style(color="red", pattern="solid", weight="thick")
    # Altitudes of GaGbGc pass right through G!
    d.construct_perp(Ga, g.midpoint(Gb, Gc)); d.style(color="green", pattern="solid", weight="medium")
    d.construct_perp(Gb, g.midpoint(Gc, Ga)); d.style(color="green", pattern="solid", weight="medium")
    d.construct_perp(Gc, g.midpoint(Ga, Gb)); d.style(color="green", pattern="solid", weight="medium")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s228_ex06.png")
    d.drag_vertex(A, [(1060, 280), (800, 340), A], step_dur=0.55)
    d.finish_problem("sketches/ch03/s228_ex06_GaGbGc_similar_orthocenter_G.gsp")


def build_s228_07(d: GSPDriver) -> None:
    """§228 Ex. 7: Construct triangle ABC given the feet D, E, F of its altitudes."""
    d.begin_problem("videos/ch03_s228_ex07_given_feet_D_E_F.mp4")
    # Choose D, E, F as orthic triangle of a nice acute triangle so A, B, C sit cleanly on canvas!
    A_ref, B_ref, C_ref = (920, 310), (540, 1060), (1480, 1000)
    D = g.Line(B_ref, C_ref).project(A_ref)
    E = g.Line(C_ref, A_ref).project(B_ref)
    F = g.Line(A_ref, B_ref).project(C_ref)
    d.add_point(D, "D"); d.add_point(E, "E"); d.add_point(F, "F")
    for U, V in [(D, E), (E, F), (F, D)]:
        d.construct_segment(U, V); d.style(color="green", pattern="solid", weight="thick")

    # Internal angle bisectors of DEF are altitudes of ABC and concur at H!
    d.construct_angle_bisector(E, D, F); d.style(color="orange", pattern="solid", weight="thin")
    d.construct_angle_bisector(F, E, D); d.style(color="orange", pattern="solid", weight="thin")
    d.construct_angle_bisector(D, F, E); d.style(color="orange", pattern="solid", weight="thin")
    H = g.incenter(D, E, F)
    d.construct_intersection(g.midpoint(D, H), g.midpoint(E, H), "H")

    # External bisectors (perps to DH, EH, FH at D, E, F) are side lines BC, CA, AB!
    d.construct_perp(D, g.midpoint(D, H)); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_perp(E, g.midpoint(E, H)); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_perp(F, g.midpoint(F, H)); d.style(color="sky", pattern="solid", weight="thin")
    l_bc = g.perp_line(D, g.Line(D, H))
    l_ca = g.perp_line(E, g.Line(E, H))
    l_ab = g.perp_line(F, g.Line(F, H))

    A = g.line_line_intersect(l_ab, l_ca)
    B = g.line_line_intersect(l_ab, l_bc)
    C = g.line_line_intersect(l_bc, l_ca)
    d.construct_intersection(g.midpoint(F, A), g.midpoint(E, A), "A")
    d.construct_intersection(g.midpoint(F, B), g.midpoint(D, B), "B")
    d.construct_intersection(g.midpoint(D, C), g.midpoint(E, C), "C")
    for U, V in [(A, B), (B, C), (C, A)]:
        d.construct_segment(U, V); d.style(color="blue", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s228_ex07.png")
    d.drag_vertex(D, [(D[0] + 40, D[1] - 25), (D[0] - 35, D[1] + 20), D], step_dur=0.55)
    d.finish_problem("sketches/ch03/s228_ex07_given_feet_D_E_F.gsp")


def build_s228_08(d: GSPDriver) -> None:
    """§228 Ex. 8: Construct triangle ABC given nine-point center N and circumcenters Ob, Oc of CAH, ABH."""
    d.begin_problem("videos/ch03_s228_ex08_given_N_Ob_Oc.mp4")
    # Pick clean reference triangle -> compute N, Ob, Oc!
    A_ref, B_ref, C_ref = (920, 340), (600, 1020), (1400, 980)
    O_ref = g.circumcenter(A_ref, B_ref, C_ref)
    H_ref = g.orthocenter(A_ref, B_ref, C_ref)
    N = g.midpoint(O_ref, H_ref)
    Ob = g.sub(g.scale(N, 2), B_ref)
    Oc = g.sub(g.scale(N, 2), C_ref)
    d.add_point(N, "N"); d.add_point(Ob, "Ob"); d.add_point(Oc, "Oc")

    # Step 1: B = reflect(Ob, N), C = reflect(Oc, N)!
    B = r.reflect_point_across_point(d, Ob, N, label="B")
    C = r.reflect_point_across_point(d, Oc, N, label="C")
    # Step 2: Circle(Ob, ObC) and Circle(Oc, OcB) intersect at A and H!
    d.construct_circle(Ob, C); d.style(color="purple", pattern="solid", weight="medium")
    d.construct_circle(Oc, B); d.style(color="green", pattern="solid", weight="medium")
    c_ob = g.Circle(Ob, g.dist(Ob, C))
    c_oc = g.Circle(Oc, g.dist(Oc, B))
    pts = g.circle_circle_intersect(c_ob, c_oc)
    A = min(pts, key=lambda pt: pt[1])
    H = max(pts, key=lambda pt: pt[1])
    d.construct_intersection(
        g.pick_safe_click_on_circle(c_ob, [C, A, H], bounds=BOUNDS),
        g.pick_safe_click_on_circle(c_oc, [B, A, H], bounds=BOUNDS),
    )
    d.label_point(A, "A"); d.label_point(H, "H")
    for U, V in [(A, B), (B, C), (C, A)]:
        d.construct_segment(U, V); d.style(color="blue", pattern="solid", weight="thick")
    O = r.reflect_point_across_point(d, H, N, label="O")
    d.construct_circle(O, A); d.style(color="orange", pattern="dashed", weight="thin")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s228_ex08.png")
    d.drag_vertex(N, [(N[0] + 35, N[1] - 25), (N[0] - 30, N[1] + 25), N], step_dur=0.55)
    d.finish_problem("sketches/ch03/s228_ex08_given_N_Ob_Oc.gsp")


def build_s228_09(d: GSPDriver) -> None:
    """§228 Ex. 9: Algebraic sum of distances of (A,B,C,H) from any line through N is zero."""
    d.begin_problem("videos/ch03_s228_ex09_signed_distances_line_through_N.mp4")
    A, B, C = _tri(d, (900, 310), (560, 1020), (1460, 970))
    d.invoke_tool("Circumcircle", A, B, C)
    O = g.circumcenter(A, B, C); d.label_point(O, "O")
    d.invoke_tool("Orthocenter", A, B, C)
    H = g.orthocenter(A, B, C); d.label_point(H, "H")
    d.construct_segment(O, H); d.style(color="sky", pattern="solid", weight="thin")
    N = g.midpoint(O, H); d.construct_midpoint(N, "N")

    # Arbitrary line l through N (via free point U)
    U = (1460, 620)
    d.add_point(U, "U")
    d.construct_line(N, U); d.style(color="red", pattern="solid", weight="thick")
    l_n = g.Line(N, U)
    l_click = g.lerp(N, U, 0.65)

    # Drop perpendiculars from A, B, C, H to line NU
    for P, lbl, col in [(A, "Al", "green"), (B, "Bl", "green"), (C, "Cl", "green"), (H, "Hl", "orange")]:
        d.construct_perp(P, l_click); d.style(color="sky", pattern="solid", weight="thin")
        Pl = l_n.project(P)
        d.construct_intersection(
            g.midpoint(P, Pl),
            g.pick_safe_click_on_line(l_n, [N, U, Pl], bounds=BOUNDS),
            lbl,
        )
        d.construct_segment(P, Pl); d.style(color=col, pattern="solid", weight="thick")

    # Also show A' = mid(B, C) and P = mid(A, H) have equal & opposite distances (since N = mid(A', P))!
    Ap = g.midpoint(B, C); d.construct_midpoint(Ap, "A'")
    d.construct_segment(A, H); d.style(color="sky", pattern="solid", weight="thin")
    P_eu = g.midpoint(A, H); d.construct_midpoint(P_eu, "P")
    d.construct_segment(Ap, P_eu); d.style(color="purple", pattern="dashed", weight="medium")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s228_ex09.png")
    d.drag_vertex(U, [(1460, 780), (1420, 480), U], step_dur=0.55)
    d.finish_problem("sketches/ch03/s228_ex09_signed_distances_line_through_N.gsp")


def build_s228_10(d: GSPDriver) -> None:
    """§228 Ex. 10: Right triangle ABC (A=90), altitude AD: (A,U,V,W) & (S,S',T,T') orthocentric; B,C,V,W concyclic."""
    d.begin_problem("videos/ch03_s228_ex10_right_tri_incenters_orthocentric.mp4")
    # Dynamic right triangle via circle on diameter BC!
    B, C = (460, 1020), (1540, 1020)
    d.add_point(B, "B"); d.add_point(C, "C")
    d.construct_segment(B, C); d.style(color="blue", pattern="solid", weight="thick")
    M_bc = g.midpoint(B, C); d.construct_midpoint(M_bc, "O0")
    d.construct_circle(M_bc, B); d.style(color="sky", pattern="solid", weight="thin")
    R_bc = g.dist(M_bc, B)
    A = g.circle_point_at_angle(M_bc, R_bc, -124)  # clean scalene right triangle!
    d.add_point(A, "A")
    d.construct_segment(A, B); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_segment(A, C); d.style(color="blue", pattern="solid", weight="thick")

    # Altitude AD
    d.construct_perp(A, g.lerp(B, C, 0.2)); d.style(color="green", pattern="solid", weight="thin")
    D = g.Line(B, C).project(A)
    d.construct_intersection(g.midpoint(A, D), g.lerp(B, C, 0.7), "D")
    d.construct_segment(A, D); d.style(color="green", pattern="solid", weight="medium")

    # Bisectors of BAD, CAD meeting BC in S, S'
    d.construct_angle_bisector(B, A, D); d.style(color="orange", pattern="solid", weight="thin")
    d.construct_angle_bisector(C, A, D); d.style(color="orange", pattern="solid", weight="thin")
    l_as = g.angle_bisector_line(B, A, D)
    l_asp = g.angle_bisector_line(C, A, D)
    S = g.line_line_intersect(l_as, g.Line(B, C))
    Sp = g.line_line_intersect(l_asp, g.Line(B, C))
    d.construct_intersection(g.midpoint(A, S), g.lerp(B, D, 0.5), "S")
    d.construct_intersection(g.midpoint(A, Sp), g.lerp(D, C, 0.5), "S'")

    # Bisectors of ABD, ACD meeting AD in T, T'
    d.construct_angle_bisector(A, B, D); d.style(color="orange", pattern="solid", weight="thin")
    d.construct_angle_bisector(A, C, D); d.style(color="orange", pattern="solid", weight="thin")
    l_bt = g.angle_bisector_line(A, B, D)
    l_ctp = g.angle_bisector_line(A, C, D)
    T = g.line_line_intersect(l_bt, g.Line(A, D))
    Tp = g.line_line_intersect(l_ctp, g.Line(A, D))
    d.construct_intersection(g.midpoint(B, T), g.lerp(A, D, 0.35), "T")
    d.construct_intersection(g.midpoint(C, Tp), g.lerp(A, D, 0.8), "T'")

    # Incenters U (of ABC), V = AS n BT (of ABD), W = AS' n CT' (of ACD)!
    U = g.incenter(A, B, C)
    V = g.incenter(A, B, D)
    W = g.incenter(A, C, D)
    d.construct_intersection(g.lerp(B, T, 0.8), g.lerp(C, Tp, 0.8), "U")
    d.construct_intersection(g.lerp(A, S, 0.72), g.lerp(B, T, 0.55), "V")
    d.construct_intersection(g.lerp(A, Sp, 0.72), g.lerp(C, Tp, 0.55), "W")

    # (a) Orthocentric group A, U, V, W
    d.construct_segment(V, W); d.style(color="red", pattern="solid", weight="thick")
    d.construct_segment(A, U); d.style(color="red", pattern="solid", weight="medium")
    # (b) Circumcircle of AVW (center lies on AD!)
    d.invoke_tool("Circumcircle", A, V, W)
    # (c) Circle through B, C, V, W!
    d.invoke_tool("Circumcircle", B, C, V)
    # (d) Orthocentric group S, S', T, T': segments ST, S'T'
    d.construct_segment(S, T); d.style(color="purple", pattern="dashed", weight="medium")
    d.construct_segment(Sp, Tp); d.style(color="purple", pattern="dashed", weight="medium")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s228_ex10.png")
    A1 = g.circle_point_at_angle(M_bc, R_bc, -110)
    A2 = g.circle_point_at_angle(M_bc, R_bc, -138)
    d.drag_vertex(A, [A1, A2, A], step_dur=0.6)
    d.finish_problem("sketches/ch03/s228_ex10_right_tri_incenters_orthocentric.gsp")


# ============================================================================
# §239 (p. 115, Exercises 1–3 — Tritangent Centers Orthocentric Group)
# ============================================================================

def build_s239_01(d: GSPDriver) -> None:
    """§239 Ex. 1: Variable Poncelet triangle ABC in fixed (O,R) & (I,r) => ext-bisector trace tri A'B'C' has fixed H', G', N'."""
    d.begin_problem("videos/ch03_s239_ex01_poncelet_external_bisector_tri.mp4")
    # Fixed (O, R) and fixed I inside (O) -> exact Euler inradius r = (R^2 - OI^2)/(2R)!
    O, R = (1020, 760), 380.0
    K = (O[0] + R, O[1])
    I = (1110, 810)
    d.add_point(O, "O"); d.add_point(K, "K"); d.add_point(I, "I")
    d.construct_circle(O, K); d.style(color="purple", pattern="solid", weight="thick")
    c_o = g.Circle(O, R)

    # Diameter D1D2 through O, I
    d.construct_line(O, I); d.style(color="sky", pattern="solid", weight="thin")
    l_oi = g.Line(O, I)
    d12 = g.line_circle_intersect(l_oi, c_o)
    D1 = min(d12, key=lambda pt: pt[0])
    D2 = max(d12, key=lambda pt: pt[0])
    d.construct_intersection(
        g.pick_safe_click_on_line(l_oi, [O, I, D1, D2], bounds=BOUNDS),
        g.pick_safe_click_on_circle(c_o, [K, D1, D2], bounds=BOUNDS),
    )
    d.label_point(D1, "D1"); d.label_point(D2, "D2")

    # Perp to OI at I meets (O, K) at P0 (so IP0^2 = R^2 - OI^2)
    d.construct_perp(I, g.midpoint(O, I)); d.style(color="sky", pattern="solid", weight="thin")
    l_ip = g.perp_line(I, l_oi)
    p0s = g.line_circle_intersect(l_ip, c_o)
    P0 = min(p0s, key=lambda pt: pt[1])
    d.construct_intersection(
        g.pick_safe_click_on_line(l_ip, [I, p0s[0], p0s[1]], bounds=BOUNDS),
        g.pick_safe_click_on_circle(c_o, [K, D1, D2, p0s[0], p0s[1]], bounds=BOUNDS),
    )
    d.label_point(P0, "P0")
    d.construct_segment(I, P0); d.style(color="sky", pattern="solid", weight="thin")

    # Circle(D1, IP0) meets (O, K) at Q0 -> projection S0 of Q0 on D1D2 gives D1S0 = IP0^2/(2R) = r!
    d.construct_circle_by_radius(D1, g.midpoint(I, P0)); d.style(color="sky", pattern="solid", weight="thin")
    c_d1 = g.Circle(D1, g.dist(I, P0))
    q0s = g.circle_circle_intersect(c_d1, c_o)
    Q0 = min(q0s, key=lambda pt: pt[1])
    d.construct_intersection(
        g.pick_safe_click_on_circle(c_d1, [q0s[0], q0s[1]], bounds=BOUNDS),
        g.pick_safe_click_on_circle(c_o, [K, D1, D2, P0, q0s[0], q0s[1]], bounds=BOUNDS),
    )
    d.label_point(Q0, "Q0")
    d.construct_perp(Q0, g.lerp(D1, O, 0.5)); d.style(color="sky", pattern="solid", weight="thin")
    S0 = l_oi.project(Q0)
    d.construct_intersection(g.midpoint(Q0, S0), g.lerp(D1, O, 0.3), "S0")
    d.construct_segment(D1, S0); d.style(color="sky", pattern="solid", weight="thin")

    # Fixed Poncelet incircle (I, r = D1S0)!
    d.construct_circle_by_radius(I, g.midpoint(D1, S0)); d.style(color="red", pattern="solid", weight="thick")
    r_in = g.dist(D1, S0)
    c_in = g.Circle(I, r_in)

    # Free vertex A on (O, K) -> tangents from A to (I, r) give B, C on (O, K)!
    A = g.circle_point_at_angle(O, R, -110)
    d.add_point(A, "A")
    d.construct_segment(A, I); d.style(color="sky", pattern="solid", weight="thin")
    Mai = g.midpoint(A, I); d.construct_midpoint(Mai, "Mai")
    d.construct_circle(Mai, A); d.style(color="sky", pattern="solid", weight="thin")
    c_mai = g.Circle(Mai, g.dist(Mai, A))
    t_pts = g.circle_circle_intersect(c_mai, c_in)
    T1 = min(t_pts, key=lambda pt: pt[0])
    T2 = max(t_pts, key=lambda pt: pt[0])
    d.construct_intersection(
        g.pick_safe_click_on_circle(c_mai, [A, I, T1, T2], bounds=BOUNDS),
        g.pick_safe_click_on_circle(c_in, [T1, T2], bounds=BOUNDS),
    )
    d.label_point(T1, "T1"); d.label_point(T2, "T2")

    d.construct_line(A, T1); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_line(A, T2); d.style(color="sky", pattern="solid", weight="thin")
    l_ab = g.Line(A, T1); l_ac = g.Line(A, T2)
    B = max(g.line_circle_intersect(l_ab, c_o), key=lambda pt: g.dist(pt, A))
    C = max(g.line_circle_intersect(l_ac, c_o), key=lambda pt: g.dist(pt, A))
    d.construct_intersection(
        g.pick_safe_click_on_line(l_ab, [A, T1, B], bounds=BOUNDS),
        g.pick_safe_click_on_circle(c_o, [K, D1, D2, P0, Q0, A, B], bounds=BOUNDS),
    )
    d.label_point(B, "B")
    d.construct_intersection(
        g.pick_safe_click_on_line(l_ac, [A, T2, C], bounds=BOUNDS),
        g.pick_safe_click_on_circle(c_o, [K, D1, D2, P0, Q0, A, B, C], bounds=BOUNDS),
    )
    d.label_point(C, "C")
    for U, V in [(A, B), (B, C), (C, A)]:
        d.construct_segment(U, V); d.style(color="blue", pattern="solid", weight="thick")

    # External bisectors (perps to AI, BI, CI at A, B, C) meet (O, K) at A', B', C'!
    d.construct_segment(B, I); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_segment(C, I); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_perp(A, g.lerp(A, I, 0.25)); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_perp(B, g.lerp(B, I, 0.25)); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_perp(C, g.lerp(C, I, 0.25)); d.style(color="sky", pattern="solid", weight="thin")
    la_ext = g.perp_line(A, g.Line(A, I))
    lb_ext = g.perp_line(B, g.Line(B, I))
    lc_ext = g.perp_line(C, g.Line(C, I))
    Ap = max(g.line_circle_intersect(la_ext, c_o), key=lambda pt: g.dist(pt, A))
    Bp = max(g.line_circle_intersect(lb_ext, c_o), key=lambda pt: g.dist(pt, B))
    Cp = max(g.line_circle_intersect(lc_ext, c_o), key=lambda pt: g.dist(pt, C))
    for l_ex, V_v, Vp, lbl in [(la_ext, A, Ap, "A'"), (lb_ext, B, Bp, "B'"), (lc_ext, C, Cp, "C'")]:
        d.construct_intersection(
            g.pick_safe_click_on_line(l_ex, [V_v, Vp], bounds=BOUNDS),
            g.pick_safe_click_on_circle(c_o, [K, D1, D2, P0, Q0, A, B, C, Ap, Bp, Cp], bounds=BOUNDS),
        )
        d.label_point(Vp, lbl)
    for U, V in [(Ap, Bp), (Bp, Cp), (Cp, Ap)]:
        d.construct_segment(U, V); d.style(color="green", pattern="solid", weight="thick")

    # Fixed H', G', and nine-point circle (N') of A'B'C'!
    d.invoke_tool("Orthocenter", Ap, Bp, Cp)
    Hp = g.orthocenter(Ap, Bp, Cp); d.label_point(Hp, "H'")
    Gp = _centroid(d, Ap, Bp, Cp, "G'", sides_exist=True)
    d.construct_segment(O, Hp); d.style(color="orange", pattern="solid", weight="medium")
    Np = g.midpoint(O, Hp); d.construct_midpoint(Np, "N'")
    Map = g.midpoint(Bp, Cp); d.construct_midpoint(Map, "Ma'")
    d.construct_circle(Np, Map); d.style(color="orange", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s239_ex01.png")
    A1 = g.circle_point_at_angle(O, R, -75)
    A2 = g.circle_point_at_angle(O, R, -142)
    d.drag_vertex(A, [A1, A2, A], step_dur=0.65)
    d.finish_problem("sketches/ch03/s239_ex01_poncelet_external_bisector_tri.gsp")


def build_s239_02(d: GSPDriver) -> None:
    """§239 Ex. 2: Construct triangle ABC given circumcenter O and circumcenters O1, O2 of IIbIc, IIcIa."""
    d.begin_problem("videos/ch03_s239_ex02_given_O_O1_O2.mp4")
    # O is nine-point center of orthocentric group (I, Ia, Ib, Ic)!
    # By §228 Ex. 8: Ia = reflect(O1, O), Ib = reflect(O2, O); circles (O1, O1Ib) & (O2, O2Ia) meet at I, Ic!
    # Then ABC is the orthic triangle of IaIbIc!
    A_ref, B_ref, C_ref = (940, 560), (800, 860), (1180, 840)
    O = g.circumcenter(A_ref, B_ref, C_ref)
    Ia_ref = g.excenter(A_ref, B_ref, C_ref)
    Ib_ref = g.excenter(B_ref, C_ref, A_ref)
    O1 = g.sub(g.scale(O, 2), Ia_ref)
    O2 = g.sub(g.scale(O, 2), Ib_ref)
    d.add_point(O, "O"); d.add_point(O1, "O1"); d.add_point(O2, "O2")

    Ia = r.reflect_point_across_point(d, O1, O, label="Ia")
    Ib = r.reflect_point_across_point(d, O2, O, label="Ib")
    d.construct_circle(O1, Ib); d.style(color="purple", pattern="solid", weight="thin")
    d.construct_circle(O2, Ia); d.style(color="green", pattern="solid", weight="thin")
    c1 = g.Circle(O1, g.dist(O1, Ib))
    c2 = g.Circle(O2, g.dist(O2, Ia))
    pts = g.circle_circle_intersect(c1, c2)
    I_ref = g.incenter(A_ref, B_ref, C_ref)
    I = min(pts, key=lambda pt: g.dist(pt, I_ref))
    Ic = max(pts, key=lambda pt: g.dist(pt, I_ref))
    d.construct_intersection(
        g.pick_safe_click_on_circle(c1, [Ib, I, Ic], bounds=BOUNDS),
        g.pick_safe_click_on_circle(c2, [Ia, I, Ic], bounds=BOUNDS),
    )
    d.label_point(I, "I"); d.label_point(Ic, "Ic")

    # Side lines of excentral triangle IaIbIc and altitudes IIa, IIb, IIc -> intersections A, B, C!
    d.construct_segment(Ib, Ic); d.style(color="orange", pattern="solid", weight="thin")
    d.construct_segment(Ic, Ia); d.style(color="orange", pattern="solid", weight="thin")
    d.construct_segment(Ia, Ib); d.style(color="orange", pattern="solid", weight="thin")
    d.construct_segment(I, Ia); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_segment(I, Ib); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_segment(I, Ic); d.style(color="sky", pattern="solid", weight="thin")

    A = g.line_line_intersect(g.Line(I, Ia), g.Line(Ib, Ic))
    B = g.line_line_intersect(g.Line(I, Ib), g.Line(Ic, Ia))
    C = g.line_line_intersect(g.Line(I, Ic), g.Line(Ia, Ib))
    d.construct_intersection(g.midpoint(I, A), g.lerp(Ib, A, 0.45), "A")
    d.construct_intersection(g.midpoint(I, B), g.lerp(Ic, B, 0.45), "B")
    d.construct_intersection(g.midpoint(I, C), g.lerp(Ia, C, 0.45), "C")
    for U, V in [(A, B), (B, C), (C, A)]:
        d.construct_segment(U, V); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_circle(O, A); d.style(color="red", pattern="solid", weight="medium")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s239_ex02.png")
    d.drag_vertex(O, [(O[0] + 25, O[1] - 20), (O[0] - 25, O[1] + 20), O], step_dur=0.55)
    d.finish_problem("sketches/ch03/s239_ex02_given_O_O1_O2.gsp")


def build_s239_03(d: GSPDriver) -> None:
    """§239 Ex. 3: Orthocenters L,M,N of IBC,ICA,IAB: MN,NL,LM pass through D,E,F and meet AD1,BE1,CF1 perp on (I)."""
    d.begin_problem("videos/ch03_s239_ex03_orthocenters_IBC_ICA_IAB.mp4")
    A, B, C = _tri(d, (920, 320), (540, 1020), (1460, 980))
    d.invoke_tool("Incircle", A, B, C)
    I = g.incenter(A, B, C); d.label_point(I, "I")
    D = g.Line(B, C).project(I); E = g.Line(C, A).project(I); F = g.Line(A, B).project(I)
    # Mark D, E, F cleanly via perps from I to sides!
    d.construct_perp(I, g.lerp(B, C, 0.2)); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_perp(I, g.lerp(C, A, 0.2)); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_perp(I, g.lerp(A, B, 0.2)); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_intersection(g.midpoint(I, D), g.lerp(B, C, 0.72), "D")
    d.construct_intersection(g.midpoint(I, E), g.lerp(C, A, 0.72), "E")
    d.construct_intersection(g.midpoint(I, F), g.lerp(A, B, 0.72), "F")

    # Orthocenters L, M, N of IBC, ICA, IAB via Orthocenter tool!
    d.invoke_tool("Orthocenter", I, B, C); L = g.orthocenter(I, B, C); d.label_point(L, "L")
    d.invoke_tool("Orthocenter", I, C, A); M = g.orthocenter(I, C, A); d.label_point(M, "M")
    d.invoke_tool("Orthocenter", I, A, B); N = g.orthocenter(I, A, B); d.label_point(N, "N")
    for U, V in [(L, M), (M, N), (N, L)]:
        d.construct_segment(U, V); d.style(color="red", pattern="solid", weight="thick")

    # Excircle touchpoints D1, E1, F1 = reflections of D, E, F across midpoints A', B', C'!
    Ap = g.midpoint(B, C); d.construct_midpoint(Ap, "A'")
    Bp = g.midpoint(C, A); d.construct_midpoint(Bp, "B'")
    Cp = g.midpoint(A, B); d.construct_midpoint(Cp, "C'")
    D1 = r.reflect_point_across_point(d, D, Ap, label="D1")
    E1 = r.reflect_point_across_point(d, E, Bp, label="E1")
    F1 = r.reflect_point_across_point(d, F, Cp, label="F1")

    # Nagel lines AD1, BE1, CF1 meet MN, NL, LM perpendicularly right on the incircle (I)!
    d.construct_segment(A, D1); d.style(color="green", pattern="solid", weight="medium")
    d.construct_segment(B, E1); d.style(color="green", pattern="solid", weight="medium")
    d.construct_segment(C, F1); d.style(color="green", pattern="solid", weight="medium")
    # Also highlight DL, EM, FN (= exradii ra, rb, rc!)
    d.construct_segment(D, L); d.style(color="purple", pattern="dashed", weight="thin")
    d.construct_segment(E, M); d.style(color="purple", pattern="dashed", weight="thin")
    d.construct_segment(F, N); d.style(color="purple", pattern="dashed", weight="thin")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s239_ex03.png")
    d.drag_vertex(A, [(1050, 300), (800, 350), A], step_dur=0.55)
    d.finish_problem("sketches/ch03/s239_ex03_orthocenters_IBC_ICA_IAB.gsp")


ALL_BUILDERS = {
    "s219_01": build_s219_01,
    "s219_02": build_s219_02,
    "s219_03": build_s219_03,
    "s219_04": build_s219_04,
    "s219_05": build_s219_05,
    "s219_06": build_s219_06,
    "s219_07": build_s219_07,
    "s219_08": build_s219_08,
    "s219_09": build_s219_09,
    "s219_10": build_s219_10,
    "s219_11": build_s219_11,
    "s219_12": build_s219_12,
    "s219_13": build_s219_13,
    "s219_14": build_s219_14,
    "s219_15": build_s219_15,
    "s219_16": build_s219_16,
    "s219_17": build_s219_17,
    "s219_18": build_s219_18,
    "s228_01": build_s228_01,
    "s228_02": build_s228_02,
    "s228_03": build_s228_03,
    "s228_04": build_s228_04,
    "s228_05": build_s228_05,
    "s228_06": build_s228_06,
    "s228_07": build_s228_07,
    "s228_08": build_s228_08,
    "s228_09": build_s228_09,
    "s228_10": build_s228_10,
    "s239_01": build_s239_01,
    "s239_02": build_s239_02,
    "s239_03": build_s239_03,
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

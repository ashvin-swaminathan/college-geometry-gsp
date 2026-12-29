#!/usr/bin/env python3
"""
Chapter III — Review Exercises Part 1 (pp. 115–117, Exercises 1–24)
  The Circumcircle (Ex. 1–11)
  Medians (Ex. 12–19)
  Tritangent Circles Part 1 (Ex. 20–24)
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


def _centroid(d: GSPDriver, P: g.Pt, Q: g.Pt, R: g.Pt, label: str = "G") -> g.Pt:
    M1 = g.midpoint(Q, R); d.construct_midpoint(g.lerp(Q, R, 0.32))
    M2 = g.midpoint(R, P); d.construct_midpoint(g.lerp(R, P, 0.32))
    d.construct_segment(P, M1); d.style(color="sky", weight="hairline")
    d.construct_segment(Q, M2); d.style(color="sky", weight="hairline")
    G = g.centroid(P, Q, R)
    d.construct_intersection(g.lerp(P, M1, 0.35), g.lerp(Q, M2, 0.35), label)
    d.select_objects(g.lerp(P, M1, 0.2), g.lerp(Q, M2, 0.2), M1, M2)
    d.hide_selected()
    return G


def _arc_subtending_angle(
    d: GSPDriver,
    P: g.Pt,
    Q: g.Pt,
    W: g.Pt,
    d1: g.Pt,
    d2: g.Pt,
    upper: bool = True,
) -> tuple[g.Pt, g.Circle]:
    """Construct circle through P, Q whose upper (or lower) arc subtends angle d1-W-d2."""
    d.construct_segment(P, Q); d.style(color="sky", weight="thin")
    M = g.midpoint(P, Q); d.construct_midpoint(M)
    d.construct_perp(M, g.lerp(P, Q, 0.25)); d.style(color="sky", weight="thin")
    l_pb = g.perp_line(M, g.Line(P, Q))
    d.construct_perp(P, g.lerp(P, Q, 0.25)); d.style(color="sky", weight="thin")
    l_p_perp = g.perp_line(P, g.Line(P, Q))
    v = g.sub(Q, P)
    n = (-v[1], v[0])
    # Point on perpendicular at P pointing toward the desired side (upper => y < 0)
    if (upper and n[1] > 0) or (not upper and n[1] < 0):
        n = (-n[0], -n[1])
    Qp = g.add(P, g.scale(g.unit(n), 150))
    d.add_point(Qp)
    sign_src = g.cross(g.sub(d1, W), g.sub(d2, W))
    sign_q = g.cross(g.sub(Qp, P), g.sub(Q, P))
    same_ori = (sign_src * sign_q) > 0
    l_pu = r.copy_angle_to_ray(d, W, d1, d2, P, Qp, same_orientation=same_ori, ray_dst_exists=False)
    U = g.line_line_intersect(l_pu, l_pb)
    d.construct_intersection(
        g.pick_safe_click_on_line(l_pu, [P, U], bounds=BOUNDS),
        g.pick_safe_click_on_line(l_pb, [M, U], bounds=BOUNDS),
        "U",
    )
    U = r.find_actual_dot(d, U)
    d.construct_circle(U, P); d.style(color="green", weight="thin")
    return U, g.Circle(U, g.dist(U, P))


# ============================================================================
# REVIEW EXERCISES — THE CIRCUMCIRCLE (Ex. 1–11)
# ============================================================================

def build_rev_01(d: GSPDriver) -> None:
    """Ch. III Rev Ex. 1: Construct triangle ABC given m_a, t_a, and B - C."""
    d.begin_problem("videos/ch03_rev_ex01_given_ma_ta_BminusC.mp4")
    # Givens at top-left: ma, ta, and angle delta = B - C (we bisect delta -> (B-C)/2 = <DAU!)
    m1, m2 = (140, 180), (620, 180)   # ma = 480
    t1, t2 = (140, 250), (540, 250)   # ta = 400
    W, d1 = (160, 410), (420, 410)
    delta_deg = 32.0
    d2 = (W[0] + 260 * math.cos(math.radians(delta_deg)), W[1] - 260 * math.sin(math.radians(delta_deg)))
    d.add_point(m1, "m1"); d.add_point(m2, "m2"); d.construct_segment(m1, m2); d.style(color="orange", weight="medium")
    d.add_point(t1, "t1"); d.add_point(t2, "t2"); d.construct_segment(t1, t2); d.style(color="green", weight="medium")
    d.add_point(W, "W"); d.add_point(d1, "d1"); d.add_point(d2, "d2")
    d.construct_segment(W, d1); d.style(color="purple", weight="medium")
    d.construct_segment(W, d2); d.style(color="purple", weight="medium")

    # Bisect angle delta -> half-angle (B-C)/2 between d1 and d_half!
    d.construct_angle_bisector(d1, W, d2); d.style(color="sky", weight="thin")
    l_half = g.angle_bisector_line(d1, W, d2)
    dh = g.add(W, g.scale(g.unit(g.sub(l_half.p2, W)), 260))
    d.add_point(dh, "dh")

    # Place A and vertical altitude line AD; copy angle (B-C)/2 to ray A->down -> U at distance ta from A!
    A = (860, 340)
    A_dn = (860, 560)
    d.add_point(A, "A"); d.add_point(A_dn)
    d.construct_line(A, A_dn); d.style(color="sky", weight="thin")
    l_ad = g.Line(A, A_dn)
    # Ray A->U rotated CCW from A->A_dn (toward right) -> same orientation as W->d1 to W->dh (CCW on screen)!
    l_au = r.copy_angle_to_ray(d, W, d1, dh, A, A_dn, same_orientation=True, ray_dst_exists=False)
    d.construct_circle_by_radius(A, g.midpoint(t1, t2)); d.style(color="green", weight="thin")
    c_ta = g.Circle(A, g.dist(t1, t2))
    u_pts = g.line_circle_intersect(l_au, c_ta)
    U = max(u_pts, key=lambda pt: pt[1])
    d.construct_intersection(
        g.pick_safe_click_on_line(l_au, [A, u_pts[0], u_pts[1]], bounds=BOUNDS),
        g.pick_safe_click_on_circle(c_ta, [u_pts[0], u_pts[1]], bounds=BOUNDS),
    )
    d.label_point(U, "U")
    U = r.find_actual_dot(d, U)

    # Foot D = projection of U onto AD; line BC = line UD!
    d.construct_perp(U, g.lerp(A, A_dn, 0.5)); d.style(color="sky", weight="thin")
    l_bc = g.perp_line(U, l_ad)
    D = l_ad.project(U)
    d.construct_intersection(g.midpoint(U, D), g.lerp(A, A_dn, 0.5), "D")

    # A' = circle(A, ma) n line BC (right of U)
    d.construct_circle_by_radius(A, g.midpoint(m1, m2)); d.style(color="orange", weight="thin")
    c_ma = g.Circle(A, g.dist(m1, m2))
    ap_pts = g.line_circle_intersect(l_bc, c_ma)
    Ap = max(ap_pts, key=lambda pt: pt[0])
    d.construct_intersection(
        g.pick_safe_click_on_line(l_bc, [D, U, ap_pts[0], ap_pts[1]], bounds=BOUNDS),
        g.pick_safe_click_on_circle(c_ma, [ap_pts[0], ap_pts[1]], bounds=BOUNDS),
    )
    d.label_point(Ap, "A'")

    # Perp bisector of BC (perp to BC at A') meets AU at M (arc midpoint); O = perp_bis(AM) n line A'M!
    d.construct_perp(Ap, g.midpoint(D, U)); d.style(color="sky", weight="thin")
    l_pb = g.perp_line(Ap, l_bc)
    M = g.line_line_intersect(l_pb, l_au)
    d.construct_intersection(
        g.pick_safe_click_on_line(l_pb, [Ap, M], bounds=BOUNDS),
        g.pick_safe_click_on_line(l_au, [A, U, M], bounds=BOUNDS),
        "M",
    )
    d.invoke_tool("Perp Bisector", A, M)
    l_am_pb = g.perp_bisector(A, M)
    O = g.line_line_intersect(l_pb, l_am_pb)
    d.construct_intersection(
        g.pick_safe_click_on_line(l_pb, [Ap, M, O], bounds=BOUNDS),
        g.pick_safe_click_on_line(l_am_pb, [g.midpoint(A, M), O], bounds=BOUNDS),
        "O",
    )
    d.construct_circle(O, A); d.style(color="purple", weight="medium")
    c_o = g.Circle(O, g.dist(O, A))
    bc = g.line_circle_intersect(l_bc, c_o)
    B = min(bc, key=lambda pt: pt[0]); C = max(bc, key=lambda pt: pt[0])
    d.construct_intersection(
        g.pick_safe_click_on_line(l_bc, [D, U, Ap, B, C], bounds=BOUNDS),
        g.pick_safe_click_on_circle(c_o, [A, M, B, C], bounds=BOUNDS),
    )
    d.label_point(B, "B"); d.label_point(C, "C")
    for X, Y in [(A, B), (B, C), (C, A)]:
        d.construct_segment(X, Y); d.style(color="blue", weight="thick")
    d.construct_segment(A, Ap); d.style(color="orange", weight="medium")
    d.construct_segment(A, U); d.style(color="green", weight="medium")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_rev_ex01.png")
    d.drag_vertex(m2, [(660, 180), (570, 180), m2], step_dur=0.55)
    d.finish_problem("sketches/ch03/rev_ex01_given_ma_ta_BminusC.gsp")


def build_rev_02(d: GSPDriver) -> None:
    """Ch. III Rev Ex. 2: Construct triangle given circumcircle traces D1, M1, U1 of altitude, median, bisector from A."""
    d.begin_problem("videos/ch03_rev_ex02_given_circumcircle_traces.mp4")
    # Pick well-spread asymmetric D1, U1, M1 on a circle (80 deg arc so O is exact and A' is well below O!)
    O_ref, R_ref = (1020, 740), 390.0
    D1 = g.circle_point_at_angle(O_ref, R_ref, 132)
    U1 = g.circle_point_at_angle(O_ref, R_ref, 90)
    M1 = g.circle_point_at_angle(O_ref, R_ref, 62)
    d.add_point(D1, "D1"); d.add_point(U1, "U1"); d.add_point(M1, "M1")

    # Circumcircle (O) of D1, U1, M1 + snap actual O and draw solid purple circle (O, U1)
    d.invoke_tool("Circumcircle", D1, U1, M1)
    O = r.find_actual_dot(d, g.circumcenter(D1, U1, M1), radius=40)
    d.label_point(O, "O")
    d.construct_circle(O, U1); d.style(color="purple", pattern="solid", weight="medium")
    c_o = g.Circle(O, g.dist(O, U1))

    # Diameter OU1 is perp bisector of BC; parallel to OU1 through D1 meets (O) at A!
    d.construct_line(O, U1); d.style(color="orange", pattern="solid", weight="thin")
    l_ou = g.Line(O, U1)
    d.construct_parallel(D1, g.midpoint(O, U1)); d.style(color="green", pattern="solid", weight="thin")
    l_ad = g.parallel_line(D1, l_ou)
    A = max(g.line_circle_intersect(l_ad, c_o), key=lambda pt: g.dist(pt, D1))
    # l_ad is ALREADY selected right after construct_parallel; add c_o at 0 deg directly!
    d.select_objects(c_o.point_at_angle(0.0), clear_first=False)
    d.construct("intersection")
    A = r.find_actual_dot(d, A, radius=30)
    d.label_point(A, "A")

    # Median AM1 meets perp bisector OU1 at A' = mid(B, C); perp to OU1 at A' meets (O) at B, C!
    d.construct_line(A, M1); d.style(color="orange", pattern="solid", weight="thin")
    l_am1 = g.Line(A, M1)
    Ap = g.line_line_intersect(l_am1, l_ou)
    d.select_objects(g.pick_safe_click_on_line(l_ou, [O, U1, Ap], bounds=BOUNDS), clear_first=False)
    d.construct("intersection"); d.show_labels(); d.rename_selected_label("A'")
    Ap = r.find_actual_dot(d, Ap, radius=30)
    d.construct_perp(Ap, g.midpoint(O, U1)); d.style(color="sky", pattern="solid", weight="thin")
    l_bc = g.perp_line(Ap, l_ou)
    bc = g.line_circle_intersect(l_bc, c_o)
    B = min(bc, key=lambda pt: pt[0]); C = max(bc, key=lambda pt: pt[0])
    d.select_objects(c_o.point_at_angle(0.0), clear_first=False)
    d.construct("intersection")
    B = r.find_actual_dot(d, B, radius=30); C = r.find_actual_dot(d, C, radius=30)
    d.label_point(B, "B"); d.label_point(C, "C")
    for X, Y in [(A, B), (B, C), (C, A)]:
        d.construct_segment(X, Y); d.style(color="blue", weight="thick")
    d.construct_segment(A, U1); d.style(color="purple", weight="thin")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_rev_ex02.png")
    d.drag_vertex(D1, [(D1[0] - 40, D1[1] - 10), (D1[0] + 35, D1[1] + 5), D1], step_dur=0.55)
    d.finish_problem("sketches/ch03/rev_ex02_given_circumcircle_traces.gsp")


def build_rev_03(d: GSPDriver) -> None:
    """Ch. III Rev Ex. 3: Construct triangle given B - C and base traces D, U, A' of altitude, bisector, median."""
    d.begin_problem("videos/ch03_rev_ex03_given_BminusC_base_traces.mp4")
    # Given angle delta = B - C at top-left, and collinear points D, U, A' on base line
    W, d1 = (160, 320), (420, 320)
    delta_deg = 30.0
    d2 = (W[0] + 260 * math.cos(math.radians(delta_deg)), W[1] - 260 * math.sin(math.radians(delta_deg)))
    d.add_point(W, "W"); d.add_point(d1, "d1"); d.add_point(d2, "d2")
    d.construct_segment(W, d1); d.style(color="purple", weight="medium")
    d.construct_segment(W, d2); d.style(color="purple", weight="medium")
    d.construct_angle_bisector(d1, W, d2); d.style(color="sky", weight="thin")
    l_half = g.angle_bisector_line(d1, W, d2)
    dh = g.add(W, g.scale(g.unit(g.sub(l_half.p2, W)), 260))
    d.add_point(dh, "dh")

    D, Ap = (840, 960), (1090, 960)
    d.add_point(D, "D"); d.add_point(Ap, "A'")
    d.construct_line(D, Ap); d.style(color="sky", weight="thin")
    l_bc = g.Line(D, Ap)
    U = (990, 960)
    d.add_point(U, "U")

    # Perp to BC at D (altitude line) and at U (for copying angle (B-C)/2!)
    d.construct_perp(D, g.lerp(D, U, 0.5)); d.style(color="green", weight="thin")
    l_ad = g.perp_line(D, l_bc)
    d.construct_perp(U, g.lerp(U, Ap, 0.5)); d.style(color="sky", weight="thin")
    U_up = (U[0], U[1] - 180)
    d.add_point(U_up)
    # Ray U->A turns CCW (left) from U->U_up -> same orientation as W->d1 to W->dh (CCW on screen)!
    l_au = r.copy_angle_to_ray(d, W, d1, dh, U, U_up, same_orientation=True, ray_dst_exists=False)
    A = g.line_line_intersect(l_au, l_ad)
    d.construct_intersection(
        g.pick_safe_click_on_line(l_au, [U, A], bounds=BOUNDS),
        g.pick_safe_click_on_line(l_ad, [D, A], bounds=BOUNDS),
        "A",
    )
    A = r.find_actual_dot(d, A)

    # Same circumcenter finish as Rev Ex. 1!
    d.construct_perp(Ap, g.lerp(D, U, 0.5)); d.style(color="sky", weight="thin")
    l_pb = g.perp_line(Ap, l_bc)
    M = g.line_line_intersect(l_pb, l_au)
    d.construct_intersection(
        g.pick_safe_click_on_line(l_pb, [Ap, M], bounds=BOUNDS),
        g.pick_safe_click_on_line(l_au, [A, U, M], bounds=BOUNDS),
        "M",
    )
    d.invoke_tool("Perp Bisector", A, M)
    l_am_pb = g.perp_bisector(A, M)
    O = g.line_line_intersect(l_pb, l_am_pb)
    d.construct_intersection(
        g.pick_safe_click_on_line(l_pb, [Ap, M, O], bounds=BOUNDS),
        g.pick_safe_click_on_line(l_am_pb, [g.midpoint(A, M), O], bounds=BOUNDS),
        "O",
    )
    d.construct_circle(O, A); d.style(color="purple", weight="medium")
    c_o = g.Circle(O, g.dist(O, A))
    bc = g.line_circle_intersect(l_bc, c_o)
    B = min(bc, key=lambda pt: pt[0]); C = max(bc, key=lambda pt: pt[0])
    d.construct_intersection(
        g.pick_safe_click_on_line(l_bc, [D, U, Ap, B, C], bounds=BOUNDS),
        g.pick_safe_click_on_circle(c_o, [A, M, B, C], bounds=BOUNDS),
    )
    d.label_point(B, "B"); d.label_point(C, "C")
    for X, Y in [(A, B), (B, C), (C, A)]:
        d.construct_segment(X, Y); d.style(color="blue", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_rev_ex03.png")
    d.drag_vertex(U, [(960, 960), (1020, 960), U], step_dur=0.55)
    d.finish_problem("sketches/ch03/rev_ex03_given_BminusC_base_traces.gsp")


def build_rev_04(d: GSPDriver) -> None:
    """Ch. III Rev Ex. 4: Mediator of bisector AU, perp to BC at U, and circumdiameter AO concur."""
    d.begin_problem("videos/ch03_rev_ex04_bisector_mediator_diameter_concur.mp4")
    A, B, C = _tri(d, (820, 320), (540, 980), (1480, 940))
    d.invoke_tool("Circumcircle", A, B, C)
    O = g.circumcenter(A, B, C); d.label_point(O, "O")
    d.construct_angle_bisector(B, A, C); d.style(color="green", weight="medium")
    U = g.line_line_intersect(g.angle_bisector_line(B, A, C), g.Line(B, C))
    d.construct_intersection(g.midpoint(A, U), g.lerp(B, C, 0.35), "U")

    # Three concurrent lines: perp bisector of AU, perp to BC at U, and line AO!
    d.invoke_tool("Perp Bisector", A, U)
    d.construct_perp(U, g.lerp(B, C, 0.72)); d.style(color="orange", weight="thick")
    d.construct_line(A, O); d.style(color="red", weight="thick")
    K = g.line_line_intersect(g.Line(A, O), g.perp_line(U, g.Line(B, C)))
    d.construct_intersection(
        g.pick_safe_click_on_line(g.Line(A, O), [A, O, K], bounds=BOUNDS),
        g.pick_safe_click_on_line(g.perp_line(U, g.Line(B, C)), [U, K], bounds=BOUNDS),
        "K",
    )

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_rev_ex04.png")
    d.drag_vertex(A, [(940, 300), (740, 360), A], step_dur=0.55)
    d.finish_problem("sketches/ch03/rev_ex04_bisector_mediator_diameter_concur.gsp")


def build_rev_05(d: GSPDriver) -> None:
    """Ch. III Rev Ex. 5: Perp UQ from bisector foot U to circumradius AO meets AC in P => AP = AB."""
    d.begin_problem("videos/ch03_rev_ex05_perp_U_to_AO_AP_equals_AB.mp4")
    A, B, C = _tri(d, (780, 300), (540, 1000), (1540, 960))
    d.invoke_tool("Circumcircle", A, B, C)
    O = g.circumcenter(A, B, C); d.label_point(O, "O")
    d.construct_angle_bisector(B, A, C); d.style(color="green", weight="medium")
    U = g.line_line_intersect(g.angle_bisector_line(B, A, C), g.Line(B, C))
    d.construct_intersection(g.midpoint(A, U), g.lerp(B, C, 0.28), "U")

    d.construct_line(A, O); d.style(color="purple", weight="medium")
    d.construct_perp(U, g.midpoint(A, O)); d.style(color="red", weight="thick")
    l_up = g.perp_line(U, g.Line(A, O))
    Q = g.Line(A, O).project(U)
    P = g.line_line_intersect(l_up, g.Line(A, C))
    d.construct_intersection(g.midpoint(U, Q), g.lerp(A, O, 0.72), "Q")
    d.construct_intersection(g.midpoint(U, P), g.lerp(A, C, 0.35), "P")
    # Circle (A, B) passes right through P -> AP = AB!
    d.construct_circle(A, B); d.style(color="orange", pattern="dashed", weight="medium")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_rev_ex05.png")
    d.drag_vertex(A, [(890, 290), (700, 350), A], step_dur=0.55)
    d.finish_problem("sketches/ch03/rev_ex05_perp_U_to_AO_AP_equals_AB.gsp")


def build_rev_06(d: GSPDriver) -> None:
    """Ch. III Rev Ex. 6: On circle (O), find X so lines XP, XQ cut a chord AB of given length l."""
    d.begin_problem("videos/ch03_rev_ex06_point_on_circle_given_chord.mp4")
    # Given length l at top-left, circle (O, K), external points P, Q
    l1, l2 = (140, 210), (600, 210)
    d.add_point(l1, "l1"); d.add_point(l2, "l2")
    d.construct_segment(l1, l2); d.style(color="orange", weight="medium")

    O, R = (1060, 740), 340.0
    K = (O[0] + R, O[1])
    P, Q = (780, 1240), (1320, 1220)
    d.add_point(O, "O"); d.add_point(K, "K"); d.add_point(P, "P"); d.add_point(Q, "Q")
    d.construct_circle(O, K); d.style(color="purple", weight="thick")
    c_o = g.Circle(O, R)

    # Construct reference chord E1E2 = l on (O) and inscribed angle <E1 E3 E2!
    E1 = g.circle_point_at_angle(O, R, 120)
    E3 = g.circle_point_at_angle(O, R, -110)
    d.add_point(E1, "E1"); d.add_point(E3, "E3")
    d.construct_circle_by_radius(E1, g.midpoint(l1, l2)); d.style(color="sky", weight="thin")
    c_e1 = g.Circle(E1, g.dist(l1, l2))
    e2s = g.circle_circle_intersect(c_e1, c_o)
    E2 = max(e2s, key=lambda pt: pt[0])
    d.construct_intersection(
        g.pick_safe_click_on_circle(c_e1, [e2s[0], e2s[1]], bounds=BOUNDS),
        g.pick_safe_click_on_circle(c_o, [K, E1, E3, e2s[0], e2s[1]], bounds=BOUNDS),
    )
    d.label_point(E2, "E2")
    d.construct_segment(E3, E1); d.style(color="sky", weight="thin")
    d.construct_segment(E3, E2); d.style(color="sky", weight="thin")

    # Locus of X with <PXQ = <E1 E3 E2 -> upper circular arc on PQ intersected with (O)!
    U, c_u = _arc_subtending_angle(d, P, Q, E3, E1, E2, upper=True)
    xs = g.circle_circle_intersect(c_u, c_o)
    X = min(xs, key=lambda pt: pt[0])
    d.construct_intersection(
        g.pick_safe_click_on_circle(c_u, [P, Q, xs[0], xs[1]], bounds=BOUNDS),
        g.pick_safe_click_on_circle(c_o, [K, E1, E2, E3, xs[0], xs[1]], bounds=BOUNDS),
    )
    d.label_point(X, "X")
    X = r.find_actual_dot(d, X)

    # Lines XP, XQ cut (O) at A, B -> chord AB has length l!
    d.construct_line(X, P); d.style(color="green", weight="medium")
    d.construct_line(X, Q); d.style(color="green", weight="medium")
    A = max(g.line_circle_intersect(g.Line(X, P), c_o), key=lambda pt: g.dist(pt, X))
    B = max(g.line_circle_intersect(g.Line(X, Q), c_o), key=lambda pt: g.dist(pt, X))
    d.construct_intersection(
        g.pick_safe_click_on_line(g.Line(X, P), [X, P, A], bounds=BOUNDS),
        g.pick_safe_click_on_circle(c_o, [K, E1, E2, E3, X, A, B], bounds=BOUNDS),
    )
    d.label_point(A, "A")
    d.construct_intersection(
        g.pick_safe_click_on_line(g.Line(X, Q), [X, Q, B], bounds=BOUNDS),
        g.pick_safe_click_on_circle(c_o, [K, E1, E2, E3, X, A, B], bounds=BOUNDS),
    )
    d.label_point(B, "B")
    d.construct_segment(A, B); d.style(color="red", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_rev_ex06.png")
    d.drag_vertex(l2, [(540, 210), (440, 210), l2], step_dur=0.55)
    d.finish_problem("sketches/ch03/rev_ex06_point_on_circle_given_chord.gsp")


def build_rev_07(d: GSPDriver) -> None:
    """Ch. III Rev Ex. 7: On circle (O), find X so XP, XQ determine triangle XAB with given angle alpha = <XAB."""
    d.begin_problem("videos/ch03_rev_ex07_point_on_circle_given_angle.mp4")
    # Given angle alpha at top-left, circle (O, K), external points P, Q
    W, d1 = (150, 330), (370, 330)
    alpha_deg = 42.0
    d2 = (W[0] + 220 * math.cos(math.radians(alpha_deg)), W[1] - 220 * math.sin(math.radians(alpha_deg)))
    d.add_point(W, "W"); d.add_point(d1, "d1"); d.add_point(d2, "d2")
    d.construct_segment(W, d1); d.style(color="orange", weight="medium")
    d.construct_segment(W, d2); d.style(color="orange", weight="medium")

    O, R = (1040, 740), 340.0
    K = (O[0] + R, O[1])
    P, Q = (620, 1260), (1540, 1120)
    d.add_point(O, "O"); d.add_point(K, "K"); d.add_point(P, "P"); d.add_point(Q, "Q")
    d.construct_circle(O, K); d.style(color="purple", weight="thick")
    c_o = g.Circle(O, R)

    # Reference chord E1E2 on (O) subtending inscribed angle alpha -> concentric envelope circle (O, OMe)!
    E0 = g.circle_point_at_angle(O, R, -135)
    E1 = g.circle_point_at_angle(O, R, 115)
    d.add_point(E0, "E0"); d.add_point(E1, "E1")
    d.construct_segment(E0, E1); d.style(color="sky", weight="thin")
    l_e2 = r.copy_angle_to_ray(d, W, d1, d2, E0, E1, same_orientation=True, ray_dst_exists=False)
    E2 = max(g.line_circle_intersect(l_e2, c_o), key=lambda pt: g.dist(pt, E0))
    d.construct_intersection(
        g.pick_safe_click_on_line(l_e2, [E0, E2], bounds=BOUNDS),
        g.pick_safe_click_on_circle(c_o, [K, E0, E1, E2], bounds=BOUNDS),
    )
    d.label_point(E2, "E2")
    E2 = r.find_actual_dot(d, E2)
    d.construct_segment(E1, E2); d.style(color="sky", weight="thin")
    Me = g.midpoint(E1, E2); d.construct_midpoint(Me, "Me")
    d.construct_circle(O, Me); d.style(color="orange", weight="thin")
    c_env = g.Circle(O, g.dist(O, Me))

    # Tangent from Q to concentric envelope circle (O, OMe) meets (O) at X and B -> <XAB = alpha!
    d.construct_segment(O, Q); d.style(color="sky", weight="thin")
    Mq = g.midpoint(O, Q); d.construct_midpoint(Mq)
    d.construct_circle(Mq, O); d.style(color="sky", weight="thin")
    c_mq = g.Circle(Mq, g.dist(Mq, O))
    ts = g.circle_circle_intersect(c_mq, c_env)
    T = min(ts, key=lambda pt: pt[1])
    d.construct_intersection(
        g.pick_safe_click_on_circle(c_mq, [O, Q, ts[0], ts[1]], bounds=BOUNDS),
        g.pick_safe_click_on_circle(c_env, [Me, ts[0], ts[1]], bounds=BOUNDS),
    )
    d.label_point(T, "T")
    d.construct_line(Q, T); d.style(color="green", weight="medium")
    l_qt = g.Line(Q, T)
    xbs = g.line_circle_intersect(l_qt, c_o)
    X = min(xbs, key=lambda pt: pt[0]); B = max(xbs, key=lambda pt: pt[0])
    d.construct_intersection(
        g.pick_safe_click_on_line(l_qt, [Q, T, X, B], bounds=BOUNDS),
        g.pick_safe_click_on_circle(c_o, [K, E0, E1, E2, X, B], bounds=BOUNDS),
    )
    d.label_point(X, "X"); d.label_point(B, "B")

    # Line XP meets (O) at A -> triangle XAB has <XAB = alpha!
    d.construct_line(X, P); d.style(color="green", weight="medium")
    A = max(g.line_circle_intersect(g.Line(X, P), c_o), key=lambda pt: g.dist(pt, X))
    d.construct_intersection(
        g.pick_safe_click_on_line(g.Line(X, P), [X, P, A], bounds=BOUNDS),
        g.pick_safe_click_on_circle(c_o, [K, E0, E1, E2, X, B, A], bounds=BOUNDS),
    )
    d.label_point(A, "A")
    for U_p, V_p in [(X, A), (A, B), (B, X)]:
        d.construct_segment(U_p, V_p); d.style(color="blue", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_rev_ex07.png")
    d.drag_vertex(Q, [(1580, 1040), (1490, 1200), Q], step_dur=0.55)
    d.finish_problem("sketches/ch03/rev_ex07_point_on_circle_given_angle.gsp")


def build_rev_08(d: GSPDriver) -> None:
    """Ch. III Rev Ex. 8: In circle (O), inscribe ABC with given angle A, BC tangent to (O1), AB tangent to (O2)."""
    d.begin_problem("videos/ch03_rev_ex08_inscribe_tri_angle_two_tangent_circles.mp4")
    # Given angle A at top-left, circumcircle (O, R), circle (O1, r1) for BC, circle (O2, r2) for AB
    W, d1 = (140, 340), (380, 340)
    ang_deg = 54.0
    d2 = (W[0] + 240 * math.cos(math.radians(ang_deg)), W[1] - 240 * math.sin(math.radians(ang_deg)))
    d.add_point(W, "W"); d.add_point(d1, "d1"); d.add_point(d2, "d2")
    d.construct_segment(W, d1); d.style(color="orange", weight="medium")
    d.construct_segment(W, d2); d.style(color="orange", weight="medium")

    O, R = (1060, 740), 370.0
    K = (O[0] + R, O[1])
    # Concentric envelope radius = R*cos(54°) = 217.5; put (O1, r1=100) below-right so external common tangent cuts (O) cleanly!
    O1, K1 = (1280, 1080), (1380, 1080)
    O2, K2 = (740, 620), (835, 620)
    d.add_point(O, "O"); d.add_point(K, "K")
    d.add_point(O1, "O1"); d.add_point(K1, "K1")
    d.add_point(O2, "O2"); d.add_point(K2, "K2")
    d.construct_circle(O, K); d.style(color="purple", weight="thick")
    d.construct_circle(O1, K1); d.style(color="red", weight="medium")
    d.construct_circle(O2, K2); d.style(color="green", weight="medium")
    c_o = g.Circle(O, R)
    c_1 = g.Circle(O1, g.dist(O1, K1))
    c_2 = g.Circle(O2, g.dist(O2, K2))

    # Step 1: Envelope circle (O, OMe) of chords subtending angle A!
    E0 = g.circle_point_at_angle(O, R, -140)
    E1 = g.circle_point_at_angle(O, R, 110)
    d.add_point(E0, "E0"); d.add_point(E1, "E1")
    d.construct_segment(E0, E1); d.style(color="sky", weight="thin")
    l_e2 = r.copy_angle_to_ray(d, W, d1, d2, E0, E1, same_orientation=True, ray_dst_exists=False)
    E2 = max(g.line_circle_intersect(l_e2, c_o), key=lambda pt: g.dist(pt, E0))
    d.construct_intersection(
        g.pick_safe_click_on_line(l_e2, [E0, E2], bounds=BOUNDS),
        g.pick_safe_click_on_circle(c_o, [K, E0, E1, E2], bounds=BOUNDS),
    )
    d.label_point(E2, "E2")
    E2 = r.find_actual_dot(d, E2)
    d.construct_segment(E1, E2); d.style(color="sky", weight="thin")
    Me = g.midpoint(E1, E2); d.construct_midpoint(Me, "Me")
    d.construct_circle(O, Me); d.style(color="orange", weight="thin")
    r_env = g.dist(O, Me)
    c_env = g.Circle(O, r_env)

    # Step 2: External common tangent to (O, r_env) and (O1, r1) (r_env > r1):
    # Difference circle (O, r_env - r1): lay off r1 = O1K1 inward from Me toward O -> point P_diff!
    d.construct_segment(O1, K1); d.style(color="sky", weight="thin")
    P_diff = r.lay_off_on_ray(d, Me, O, g.midpoint(O1, K1), c_1.radius,
                              hide_ray=True, hide_dir_pt=False, ray_already_exists=False)
    d.construct_circle(O, P_diff); d.style(color="sky", weight="thin")
    c_diff = g.Circle(O, abs(r_env - c_1.radius))
    # Thales circle on OO1 meets c_diff at S -> ray OS meets c_env at T0 -> tangent at T0 is BC!
    d.construct_segment(O, O1); d.style(color="sky", weight="thin")
    M01 = g.midpoint(O, O1); d.construct_midpoint(M01)
    d.construct_circle(M01, O); d.style(color="sky", weight="thin")
    c_m01 = g.Circle(M01, g.dist(M01, O))
    s_pts = g.circle_circle_intersect(c_m01, c_diff)
    S = min(s_pts, key=lambda pt: pt[0])  # lower-left tangent normal -> lower chord BC!
    d.construct_intersection(
        g.pick_safe_click_on_circle(c_m01, [O, O1, s_pts[0], s_pts[1]], bounds=BOUNDS),
        g.pick_safe_click_on_circle(c_diff, [P_diff, s_pts[0], s_pts[1]], bounds=BOUNDS),
    )
    d.label_point(S, "S")
    d.construct_ray(O, S); d.style(color="sky", weight="thin")
    l_os = g.Line(O, S)
    t0_pts = g.line_circle_intersect(l_os, c_env)
    T0 = max(t0_pts, key=lambda pt: (pt[0] - O[0]) * (S[0] - O[0]) + (pt[1] - O[1]) * (S[1] - O[1]))
    d.construct_intersection(
        g.pick_safe_click_on_line(l_os, [O, S, T0], bounds=BOUNDS),
        g.pick_safe_click_on_circle(c_env, [Me, T0], bounds=BOUNDS),
    )
    d.label_point(T0, "T0")
    d.construct_perp(T0, g.midpoint(O, S)); d.style(color="red", weight="thin")
    l_bc = g.perp_line(T0, l_os)
    bc = g.line_circle_intersect(l_bc, c_o)
    B = min(bc, key=lambda pt: pt[0]); C = max(bc, key=lambda pt: pt[0])
    d.construct_intersection(
        g.pick_safe_click_on_line(l_bc, [T0, B, C], bounds=BOUNDS),
        g.pick_safe_click_on_circle(c_o, [K, E0, E1, E2, B, C], bounds=BOUNDS),
    )
    d.label_point(B, "B"); d.label_point(C, "C")

    # Step 3: Tangent from B to (O2, r2) meets (O) at A!
    d.construct_segment(B, O2); d.style(color="sky", weight="thin")
    Mbo2 = g.midpoint(B, O2); d.construct_midpoint(Mbo2)
    d.construct_circle(Mbo2, B); d.style(color="sky", weight="thin")
    c_bo2 = g.Circle(Mbo2, g.dist(Mbo2, B))
    t2s = g.circle_circle_intersect(c_bo2, c_2)
    T2 = max(t2s, key=lambda pt: pt[0])
    d.construct_intersection(
        g.pick_safe_click_on_circle(c_bo2, [B, O2, t2s[0], t2s[1]], bounds=BOUNDS),
        g.pick_safe_click_on_circle(c_2, [K2, t2s[0], t2s[1]], bounds=BOUNDS),
    )
    d.label_point(T2, "T2")
    d.construct_line(B, T2); d.style(color="green", weight="thin")
    A = max(g.line_circle_intersect(g.Line(B, T2), c_o), key=lambda pt: g.dist(pt, B))
    d.construct_intersection(
        g.pick_safe_click_on_line(g.Line(B, T2), [B, T2, A], bounds=BOUNDS),
        g.pick_safe_click_on_circle(c_o, [K, E0, E1, E2, B, C, A], bounds=BOUNDS),
    )
    d.label_point(A, "A")
    for X, Y in [(A, B), (B, C), (C, A)]:
        d.construct_segment(X, Y); d.style(color="blue", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_rev_ex08.png")
    d.drag_vertex(O2, [(770, 580), (710, 650), O2], step_dur=0.55)
    d.finish_problem("sketches/ch03/rev_ex08_inscribe_tri_angle_two_tangent_circles.gsp")


def build_rev_09(d: GSPDriver) -> None:
    """Ch. III Rev Ex. 9: Constant segment BC slides on two fixed lines AB, AC => circumcircle tangent to fixed circle (A, 2R)."""
    d.begin_problem("videos/ch03_rev_ex09_sliding_segment_circumcircle_envelope.mp4")
    # Constant length segment a at top-left; fixed rays AB0, AC0 from A
    a1, a2 = (160, 210), (500, 210)  # a = 340
    d.add_point(a1, "a1"); d.add_point(a2, "a2")
    d.construct_segment(a1, a2); d.style(color="orange", weight="medium")

    A = (880, 760)
    B0 = (1460, 520)
    C0 = (1460, 1020)
    d.add_point(A, "A"); d.add_point(B0, "B0"); d.add_point(C0, "C0")
    d.construct_ray(A, B0); d.style(color="sky", weight="thin")
    d.construct_ray(A, C0); d.style(color="sky", weight="thin")

    # Free point B on ray AB0 -> C = circle(B, a) n ray AC0
    B = g.lerp(A, B0, 0.52)
    d.add_point(B, "B")
    d.construct_circle_by_radius(B, g.midpoint(a1, a2)); d.style(color="sky", weight="thin")
    c_ba = g.Circle(B, g.dist(a1, a2))
    cs = g.line_circle_intersect(g.Line(A, C0), c_ba)
    C = max(cs, key=lambda pt: pt[0])
    d.construct_intersection(
        g.pick_safe_click_on_line(g.Line(A, C0), [A, C0, cs[0], cs[1]], bounds=BOUNDS),
        g.pick_safe_click_on_circle(c_ba, [cs[0], cs[1]], bounds=BOUNDS),
    )
    d.label_point(C, "C")
    d.construct_segment(B, C); d.style(color="blue", weight="thick")
    d.construct_segment(A, B); d.style(color="blue", weight="thick")
    d.construct_segment(A, C); d.style(color="blue", weight="thick")

    # Circumcircle (O, R) of ABC and fixed envelope circle (A, 2R = AA1)!
    d.invoke_tool("Circumcircle", A, B, C)
    O = g.circumcenter(A, B, C); d.label_point(O, "O")
    A1 = r.reflect_point_across_point(d, A, O, label="A1")
    d.construct_circle(A, A1); d.style(color="red", weight="thick")
    # Also locus circle (A, R) of O!
    d.construct_circle(A, O); d.style(color="green", pattern="dashed", weight="thin")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_rev_ex09.png")
    d.drag_vertex(B, [g.lerp(A, B0, 0.36), g.lerp(A, B0, 0.68), B], step_dur=0.6)
    d.finish_problem("sketches/ch03/rev_ex09_sliding_segment_circumcircle_envelope.gsp")


def build_rev_10(d: GSPDriver) -> None:
    """Ch. III Rev Ex. 10: Construct triangle given angle A, altitude h_a, and sum DE + DF of distances from D to AB, AC."""
    d.begin_problem("videos/ch03_rev_ex10_given_A_ha_sum_DE_DF.mp4")
    # Givens at top-left: h_a and s = DE + DF (424 < s < 494 so D lies cleanly on segment BC!)
    h1, h2 = (140, 180), (620, 180)   # ha = 480
    s1, s2 = (140, 260), (612, 260)   # s = 472 -> s/2 = 236
    d.add_point(h1, "h1"); d.add_point(h2, "h2"); d.construct_segment(h1, h2); d.style(color="green", weight="medium")
    d.add_point(s1, "s1"); d.add_point(s2, "s2"); d.construct_segment(s1, s2); d.style(color="orange", weight="medium")
    Ms = g.midpoint(s1, s2); d.construct_midpoint(Ms, "Ms")
    d.construct_segment(s1, Ms); d.style(color="orange", weight="thin")

    # Given angle A at vertex A with rays AB0, AC0 (A = 62°; C0 at 320px well clear of C!)
    A = (960, 310)
    B0 = (620, 960)
    ang_b0 = math.atan2(B0[1] - A[1], B0[0] - A[0])
    ang_c0 = ang_b0 - math.radians(62.0)
    C0 = (A[0] + 320 * math.cos(ang_c0), A[1] + 320 * math.sin(ang_c0))
    d.add_point(A, "A"); d.add_point(B0, "B0"); d.add_point(C0, "C0")
    d.construct_ray(A, B0); d.style(color="sky", weight="thin")
    d.construct_ray(A, C0); d.style(color="sky", weight="thin")

    # Angle bisector m0 of <B0 A C0
    d.construct_angle_bisector(B0, A, C0); d.style(color="purple", weight="thin")
    l_bis = g.angle_bisector_line(B0, A, C0)

    # Parallel to AB0 at distance s/2 inside <A meets bisector m0 at P!
    d.construct_perp(B0, g.lerp(A, B0, 0.45)); d.style(color="sky", weight="thin")
    l_b0p = g.perp_line(B0, g.Line(A, B0))
    d.construct_circle_by_radius(B0, g.lerp(s1, Ms, 0.5)); d.style(color="sky", weight="thin")
    c_s2 = g.Circle(B0, g.dist(s1, Ms))
    q_pts = g.line_circle_intersect(l_b0p, c_s2)
    Q0 = max(q_pts, key=lambda pt: pt[0])  # inward toward angle interior
    d.construct_intersection(
        g.pick_safe_click_on_line(l_b0p, [B0, q_pts[0], q_pts[1]], bounds=BOUNDS),
        g.pick_safe_click_on_circle(c_s2, [q_pts[0], q_pts[1]], bounds=BOUNDS),
    )
    d.label_point(Q0, "Q0")
    d.construct_parallel(Q0, g.lerp(A, B0, 0.45)); d.style(color="orange", weight="thin")
    l_par = g.parallel_line(Q0, g.Line(A, B0))
    P = g.line_line_intersect(l_par, l_bis)
    d.construct_intersection(
        g.pick_safe_click_on_line(l_par, [Q0, P], bounds=BOUNDS),
        g.pick_safe_click_on_line(l_bis, [A, P], bounds=BOUNDS),
        "P",
    )

    # Perp to bisector m0 at P meets circle (A, ha) at D!
    d.construct_perp(P, g.midpoint(A, P)); d.style(color="purple", weight="thin")
    l_pd = g.perp_line(P, l_bis)
    d.construct_circle_by_radius(A, g.midpoint(h1, h2)); d.style(color="green", weight="thin")
    c_ha = g.Circle(A, g.dist(h1, h2))
    ds = g.line_circle_intersect(l_pd, c_ha)
    D = min(ds, key=lambda pt: pt[0])
    d.construct_intersection(
        g.pick_safe_click_on_line(l_pd, [P, ds[0], ds[1]], bounds=BOUNDS),
        g.pick_safe_click_on_circle(c_ha, [ds[0], ds[1]], bounds=BOUNDS),
    )
    D = r.find_actual_dot(d, D, radius=35)
    d.label_point(D, "D")

    # Line BC = perp to AD at D -> meets AB0, AC0 at B, C! Recompute exact l_bc, B, C from actual D!
    d.construct_segment(A, D); d.style(color="green", pattern="solid", weight="medium")
    d.construct_perp(D, g.midpoint(A, D)); d.style(color="sky", pattern="solid", weight="thin")
    l_bc = g.perp_line(D, g.Line(A, D))
    B = g.line_line_intersect(l_bc, g.Line(A, B0))
    C = g.line_line_intersect(l_bc, g.Line(A, C0))
    # l_bc is ALREADY selected; intersect with ray A->B0 for B, then construct line(B, D) and intersect directly with ray A->C0 for C!
    d.select_objects(g.lerp(A, B0, 0.35), clear_first=False); d.construct("intersection"); d.show_labels(); d.rename_selected_label("B")
    B = r.find_actual_dot(d, B, radius=35)
    d.construct_line(B, D); d.style(color="sky", pattern="solid", weight="thin")
    d.select_objects(g.lerp(A, C0, 0.35), clear_first=False); d.construct("intersection"); d.show_labels(); d.rename_selected_label("C")
    C = r.find_actual_dot(d, C, radius=35)
    for X, Y in [(A, B), (B, C), (C, A)]:
        d.construct_segment(X, Y); d.style(color="blue", weight="thick")

    # Draw DE perp AC and DF perp AB to showcase DE + DF = s!
    d.construct_perp(D, g.midpoint(A, B)); d.style(color="sky", pattern="solid", weight="thin")
    F = g.Line(A, B).project(D)
    d.select_objects(g.lerp(A, B, 0.25), clear_first=False); d.construct("intersection"); d.show_labels(); d.rename_selected_label("F")
    d.construct_perp(D, g.midpoint(A, C)); d.style(color="sky", pattern="solid", weight="thin")
    E = g.Line(A, C).project(D)
    d.select_objects(g.lerp(A, C, 0.72), clear_first=False); d.construct("intersection"); d.show_labels(); d.rename_selected_label("E")
    d.construct_segment(D, F); d.style(color="red", pattern="solid", weight="thick")
    d.construct_segment(D, E); d.style(color="red", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_rev_ex10.png")
    d.drag_vertex(s2, [(580, 260), (490, 260), s2], step_dur=0.55)
    d.finish_problem("sketches/ch03/rev_ex10_given_A_ha_sum_DE_DF.gsp")


def build_rev_11(d: GSPDriver) -> None:
    """Ch. III Rev Ex. 11: Foot D of altitude AD and projections P, Q of B, C on diameter AA1 lie on circle (A', A'D)."""
    d.begin_problem("videos/ch03_rev_ex11_D_and_projs_on_diameter_circle_Ap.mp4")
    A, B, C = _tri(d, (880, 310), (540, 1000), (1460, 960))
    d.invoke_tool("Circumcircle", A, B, C)
    O = g.circumcenter(A, B, C); d.label_point(O, "O")
    d.construct_line(A, O); d.style(color="purple", weight="medium")
    l_ao = g.Line(A, O)
    Ap = g.midpoint(B, C); d.construct_midpoint(Ap, "A'")

    # Altitude foot D on BC
    d.construct_perp(A, g.lerp(B, C, 0.25)); d.style(color="green", weight="thin")
    D = g.Line(B, C).project(A)
    d.construct_intersection(g.midpoint(A, D), g.lerp(B, C, 0.72), "D")

    # Projections P, Q of B, C onto circumdiameter AO
    d.construct_perp(B, g.midpoint(A, O)); d.style(color="sky", weight="thin")
    d.construct_perp(C, g.midpoint(A, O)); d.style(color="sky", weight="thin")
    P = l_ao.project(B); Q = l_ao.project(C)
    d.construct_intersection(g.midpoint(B, P), g.pick_safe_click_on_line(l_ao, [A, O, P, Q], bounds=BOUNDS), "P")
    d.construct_intersection(g.midpoint(C, Q), g.pick_safe_click_on_line(l_ao, [A, O, P, Q], bounds=BOUNDS), "Q")
    d.construct_segment(B, P); d.style(color="orange", weight="medium")
    d.construct_segment(C, Q); d.style(color="orange", weight="medium")

    # Circle centered at A' through D passes right through P and Q!
    d.construct_circle(Ap, D); d.style(color="red", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_rev_ex11.png")
    d.drag_vertex(A, [(1020, 300), (770, 360), A], step_dur=0.55)
    d.finish_problem("sketches/ch03/rev_ex11_D_and_projs_on_diameter_circle_Ap.gsp")


# ============================================================================
# REVIEW EXERCISES — MEDIANS (Ex. 12–19)
# ============================================================================

def build_rev_12(d: GSPDriver) -> None:
    """Ch. III Rev Ex. 12: Bisector of B meets medial sides B'C', B'A' in A'', C'': AA'', CC'' perp bisector & B'A''=B'C''."""
    d.begin_problem("videos/ch03_rev_ex12_bisector_medial_triangle_perps.mp4")
    A, B, C = _tri(d, (880, 300), (540, 1020), (1480, 960))
    Ap = g.midpoint(B, C); d.construct_midpoint(Ap, "A'")
    Bp = g.midpoint(C, A); d.construct_midpoint(Bp, "B'")
    Cp = g.midpoint(A, B); d.construct_midpoint(Cp, "C'")
    d.construct_line(Bp, Cp); d.style(color="green", weight="medium")
    d.construct_line(Bp, Ap); d.style(color="green", weight="medium")
    d.construct_segment(Cp, Ap); d.style(color="green", weight="medium")

    d.construct_angle_bisector(A, B, C); d.style(color="purple", weight="thick")
    l_bis = g.angle_bisector_line(A, B, C)
    App = g.line_line_intersect(l_bis, g.Line(Bp, Cp))
    Cpp = g.line_line_intersect(l_bis, g.Line(Bp, Ap))
    d.construct_intersection(
        g.pick_safe_click_on_line(l_bis, [B, App, Cpp], bounds=BOUNDS),
        g.pick_safe_click_on_line(g.Line(Bp, Cp), [Bp, Cp, App], bounds=BOUNDS),
        "A''",
    )
    d.construct_intersection(
        g.pick_safe_click_on_line(l_bis, [B, App, Cpp], bounds=BOUNDS),
        g.pick_safe_click_on_line(g.Line(Bp, Ap), [Bp, Ap, Cpp], bounds=BOUNDS),
        "C''",
    )
    d.construct_segment(A, App); d.style(color="red", weight="thick")
    d.construct_segment(C, Cpp); d.style(color="red", weight="thick")
    d.construct_circle(Bp, App); d.style(color="orange", pattern="dashed", weight="medium")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_rev_ex12.png")
    d.drag_vertex(A, [(1020, 290), (760, 350), A], step_dur=0.55)
    d.finish_problem("sketches/ch03/rev_ex12_bisector_medial_triangle_perps.gsp")


def build_rev_13(d: GSPDriver) -> None:
    """Ch. III Rev Ex. 13: Traces A', B', C' of medians on circumcircle: a*ma:a' = b*mb:b' = c*mc:c'."""
    d.begin_problem("videos/ch03_rev_ex13_median_traces_on_circumcircle.mp4")
    A, B, C = _tri(d, (900, 330), (580, 990), (1440, 950))
    d.invoke_tool("Circumcircle", A, B, C)
    O = g.circumcenter(A, B, C); d.label_point(O, "O")
    c_o = g.Circle(O, g.dist(O, A))
    Ma = g.midpoint(B, C); d.construct_midpoint(Ma)
    Mb = g.midpoint(C, A); d.construct_midpoint(Mb)
    Mc = g.midpoint(A, B); d.construct_midpoint(Mc)

    for V, M_v, lbl in [(A, Ma, "A'"), (B, Mb, "B'"), (C, Mc, "C'")]:
        d.construct_line(V, M_v); d.style(color="green", weight="thin")
    Ap = max(g.line_circle_intersect(g.Line(A, Ma), c_o), key=lambda pt: g.dist(pt, A))
    Bp = max(g.line_circle_intersect(g.Line(B, Mb), c_o), key=lambda pt: g.dist(pt, B))
    Cp = max(g.line_circle_intersect(g.Line(C, Mc), c_o), key=lambda pt: g.dist(pt, C))
    for V, M_v, Vp, lbl in [(A, Ma, Ap, "A'"), (B, Mb, Bp, "B'"), (C, Mc, Cp, "C'")]:
        d.construct_intersection(
            g.pick_safe_click_on_line(g.Line(V, M_v), [V, M_v, Vp], bounds=BOUNDS),
            g.pick_safe_click_on_circle(c_o, [A, B, C, Ap, Bp, Cp], bounds=BOUNDS),
        )
        d.label_point(Vp, lbl)
    for X, Y in [(Ap, Bp), (Bp, Cp), (Cp, Ap)]:
        d.construct_segment(X, Y); d.style(color="red", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_rev_ex13.png")
    d.drag_vertex(A, [(1040, 310), (780, 370), A], step_dur=0.55)
    d.finish_problem("sketches/ch03/rev_ex13_median_traces_on_circumcircle.gsp")


def build_rev_14(d: GSPDriver) -> None:
    """Ch. III Rev Ex. 14: Parallels through A, B, C to medians BB', CC', AA' form a triangle of area 3*[ABC]."""
    d.begin_problem("videos/ch03_rev_ex14_parallels_to_medians_area_3.mp4")
    A, B, C = _tri(d, (960, 500), (740, 960), (1260, 930))
    Ap = g.midpoint(B, C); d.construct_midpoint(Ap, "A'")
    Bp = g.midpoint(C, A); d.construct_midpoint(Bp, "B'")
    Cp = g.midpoint(A, B); d.construct_midpoint(Cp, "C'")
    d.construct_segment(A, Ap); d.style(color="green", weight="medium")
    d.construct_segment(B, Bp); d.style(color="green", weight="medium")
    d.construct_segment(C, Cp); d.style(color="green", weight="medium")

    # Parallel through A to BB', through B to CC', through C to AA'
    d.construct_parallel(A, g.lerp(B, Bp, 0.25)); d.style(color="red", weight="medium")
    d.construct_parallel(B, g.lerp(C, Cp, 0.25)); d.style(color="red", weight="medium")
    d.construct_parallel(C, g.lerp(A, Ap, 0.25)); d.style(color="red", weight="medium")
    lA = g.parallel_line(A, g.Line(B, Bp))
    lB = g.parallel_line(B, g.Line(C, Cp))
    lC = g.parallel_line(C, g.Line(A, Ap))
    P = g.line_line_intersect(lB, lC)
    Q = g.line_line_intersect(lC, lA)
    R = g.line_line_intersect(lA, lB)
    d.construct_intersection(g.midpoint(B, P), g.midpoint(C, P), "P")
    d.construct_intersection(g.midpoint(C, Q), g.midpoint(A, Q), "Q")
    d.construct_intersection(g.midpoint(A, R), g.midpoint(B, R), "R")
    for X, Y in [(P, Q), (Q, R), (R, P)]:
        d.construct_segment(X, Y); d.style(color="red", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_rev_ex14.png")
    d.drag_vertex(A, [(1040, 480), (880, 540), A], step_dur=0.55)
    d.finish_problem("sketches/ch03/rev_ex14_parallels_to_medians_area_3.gsp")


def build_rev_15(d: GSPDriver) -> None:
    """Ch. III Rev Ex. 15: Construct isosceles triangle (AB=AC) given median m_b and altitude h_b to lateral side AC."""
    d.begin_problem("videos/ch03_rev_ex15_isosceles_given_mb_hb.mp4")
    # Givens at top-left: mb = 440, hb = 360
    m1, m2 = (140, 180), (580, 180)
    h1, h2 = (140, 260), (500, 260)
    d.add_point(m1, "m1"); d.add_point(m2, "m2"); d.construct_segment(m1, m2); d.style(color="orange", weight="medium")
    d.add_point(h1, "h1"); d.add_point(h2, "h2"); d.construct_segment(h1, h2); d.style(color="green", weight="medium")

    # Base line AC horizontal at y=1040; E = (960, 1040), B directly above E at distance hb!
    E = (960, 1040); E_r = (1460, 1040)
    d.add_point(E, "E"); d.add_point(E_r)
    d.construct_line(E, E_r); d.style(color="sky", weight="thin")
    l_ac = g.Line(E, E_r)
    d.construct_perp(E, g.midpoint(E, E_r)); d.style(color="sky", weight="thin")
    l_be = g.perp_line(E, l_ac)
    d.construct_circle_by_radius(E, g.midpoint(h1, h2)); d.style(color="green", weight="thin")
    c_hb = g.Circle(E, g.dist(h1, h2))
    B = min(g.line_circle_intersect(l_be, c_hb), key=lambda pt: pt[1])
    d.construct_intersection(
        g.pick_safe_click_on_line(l_be, [E, B], bounds=BOUNDS),
        g.pick_safe_click_on_circle(c_hb, [B], bounds=BOUNDS),
    )
    d.label_point(B, "B")

    # B' on line AC at distance mb from B!
    d.construct_circle_by_radius(B, g.midpoint(m1, m2)); d.style(color="orange", weight="thin")
    c_mb = g.Circle(B, g.dist(m1, m2))
    bps = g.line_circle_intersect(l_ac, c_mb)
    Bp = max(bps, key=lambda pt: pt[0])
    d.construct_intersection(
        g.pick_safe_click_on_line(l_ac, [E, E_r, bps[0], bps[1]], bounds=BOUNDS),
        g.pick_safe_click_on_circle(c_mb, [bps[0], bps[1]], bounds=BOUNDS),
    )
    d.label_point(Bp, "B'")
    d.construct_segment(B, Bp); d.style(color="orange", weight="medium")

    # Apollonius circle for AB = 2*AB': J2 = refl(B, B') [JB:JB'=2:1 ext], J1 = trisection [BJ1:J1B'=2:1 int]!
    J2 = r.reflect_point_across_point(d, B, Bp, label="J2")
    # Build J1 = (B + 2*B')/3 dynamically via centroid of triangle (B, B', E) projected? Better:
    # M_bbp = mid(B, B'), centroid of (B, J2, E)? Wait: (B + B' + B')/3!
    # In triangle B - B' - X (let X = refl(E, B')): median from B to B'X? No: in triangle B-J2-E, mid(B,J2)=B',
    # so centroid G_aux = (B + J2 + E)/3 = (2B' + E)/3... wait!
    # Easy 2-step 2:1 division of BB': draw arbitrary segment from B', double it to get 3 equal parts (Wait:
    # we already have B, B', J2 with B-B' = B'-J2! Reflect B across B' gave J2! Now pick free aux pt Q_aux,
    # M_bq = mid(B, Q_aux), M_j = mid(J2, Q_aux) -> line B'M_bq? Better: in triangle B - Q - J2, B' = mid(B, J2);
    # let M_q = mid(B', Q_aux), then B - M_q meets Q_aux - J2? Wait: centroid of (B, Q_aux, J2) is on Q_aux - B' at 1/3!
    # Even simpler: J1 = (B + 2*B')/3 lies on BB' AND is centroid of triangle (B, Bp, Bp)!
    # Classic parallel trisection of BB': ray from B' through E -> E1 = refl(B', E), E2 = refl(E, E1) ->
    # B'E : B'E1 : B'E2 = 1 : 2 : 3! Connect E2 to B, parallel through E to E2B meets BB' at J1 (BJ1:J1B' = 2:1)!!
    E1 = r.reflect_point_across_point(d, Bp, E)
    E2 = r.reflect_point_across_point(d, E, E1)
    d.construct_segment(E2, B); d.style(color="sky", weight="thin")
    d.construct_parallel(E, g.midpoint(E2, B)); d.style(color="sky", weight="thin")
    J1 = g.lerp(B, Bp, 2.0 / 3.0)
    d.construct_intersection(
        g.pick_safe_click_on_line(g.parallel_line(E, g.Line(E2, B)), [E, J1], bounds=BOUNDS),
        g.lerp(B, Bp, 0.35),
        "J1",
    )

    # Apollonius circle on diameter J1J2 meets line AC at A -> C = reflect(A, B')!
    d.construct_segment(J1, J2); d.style(color="sky", weight="thin")
    M_ap = g.midpoint(J1, J2); d.construct_midpoint(M_ap, "O_ap")
    d.construct_circle(M_ap, J1); d.style(color="purple", weight="medium")
    c_ap = g.Circle(M_ap, g.dist(M_ap, J1))
    as_pts = g.line_circle_intersect(l_ac, c_ap)
    A = min(as_pts, key=lambda pt: pt[0])  # left of E so AB = AC!
    d.construct_intersection(
        g.pick_safe_click_on_line(l_ac, [E, Bp, E_r, as_pts[0], as_pts[1]], bounds=BOUNDS),
        g.pick_safe_click_on_circle(c_ap, [J1, J2, as_pts[0], as_pts[1]], bounds=BOUNDS),
    )
    d.label_point(A, "A")
    C = r.reflect_point_across_point(d, A, Bp, label="C")
    for X, Y in [(A, B), (B, C), (C, A)]:
        d.construct_segment(X, Y); d.style(color="blue", weight="thick")
    d.construct_segment(B, E); d.style(color="green", weight="medium")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_rev_ex15.png")
    d.drag_vertex(m2, [(610, 180), (550, 180), m2], step_dur=0.55)
    d.finish_problem("sketches/ch03/rev_ex15_isosceles_given_mb_hb.gsp")


def build_rev_16(d: GSPDriver) -> None:
    """Ch. III Rev Ex. 16: Circumradii R of ABC, r',r'',r''' of BCG,CAG,ABG, r of median tri: 4*R*r^2 = 3*r'*r''*r'''."""
    d.begin_problem("videos/ch03_rev_ex16_circumradii_centroid_subtriangles.mp4")
    A, B, C = _tri(d, (920, 320), (580, 1020), (1440, 960))
    d.invoke_tool("Circumcircle", A, B, C)
    O = g.circumcenter(A, B, C); d.label_point(O, "O")
    G = _centroid(d, A, B, C, "G")
    d.construct_segment(G, A); d.style(color="green", weight="thin")
    d.construct_segment(G, B); d.style(color="green", weight="thin")
    d.construct_segment(G, C); d.style(color="green", weight="thin")

    # Circumcircles of BCG, CAG, ABG!
    d.invoke_tool("Circumcircle", B, C, G)
    d.invoke_tool("Circumcircle", C, A, G)
    d.invoke_tool("Circumcircle", A, B, G)

    # Also build median triangle scaled by 2/3 -> triangle G - M_bc - K where M_bc = mid(B,C), K = refl(G, M_bc)!
    # Wait: in triangle B - G - K (where K = refl(G, A')): BG = 2/3 mb, BK = CG = 2/3 mc, GK = 2/3 ma!
    # So triangle BGK is directly similar (ratio 2/3) to the median triangle!
    Ap = g.midpoint(B, C); d.construct_midpoint(Ap, "A'")
    K = r.reflect_point_across_point(d, G, Ap, label="K")
    for X, Y in [(B, G), (G, K), (K, B)]:
        d.construct_segment(X, Y); d.style(color="red", weight="thick")
    d.invoke_tool("Circumcircle", B, G, K)

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_rev_ex16.png")
    d.drag_vertex(A, [(1050, 310), (800, 360), A], step_dur=0.55)
    d.finish_problem("sketches/ch03/rev_ex16_circumradii_centroid_subtriangles.gsp")


def build_rev_17(d: GSPDriver) -> None:
    """Ch. III Rev Ex. 17: Variable circle through A, B meets fixed line l through A in M => loci of centroid(AMO) & mid(OM) are lines."""
    d.begin_problem("videos/ch03_rev_ex17_variable_circle_loci_centroid_midradius.mp4")
    A, B = (640, 760), (960, 1080)
    L1 = (1460, 520)
    d.add_point(A, "A"); d.add_point(B, "B"); d.add_point(L1, "L1")
    d.construct_segment(A, B); d.style(color="blue", weight="medium")
    d.construct_line(A, L1); d.style(color="blue", weight="medium")
    l_fix = g.Line(A, L1)

    # Perp bisector of AB (locus of O); put O on a finite segment along l_pb so Locus stays on one clean branch!
    d.invoke_tool("Perp Bisector", A, B)
    l_pb = g.perp_bisector(A, B)
    pb_a = l_pb.point_at(-3.2)
    pb_b = l_pb.point_at(-0.4)
    d.add_point(pb_a); d.add_point(pb_b)
    d.construct_segment(pb_a, pb_b); d.style(color="sky", pattern="solid", weight="thin")

    # Free center O on finite segment pb_a-pb_b -> circle (O, OA) meets l_fix at M
    O = l_pb.point_at(-1.8)
    d.add_point(O, "O")
    d.construct_circle(O, A); d.style(color="purple", weight="medium")
    c_o = g.Circle(O, g.dist(O, A))
    M = max(g.line_circle_intersect(l_fix, c_o), key=lambda pt: g.dist(pt, A))
    d.construct_intersection(
        g.pick_safe_click_on_line(l_fix, [A, L1, M], bounds=BOUNDS),
        g.pick_safe_click_on_circle(c_o, [A, B, M], bounds=BOUNDS),
    )
    d.label_point(M, "M")
    d.construct_segment(O, M); d.style(color="green", weight="thick")
    d.construct_segment(O, A); d.style(color="sky", weight="thin")
    N = g.midpoint(O, M); d.construct_midpoint(N, "N")
    G = _centroid(d, A, M, O, "G")

    # Exact straight-line loci using GSP's native Construct -> Locus!
    d.construct_locus(G, O); d.style(color="red", weight="thick")
    d.construct_locus(N, O); d.style(color="orange", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_rev_ex17.png")
    d.drag_vertex(O, [l_pb.point_at(-3.0), l_pb.point_at(-0.6), O], step_dur=0.6)
    d.finish_problem("sketches/ch03/rev_ex17_variable_circle_loci_centroid_midradius.gsp")


def build_rev_18(d: GSPDriver) -> None:
    """Ch. III Rev Ex. 18: Parallels through G to sides meet sides in Ab,Ac,Bc,Ba,Ca,Cb => [AbBcCa] = [AcBaCb]."""
    d.begin_problem("videos/ch03_rev_ex18_parallels_through_G_equal_triangles.mp4")
    A, B, C = _tri(d, (920, 290), (520, 1050), (1480, 990))
    G = _centroid(d, A, B, C, "G")

    # Parallels through G to BC, CA, AB
    d.construct_parallel(G, g.lerp(B, C, 0.25)); d.style(color="sky", weight="thin")
    d.construct_parallel(G, g.lerp(C, A, 0.25)); d.style(color="sky", weight="thin")
    d.construct_parallel(G, g.lerp(A, B, 0.25)); d.style(color="sky", weight="thin")
    l_bc = g.parallel_line(G, g.Line(B, C))
    l_ca = g.parallel_line(G, g.Line(C, A))
    l_ab = g.parallel_line(G, g.Line(A, B))

    Ab = g.line_line_intersect(l_bc, g.Line(A, B))
    Ac = g.line_line_intersect(l_bc, g.Line(A, C))
    Bc = g.line_line_intersect(l_ca, g.Line(B, C))
    Ba = g.line_line_intersect(l_ca, g.Line(B, A))
    Ca = g.line_line_intersect(l_ab, g.Line(C, A))
    Cb = g.line_line_intersect(l_ab, g.Line(C, B))

    d.construct_intersection(g.midpoint(G, Ab), g.lerp(A, B, 0.45), "Ab")
    d.construct_intersection(g.midpoint(G, Ac), g.lerp(A, C, 0.45), "Ac")
    d.construct_intersection(g.midpoint(G, Bc), g.lerp(B, C, 0.45), "Bc")
    d.construct_intersection(g.midpoint(G, Ba), g.lerp(B, A, 0.45), "Ba")
    d.construct_intersection(g.midpoint(G, Ca), g.lerp(C, A, 0.45), "Ca")
    d.construct_intersection(g.midpoint(G, Cb), g.lerp(C, B, 0.45), "Cb")

    for X, Y in [(Ab, Bc), (Bc, Ca), (Ca, Ab)]:
        d.construct_segment(X, Y); d.style(color="red", weight="thick")
    for X, Y in [(Ac, Ba), (Ba, Cb), (Cb, Ac)]:
        d.construct_segment(X, Y); d.style(color="green", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_rev_ex18.png")
    d.drag_vertex(A, [(1060, 280), (800, 340), A], step_dur=0.55)
    d.finish_problem("sketches/ch03/rev_ex18_parallels_through_G_equal_triangles.gsp")


def build_rev_19(d: GSPDriver) -> None:
    """Ch. III Rev Ex. 19: Produce sides by k=1 -> A1B1C1 and midpoints A2B2C2 share centroid G; area ratio 7/4."""
    d.begin_problem("videos/ch03_rev_ex19_produced_sides_shared_centroid.mp4")
    # Compact inner triangle so k=1 extensions fit cleanly on canvas!
    A, B, C = _tri(d, (960, 560), (800, 860), (1180, 840))
    G = _centroid(d, A, B, C, "G")

    # k = 1: CA1 = BC -> A1 = refl(B, C); AB1 = CA -> B1 = refl(C, A); BC1 = AB -> C1 = refl(A, B)!
    A1 = r.reflect_point_across_point(d, B, C, label="A1")
    B1 = r.reflect_point_across_point(d, C, A, label="B1")
    C1 = r.reflect_point_across_point(d, A, B, label="C1")
    for X, Y in [(A1, B1), (B1, C1), (C1, A1)]:
        d.construct_segment(X, Y); d.style(color="purple", weight="medium")

    # Midpoints A2, B2, C2 of AA1, BB1, CC1
    d.construct_segment(A, A1); d.style(color="sky", weight="thin")
    d.construct_segment(B, B1); d.style(color="sky", weight="thin")
    d.construct_segment(C, C1); d.style(color="sky", weight="thin")
    A2 = g.midpoint(A, A1); d.construct_midpoint(A2, "A2")
    B2 = g.midpoint(B, B1); d.construct_midpoint(B2, "B2")
    C2 = g.midpoint(C, C1); d.construct_midpoint(C2, "C2")
    for X, Y in [(A2, B2), (B2, C2), (C2, A2)]:
        d.construct_segment(X, Y); d.style(color="red", weight="thick")
    # Draw medians of A2B2C2 to verify they pass right through G!
    Ma2 = g.midpoint(B2, C2); d.construct_midpoint(Ma2)
    Mb2 = g.midpoint(C2, A2); d.construct_midpoint(Mb2)
    d.construct_segment(A2, Ma2); d.style(color="green", pattern="dashed", weight="thin")
    d.construct_segment(B2, Mb2); d.style(color="green", pattern="dashed", weight="thin")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_rev_ex19.png")
    d.drag_vertex(A, [(1020, 540), (900, 600), A], step_dur=0.55)
    d.finish_problem("sketches/ch03/rev_ex19_produced_sides_shared_centroid.gsp")


# ============================================================================
# REVIEW EXERCISES — TRITANGENT CIRCLES PART 1 (Ex. 20–24)
# ============================================================================

def build_rev_20(d: GSPDriver) -> None:
    """Ch. III Rev Ex. 20: Construct the bisector of an angle whose vertex is inaccessible."""
    d.begin_problem("videos/ch03_rev_ex20_bisector_inaccessible_vertex.mp4")
    # Two lines l1, l2 whose intersection lies far off-canvas to the left!
    P1, Q1 = (460, 560), (1560, 320)
    P2, Q2 = (460, 960), (1560, 1200)
    d.add_point(P1, "P1"); d.add_point(Q1, "Q1")
    d.add_point(P2, "P2"); d.add_point(Q2, "Q2")
    d.construct_line(P1, Q1); d.style(color="blue", weight="thick")
    d.construct_line(P2, Q2); d.style(color="blue", weight="thick")

    # Transversal 1: P1-P2 -> interior angle bisectors at P1 and P2 meet at I1!
    d.construct_segment(P1, P2); d.style(color="sky", weight="thin")
    d.construct_angle_bisector(Q1, P1, P2); d.style(color="green", weight="thin")
    d.construct_angle_bisector(Q2, P2, P1); d.style(color="green", weight="thin")
    l1a = g.angle_bisector_line(Q1, P1, P2)
    l1b = g.angle_bisector_line(Q2, P2, P1)
    I1 = g.line_line_intersect(l1a, l1b)
    d.construct_intersection(g.midpoint(P1, I1), g.midpoint(P2, I1), "I1")

    # Transversal 2: Q1-Q2 -> interior angle bisectors at Q1 and Q2 meet at I2!
    d.construct_segment(Q1, Q2); d.style(color="sky", weight="thin")
    d.construct_angle_bisector(P1, Q1, Q2); d.style(color="orange", weight="thin")
    d.construct_angle_bisector(P2, Q2, Q1); d.style(color="orange", weight="thin")
    l2a = g.angle_bisector_line(P1, Q1, Q2)
    l2b = g.angle_bisector_line(P2, Q2, Q1)
    I2 = g.line_line_intersect(l2a, l2b)
    d.construct_intersection(g.midpoint(Q1, I2), g.midpoint(Q2, I2), "I2")

    # Line I1-I2 is the exact angle bisector!
    d.construct_line(I1, I2); d.style(color="red", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_rev_ex20.png")
    d.drag_vertex(Q1, [(1560, 260), (1560, 420), Q1], step_dur=0.55)
    d.finish_problem("sketches/ch03/rev_ex20_bisector_inaccessible_vertex.gsp")


def build_rev_21(d: GSPDriver) -> None:
    """Ch. III Rev Ex. 21: If internal bisector AI bisects <BIC, then triangle ABC is isosceles (AB = AC)."""
    d.begin_problem("videos/ch03_rev_ex21_AI_bisects_BIC_isosceles.mp4")
    # Dynamic isosceles triangle (A on perp bisector of BC) + incenter I + bisectors AI, BI, CI
    B, C = (580, 1040), (1460, 1040)
    d.add_point(B, "B"); d.add_point(C, "C")
    d.construct_segment(B, C); d.style(color="blue", weight="thick")
    d.invoke_tool("Perp Bisector", B, C)
    A = (1020, 300)
    d.add_point(A, "A")
    d.construct_segment(A, B); d.style(color="blue", weight="thick")
    d.construct_segment(A, C); d.style(color="blue", weight="thick")

    d.invoke_tool("Incircle", A, B, C)
    I = g.incenter(A, B, C); d.label_point(I, "I")
    d.construct_segment(A, I); d.style(color="red", weight="thick")
    d.construct_segment(B, I); d.style(color="green", weight="thick")
    d.construct_segment(C, I); d.style(color="green", weight="thick")
    # Extend AI to foot U on BC -> <BIU = <CIU (since BI=CI and IU perp BC)!
    U = g.midpoint(B, C); d.construct_midpoint(U, "U")
    d.construct_segment(I, U); d.style(color="red", pattern="dashed", weight="medium")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_rev_ex21.png")
    d.drag_vertex(A, [(1020, 220), (1020, 460), A], step_dur=0.55)
    d.finish_problem("sketches/ch03/rev_ex21_AI_bisects_BIC_isosceles.gsp")


def build_rev_22(d: GSPDriver) -> None:
    """Ch. III Rev Ex. 22: Construct triangle given area S (= s0^2), angle A, and segment d = IIa."""
    d.begin_problem("videos/ch03_rev_ex22_given_area_A_IIa.mp4")
    # Givens at top-left: d = IIa (length 460), s0 (side of square of area S, length 220), angle A = 58°!
    d1, d2 = (140, 170), (600, 170)   # d = 460 -> MB = d/2 = 230
    s1, s2 = (140, 240), (360, 240)   # s0 = 220 -> S = 48400 -> ha = 2*s0^2 / BC
    W, a1 = (150, 420), (390, 420)
    ang_deg = 58.0
    a2 = (W[0] + 240 * math.cos(math.radians(ang_deg)), W[1] - 240 * math.sin(math.radians(ang_deg)))
    d.add_point(d1, "d1"); d.add_point(d2, "d2"); d.construct_segment(d1, d2); d.style(color="purple", weight="medium")
    d.add_point(s1, "s1"); d.add_point(s2, "s2"); d.construct_segment(s1, s2); d.style(color="orange", weight="medium")
    d.add_point(W, "W"); d.add_point(a1, "a1"); d.add_point(a2, "a2")
    d.construct_segment(W, a1); d.style(color="green", weight="medium")
    d.construct_segment(W, a2); d.style(color="green", weight="medium")

    # Step 1: Circle (M, d/2), isosceles triangle MBC with <BMC = 180° - A!
    Md = g.midpoint(d1, d2); d.construct_midpoint(Md)
    d.construct_segment(d1, Md); d.style(color="purple", weight="thin")
    M = (1140, 1140)
    d.add_point(M, "M")
    d.construct_circle_by_radius(M, g.lerp(d1, Md, 0.5)); d.style(color="purple", weight="thin")
    r_m = g.dist(d1, Md)
    c_m = g.Circle(M, r_m)
    # Place B on upper-left of circle (M, d/2) at angle -180 + (180-A)/2? Even simpler: B at -150°,
    # draw diameter B-M-B_ext, copy angle A from ray M->B_ext to upper-right -> meets (M) at C!
    B = g.circle_point_at_angle(M, r_m, -149)
    d.add_point(B, "B")
    B_ext = r.reflect_point_across_point(d, B, M, label="B_ext")
    l_mc = r.copy_angle_to_ray(d, W, a1, a2, M, B_ext, same_orientation=True, ray_dst_exists=False)
    c_pts = g.line_circle_intersect(l_mc, c_m)
    # Pick C on ray M->l_mc.p2 (the side making <BMC = 180 - A, i.e. upper-right!)
    C = min(c_pts, key=lambda pt: pt[1])
    d.construct_intersection(
        g.pick_safe_click_on_line(l_mc, [M, c_pts[0], c_pts[1]], bounds=BOUNDS),
        g.pick_safe_click_on_circle(c_m, [B, B_ext, c_pts[0], c_pts[1]], bounds=BOUNDS),
    )
    d.label_point(C, "C")
    C = r.find_actual_dot(d, C)
    d.construct_segment(B, C); d.style(color="blue", weight="thick")

    # Step 2: Circumcircle of MBC IS the circumcircle of ABC!
    d.invoke_tool("Circumcircle", M, B, C)
    O = g.circumcenter(M, B, C); d.label_point(O, "O")
    c_o = g.Circle(O, g.dist(O, B))

    # Step 3: Fourth proportional ha = (2*s0)*s0 / BC via right-angle/parallel construction at B!
    # Lay off 2*s0 along perp to BC at B? Let's use clean Thales parallel:
    # On ray B->C, BC is already length a; reflect s1 across s2 -> s3 gives s1s3 = 2*s0!
    s3 = r.reflect_point_across_point(d, s1, s2, label="s3")
    d.construct_segment(s1, s3); d.style(color="orange", weight="thin")
    # At B: ray perp to BC upward -> lay off s0 to P1 and 2*s0 to P2? Wait: BC : s0 = 2*s0 : ha!
    # Put P1 on ray BC at distance s0 from B (lay_off_on_ray), put Q1 on perp ray from B at distance 2*s0 ->
    # No: on ray B->C we have C (dist a) and P1 (dist s0); on perp ray upward from B lay off 2*s0 to Q1!
    # Connect C to Q1, parallel through P1 to CQ1? Wait: that gives s0 * (2*s0) / a = ha directly on the perp ray!!
    # CHECK: B-P1 / B-C = B-H0 / B-Q1 => s0 / a = B-H0 / (2*s0) => B-H0 = 2*s0^2 / a = ha!!
    # YES!! AND H0 IS ALREADY ON THE PERPENDICULAR TO BC AT B AT HEIGHT ha!!
    d.construct_perp(B, g.midpoint(B, C)); d.style(color="sky", weight="thin")
    l_bperp = g.perp_line(B, g.Line(B, C))
    v_bc = g.sub(C, B)
    n_up = (-v_bc[1], v_bc[0])
    if n_up[1] > 0:
        n_up = (-n_up[0], -n_up[1])
    B_up = g.add(B, g.scale(g.unit(n_up), 150))
    d.add_point(B_up)

    P1 = r.lay_off_on_ray(d, B, C, g.lerp(s1, s2, 0.5), g.dist(s1, s2),
                          label="P1", hide_ray=True, hide_dir_pt=False, ray_already_exists=False)
    Q1 = r.lay_off_on_ray(d, B, B_up, g.lerp(s2, s3, 0.5), g.dist(s1, s3),
                          label="Q1", hide_ray=True, hide_dir_pt=False, ray_already_exists=False)
    d.construct_segment(C, Q1); d.style(color="sky", weight="thin")
    d.construct_parallel(P1, g.midpoint(C, Q1)); d.style(color="orange", weight="thin")
    H0 = g.line_line_intersect(g.parallel_line(P1, g.Line(C, Q1)), l_bperp)
    d.construct_intersection(
        g.pick_safe_click_on_line(g.parallel_line(P1, g.Line(C, Q1)), [P1, H0], bounds=BOUNDS),
        g.pick_safe_click_on_line(l_bperp, [B, B_up, Q1, H0], bounds=BOUNDS),
        "H0",
    )

    # Step 4: Parallel to BC through H0 meets circumcircle (O) at A!
    d.construct_parallel(H0, g.lerp(B, C, 0.25)); d.style(color="green", weight="thin")
    l_ha = g.parallel_line(H0, g.Line(B, C))
    as_pts = g.line_circle_intersect(l_ha, c_o)
    A = min(as_pts, key=lambda pt: pt[0])
    d.construct_intersection(
        g.pick_safe_click_on_line(l_ha, [H0, as_pts[0], as_pts[1]], bounds=BOUNDS),
        g.pick_safe_click_on_circle(c_o, [M, B, C, as_pts[0], as_pts[1]], bounds=BOUNDS),
    )
    d.label_point(A, "A")
    for X, Y in [(A, B), (B, C), (C, A)]:
        d.construct_segment(X, Y); d.style(color="blue", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_rev_ex22.png")
    d.drag_vertex(s2, [(385, 240), (330, 240), s2], step_dur=0.55)
    d.finish_problem("sketches/ch03/rev_ex22_given_area_A_IIa.gsp")


def build_rev_23(d: GSPDriver) -> None:
    """Ch. III Rev Ex. 23: Circle through altitude foot D, I, Ia meets AD again in L => AL = 2R."""
    d.begin_problem("videos/ch03_rev_ex23_circle_D_I_Ia_AL_equals_2R.mp4")
    # Compact upper triangle so Ia and L fit comfortably inside canvas!
    A, B, C = _tri(d, (880, 420), (660, 820), (1180, 800))
    d.invoke_tool("Circumcircle", A, B, C)
    O = g.circumcenter(A, B, C); d.label_point(O, "O")
    d.invoke_tool("Incircle", A, B, C)
    I = g.incenter(A, B, C); d.label_point(I, "I")

    # Excenter Ia: intersection of external bisectors of B and C (perps to BI, CI at B, C)!
    d.construct_segment(B, I); d.style(color="sky", weight="thin")
    d.construct_segment(C, I); d.style(color="sky", weight="thin")
    d.construct_perp(B, g.midpoint(B, I)); d.style(color="sky", weight="thin")
    d.construct_perp(C, g.midpoint(C, I)); d.style(color="sky", weight="thin")
    l_bi_ext = g.perp_line(B, g.Line(B, I))
    l_ci_ext = g.perp_line(C, g.Line(C, I))
    Ia = g.line_line_intersect(l_bi_ext, l_ci_ext)
    d.construct_intersection(g.midpoint(B, Ia), g.midpoint(C, Ia), "Ia")

    # Altitude line AD and foot D
    d.construct_perp(A, g.lerp(B, C, 0.25)); d.style(color="green", weight="thin")
    l_ad = g.perp_line(A, g.Line(B, C))
    D = g.Line(B, C).project(A)
    d.construct_intersection(g.midpoint(A, D), g.lerp(B, C, 0.72), "D")

    # Circumcircle of D, I, Ia meets line AD again in L!
    d.invoke_tool("Circumcircle", D, I, Ia)
    c_di = g.circumcircle(D, I, Ia)
    L = max(g.line_circle_intersect(l_ad, c_di), key=lambda pt: g.dist(pt, D))
    d.construct_intersection(
        g.pick_safe_click_on_line(l_ad, [A, D, L], bounds=BOUNDS),
        g.pick_safe_click_on_circle(c_di, [D, I, Ia, L], bounds=BOUNDS),
    )
    d.label_point(L, "L")
    d.construct_segment(A, L); d.style(color="red", weight="thick")
    # Diameter AA1 = 2R and circle (A, A1) passing right through L!
    A1 = r.reflect_point_across_point(d, A, O, label="A1")
    d.construct_segment(A, A1); d.style(color="purple", weight="medium")
    d.construct_circle(A, A1); d.style(color="orange", pattern="dashed", weight="thin")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_rev_ex23.png")
    d.drag_vertex(A, [(940, 410), (820, 450), A], step_dur=0.55)
    d.finish_problem("sketches/ch03/rev_ex23_circle_D_I_Ia_AL_equals_2R.gsp")


def build_rev_24(d: GSPDriver) -> None:
    """Ch. III Rev Ex. 24: Fixed Ib, Ic and constant length BC => A on line IbIc, fixed dirs AB,AC, O on circle."""
    d.begin_problem("videos/ch03_rev_ex24_fixed_Ib_Ic_const_BC.mp4")
    # Constant length a = BC at top-left; fixed Ib, Ic with circle on diameter IbIc!
    a1, a2 = (140, 200), (460, 200)  # a = 320
    d.add_point(a1, "a1"); d.add_point(a2, "a2")
    d.construct_segment(a1, a2); d.style(color="orange", weight="medium")

    Ib, Ic = (620, 620), (1460, 620)
    d.add_point(Ib, "Ib"); d.add_point(Ic, "Ic")
    d.construct_segment(Ib, Ic); d.style(color="red", pattern="solid", weight="medium")
    Mp = g.midpoint(Ib, Ic); d.construct("midpoint"); d.show_labels(); d.rename_selected_label("M'")
    d.construct_line(Ib, Ic); d.style(color="red", pattern="solid", weight="thin")
    l_ibc = g.Line(Ib, Ic)
    d.construct_circle(Mp, Ib); d.style(color="purple", weight="medium")
    c_mp = g.Circle(Mp, g.dist(Mp, Ib))

    # Free point B on lower arc of (M', M'Ib); C = circle(B, a) n (M', M'Ib)!
    B = g.circle_point_at_angle(Mp, c_mp.radius, 128)
    d.add_point(B, "B")
    d.construct_circle_by_radius(B, g.midpoint(a1, a2)); d.style(color="sky", weight="thin")
    c_ba = g.Circle(B, g.dist(a1, a2))
    cs = g.circle_circle_intersect(c_ba, c_mp)
    C = max(cs, key=lambda pt: pt[0])
    d.construct_intersection(
        g.pick_safe_click_on_circle(c_ba, [cs[0], cs[1]], bounds=BOUNDS),
        g.pick_safe_click_on_circle(c_mp, [Ib, Ic, B, cs[0], cs[1]], bounds=BOUNDS),
    )
    d.label_point(C, "C")

    # Line AB is reflection of line BC across internal bisector BIb -> meets IbIc at A!
    d.construct_line(B, Ib); d.style(color="sky", weight="thin")
    d.select_objects(g.midpoint(B, Ib))
    d.transform("mark_mirror")
    d.select_objects(C)
    d.transform("reflect")
    # Reflected point C_refl lies on line AB!
    l_bib = g.Line(B, Ib)
    Fc = l_bib.project(C)
    C_refl = g.sub(g.scale(Fc, 2), C)
    d.construct_line(B, C_refl); d.style(color="sky", weight="thin")
    A = g.line_line_intersect(g.Line(B, C_refl), l_ibc)
    d.construct_intersection(
        g.pick_safe_click_on_line(g.Line(B, C_refl), [B, C_refl, A], bounds=BOUNDS),
        g.pick_safe_click_on_line(l_ibc, [Ib, Ic, Mp, A], bounds=BOUNDS),
        "A",
    )
    for X, Y in [(A, B), (B, C), (C, A)]:
        d.construct_segment(X, Y); d.style(color="blue", weight="thick")

    # Circumcenter O traces fixed circle (M', M'O)!
    d.invoke_tool("Circumcircle", A, B, C)
    O = g.circumcenter(A, B, C); d.label_point(O, "O")
    d.construct_circle(Mp, O); d.style(color="green", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_rev_ex24.png")
    B1 = g.circle_point_at_angle(Mp, c_mp.radius, 112)
    B2 = g.circle_point_at_angle(Mp, c_mp.radius, 144)
    d.drag_vertex(B, [B1, B2, B], step_dur=0.6)
    d.finish_problem("sketches/ch03/rev_ex24_fixed_Ib_Ic_const_BC.gsp")


ALL_BUILDERS = {
    "rev_01": build_rev_01,
    "rev_02": build_rev_02,
    "rev_03": build_rev_03,
    "rev_04": build_rev_04,
    "rev_05": build_rev_05,
    "rev_06": build_rev_06,
    "rev_07": build_rev_07,
    "rev_08": build_rev_08,
    "rev_09": build_rev_09,
    "rev_10": build_rev_10,
    "rev_11": build_rev_11,
    "rev_12": build_rev_12,
    "rev_13": build_rev_13,
    "rev_14": build_rev_14,
    "rev_15": build_rev_15,
    "rev_16": build_rev_16,
    "rev_17": build_rev_17,
    "rev_18": build_rev_18,
    "rev_19": build_rev_19,
    "rev_20": build_rev_20,
    "rev_21": build_rev_21,
    "rev_22": build_rev_22,
    "rev_23": build_rev_23,
    "rev_24": build_rev_24,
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

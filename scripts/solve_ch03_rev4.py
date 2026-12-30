#!/usr/bin/env python3
"""
Chapter III — Miscellaneous Exercises Part 1 (pp. 120–122, Exercises 73–93)
21 dynamic Euclidean constructions built live in Geometer's Sketchpad 5.11.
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


def _centroid(d: GSPDriver, P: g.Pt, Q: g.Pt, R: g.Pt, label: str = "G", sides_exist: bool = True) -> g.Pt:
    if not sides_exist:
        d.construct_segment(Q, R); d.style(color="sky", weight="hairline")
        d.construct_segment(R, P); d.style(color="sky", weight="hairline")
    M1 = g.midpoint(Q, R); d.construct_midpoint(g.lerp(Q, R, 0.32))
    M2 = g.midpoint(R, P); d.construct_midpoint(g.lerp(R, P, 0.32))
    d.construct_segment(P, M1); d.style(color="sky", weight="hairline")
    d.construct_segment(Q, M2); d.style(color="sky", weight="hairline")
    G = g.centroid(P, Q, R)
    d.construct_intersection(g.lerp(P, M1, 0.35), g.lerp(Q, M2, 0.35), label)
    to_hide = [g.lerp(P, M1, 0.2), g.lerp(Q, M2, 0.2), M1, M2]
    if not sides_exist:
        to_hide.extend([g.lerp(Q, R, 0.2), g.lerp(R, P, 0.2)])
    d.select_objects(*to_hide)
    d.hide_selected()
    return G


# ============================================================================
# MISCELLANEOUS EXERCISES PART 1 (Ex. 73–93)
# ============================================================================

def build_rev_73(d: GSPDriver) -> None:
    """Ch. III Misc Ex. 73: Euler lines of AEF, BFD, CDE concur on the nine-point circle of ABC."""
    d.begin_problem("videos/ch03_rev_ex73_euler_lines_orthic_corners_concur_ninepoint.mp4")
    A, B, C = _tri(d, (880, 290), (520, 1050), (1480, 990))
    d.invoke_tool("Nine-Point Circle", A, B, C)
    d.invoke_tool("Orthocenter", A, B, C)
    H = g.orthocenter(A, B, C); d.label_point(H, "H")
    D = g.Line(B, C).project(A); E = g.Line(C, A).project(B); F = g.Line(A, B).project(C)
    d.label_point(D, "D"); d.label_point(E, "E"); d.label_point(F, "F")
    for U, V in [(D, E), (E, F), (F, D)]:
        d.construct_segment(U, V); d.style(color="green", weight="medium")

    # Circumcenters of AEF, BFD, CDE are the Euler points P, Q, R = mid(H, A), mid(H, B), mid(H, C)!
    d.construct_segment(H, A); d.style(color="sky", weight="hairline")
    d.construct_segment(H, B); d.style(color="sky", weight="hairline")
    d.construct_segment(H, C); d.style(color="sky", weight="hairline")
    P = g.midpoint(H, A); d.construct_midpoint(P, "P")
    Q = g.midpoint(H, B); d.construct_midpoint(Q, "Q")
    R = g.midpoint(H, C); d.construct_midpoint(R, "R")

    # Orthocenters Ha, Hb, Hc of AEF, BFD, CDE
    d.invoke_tool("Orthocenter", A, E, F); Ha = g.orthocenter(A, E, F); d.label_point(Ha, "Ha")
    d.invoke_tool("Orthocenter", B, F, D); Hb = g.orthocenter(B, F, D); d.label_point(Hb, "Hb")
    d.invoke_tool("Orthocenter", C, D, E); Hc = g.orthocenter(C, D, E); d.label_point(Hc, "Hc")

    # Three Euler lines P-Ha, Q-Hb, R-Hc concur at K right ON the nine-point circle!
    d.construct_line(P, Ha); d.style(color="red", weight="thick")
    d.construct_line(Q, Hb); d.style(color="red", weight="thick")
    d.construct_line(R, Hc); d.style(color="red", weight="thick")
    K = g.line_line_intersect(g.Line(P, Ha), g.Line(Q, Hb))
    d.construct_intersection(
        g.pick_safe_click_on_line(g.Line(P, Ha), [P, Ha, K], bounds=BOUNDS),
        g.pick_safe_click_on_line(g.Line(Q, Hb), [Q, Hb, K], bounds=BOUNDS),
        "K",
    )

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_rev_ex73.png")
    d.drag_vertex(A, [(1020, 280), (760, 340), A], step_dur=0.55)
    d.finish_problem("sketches/ch03/rev_ex73_euler_lines_orthic_corners_concur_ninepoint.gsp")


def build_rev_74(d: GSPDriver) -> None:
    """Ch. III Misc Ex. 74: Triangle PQR inscribed in & similar to ABC => orthocenter of PQR is circumcenter O of ABC."""
    d.begin_problem("videos/ch03_rev_ex74_inscribed_similar_tri_orthocenter_is_O.mp4")
    A, B, C = _tri(d, (920, 290), (540, 1040), (1460, 990))
    d.invoke_tool("Circumcircle", A, B, C)
    O = g.circumcenter(A, B, C); d.label_point(O, "O")

    # Free point P on BC -> R = circle(O, B, P) n AB, Q = circle(O, C, P) n CA => PQR ~ ABC with orthocenter O!
    P = g.lerp(B, C, 0.38)
    d.add_point(P, "P")
    d.invoke_tool("Circumcircle", O, B, P)
    c_obp = g.circumcircle(O, B, P)
    R = max(g.line_circle_intersect(g.Line(A, B), c_obp), key=lambda pt: g.dist(pt, B))
    d.construct_intersection(
        g.lerp(A, B, 0.45),
        g.pick_safe_click_on_circle(c_obp, [O, B, P, R], bounds=BOUNDS),
    )
    d.label_point(R, "R")

    d.invoke_tool("Circumcircle", O, C, P)
    c_ocp = g.circumcircle(O, C, P)
    Q = max(g.line_circle_intersect(g.Line(C, A), c_ocp), key=lambda pt: g.dist(pt, C))
    d.construct_intersection(
        g.lerp(C, A, 0.45),
        g.pick_safe_click_on_circle(c_ocp, [O, C, P, Q], bounds=BOUNDS),
    )
    d.label_point(Q, "Q")
    for U, V in [(P, Q), (Q, R), (R, P)]:
        d.construct_segment(U, V); d.style(color="red", weight="thick")

    # Altitudes of PQR pass right through O!
    d.construct_perp(P, g.midpoint(Q, R)); d.style(color="green", weight="medium")
    d.construct_perp(Q, g.midpoint(R, P)); d.style(color="green", weight="medium")
    d.construct_perp(R, g.midpoint(P, Q)); d.style(color="green", weight="medium")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_rev_ex74.png")
    d.drag_vertex(P, [g.lerp(B, C, 0.56), g.lerp(B, C, 0.25), P], step_dur=0.6)
    d.finish_problem("sketches/ch03/rev_ex74_inscribed_similar_tri_orthocenter_is_O.gsp")


def build_rev_75(d: GSPDriver) -> None:
    """Ch. III Misc Ex. 75: Double chord through E of circles (BC) and (AEF) has its midpoint M on nine-point circle."""
    d.begin_problem("videos/ch03_rev_ex75_double_chord_midpoint_on_ninepoint.mp4")
    A, B, C = _tri(d, (880, 290), (540, 1020), (1460, 980))
    d.invoke_tool("Nine-Point Circle", A, B, C)
    Ap = g.midpoint(B, C); d.construct_midpoint(Ap, "A'")
    d.construct_circle(Ap, B); d.style(color="purple", weight="medium")
    c_bc = g.Circle(Ap, g.dist(Ap, B))

    # E, F = intersections of (BC) with CA, AB -> circle (AEF) has diameter AH!
    E = g.Line(C, A).project(B); F = g.Line(A, B).project(C)
    d.construct_intersection(g.lerp(C, A, 0.4), g.pick_safe_click_on_circle(c_bc, [B, C, E, F], bounds=BOUNDS))
    d.label_point(E, "E")
    d.construct_intersection(g.lerp(A, B, 0.4), g.pick_safe_click_on_circle(c_bc, [B, C, E, F], bounds=BOUNDS))
    d.label_point(F, "F")
    d.invoke_tool("Circumcircle", A, E, F)
    c_aef = g.circumcircle(A, E, F)

    # Variable line through E (via free point U) cuts (BC) at P and (AEF) at Q -> mid(P, Q) lies on nine-point circle!
    U = (1020, 480)
    d.add_point(U, "U")
    d.construct_line(E, U); d.style(color="green", weight="medium")
    l_eu = g.Line(E, U)
    P = max(g.line_circle_intersect(l_eu, c_bc), key=lambda pt: g.dist(pt, E))
    Q = max(g.line_circle_intersect(l_eu, c_aef), key=lambda pt: g.dist(pt, E))
    d.construct_intersection(g.pick_safe_click_on_line(l_eu, [E, U, P, Q], bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_bc, [B, C, E, F, P], bounds=BOUNDS))
    d.label_point(P, "P")
    d.construct_intersection(g.pick_safe_click_on_line(l_eu, [E, U, P, Q], bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_aef, [A, E, F, Q], bounds=BOUNDS))
    d.label_point(Q, "Q")
    d.construct_segment(P, Q); d.style(color="red", weight="thick")
    M = g.midpoint(P, Q); d.construct_midpoint(M, "M")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_rev_ex75.png")
    d.drag_vertex(U, [(920, 560), (1120, 420), U], step_dur=0.6)
    d.finish_problem("sketches/ch03/rev_ex75_double_chord_midpoint_on_ninepoint.gsp")


def build_rev_76(d: GSPDriver) -> None:
    """Ch. III Misc Ex. 76: Symmetrics Db, Dc of altitude foot D wrt CA, AB lie on orthic side EF."""
    d.begin_problem("videos/ch03_rev_ex76_symmetrics_of_foot_D_on_EF.mp4")
    A, B, C = _tri(d, (920, 310), (580, 1020), (1440, 980))
    d.invoke_tool("Orthocenter", A, B, C)
    D = g.Line(B, C).project(A); E = g.Line(C, A).project(B); F = g.Line(A, B).project(C)
    d.label_point(D, "D"); d.label_point(E, "E"); d.label_point(F, "F")
    d.construct_line(E, F); d.style(color="red", weight="thick")

    # Reflect D across CA -> Db and across AB -> Dc -> both sit DEAD ON line EF!
    d.select_objects(g.lerp(C, A, 0.25)); d.transform("mark_mirror")
    d.select_objects(D); d.transform("reflect")
    Db = g.sub(g.scale(g.Line(C, A).project(D), 2), D); d.label_point(Db, "Db")

    d.select_objects(g.lerp(A, B, 0.25)); d.transform("mark_mirror")
    d.select_objects(D); d.transform("reflect")
    Dc = g.sub(g.scale(g.Line(A, B).project(D), 2), D); d.label_point(Dc, "Dc")
    d.construct_segment(D, Db); d.style(color="green", pattern="dashed", weight="thin")
    d.construct_segment(D, Dc); d.style(color="green", pattern="dashed", weight="thin")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_rev_ex76.png")
    d.drag_vertex(A, [(1050, 300), (800, 350), A], step_dur=0.55)
    d.finish_problem("sketches/ch03/rev_ex76_symmetrics_of_foot_D_on_EF.gsp")


def build_rev_77(d: GSPDriver) -> None:
    """Ch. III Misc Ex. 77: Find two directions whose 3 pairs of parallels from A,B,C meet opposite sides in 6 concyclic pts."""
    d.begin_problem("videos/ch03_rev_ex77_two_directions_six_concyclic_traces.mp4")
    # Exact geometric construction: circle (Ic, sqrt(4*R*rc) = IcT*sqrt(2)) where IcT is tangent from Ic to (O, R)!
    # Use compact triangle on right so Ic and its circle (Ic, sqrt(4*R*rc)) fit cleanly on canvas!
    A, B, C = _tri(d, (1120, 620), (960, 860), (1320, 840))
    d.construct_line(B, C); d.style(color="sky", weight="hairline")
    d.construct_line(C, A); d.style(color="sky", weight="hairline")
    d.construct_line(A, B); d.style(color="sky", weight="hairline")

    d.invoke_tool("Circumcircle", A, B, C)
    O = g.circumcenter(A, B, C); d.label_point(O, "O")
    c_o = g.Circle(O, g.dist(O, A))
    d.invoke_tool("Incircle", A, B, C)
    I = g.incenter(A, B, C); d.label_point(I, "I")

    # Excenter Ic = intersection of internal bisector CI with external bisector of A (perp to AI at A)!
    d.construct_segment(A, I); d.style(color="sky", weight="hairline")
    d.construct_perp(A, g.midpoint(A, I)); d.style(color="sky", weight="hairline")
    l_aext = g.perp_line(A, g.Line(A, I))
    d.construct_line(C, I); d.style(color="sky", weight="hairline")
    Ic = g.line_line_intersect(g.Line(C, I), l_aext)
    d.construct_intersection(
        g.pick_safe_click_on_line(g.Line(C, I), [C, I, Ic], bounds=BOUNDS),
        g.pick_safe_click_on_line(l_aext, [A, Ic], bounds=BOUNDS),
        "Ic",
    )

    # Tangent IcT from Ic to circumcircle (O, R) -> length sqrt(2*R*rc)!
    d.construct_segment(O, Ic); d.style(color="sky", weight="hairline")
    M_oi = g.midpoint(O, Ic); d.construct_midpoint(M_oi)
    d.construct_circle(M_oi, O); d.style(color="sky", weight="hairline")
    c_moi = g.Circle(M_oi, g.dist(M_oi, O))
    ts = g.circle_circle_intersect(c_moi, c_o)
    T = min(ts, key=lambda pt: pt[1])
    d.construct_intersection(
        g.pick_safe_click_on_circle(c_moi, [O, Ic, ts[0], ts[1]], bounds=BOUNDS),
        g.pick_safe_click_on_circle(c_o, [A, B, C, ts[0], ts[1]], bounds=BOUNDS),
    )
    d.label_point(T, "T")

    # Isosceles right triangle on leg Ic-T -> hypotenuse Ic-Tp = IcT*sqrt(2) = sqrt(4*R*rc)!
    d.construct_segment(Ic, T); d.style(color="sky", weight="thin")
    d.construct_perp(T, g.midpoint(Ic, T)); d.style(color="sky", weight="hairline")
    l_tp = g.perp_line(T, g.Line(Ic, T))
    d.construct_circle(T, Ic); d.style(color="sky", weight="hairline")
    c_ti = g.Circle(T, g.dist(T, Ic))
    Tp = min(g.line_circle_intersect(l_tp, c_ti), key=lambda pt: pt[1])
    d.construct_intersection(
        g.pick_safe_click_on_line(l_tp, [T, Tp], bounds=BOUNDS),
        g.pick_safe_click_on_circle(c_ti, [Ic, Tp], bounds=BOUNDS),
    )
    d.label_point(Tp, "T'")

    # The 6-point circle (Ic, Ic-T') cuts BC, CA, AB in 6 points whose vertex rays form TWO parallel triples!
    d.construct_circle(Ic, Tp); d.style(color="red", weight="thick")
    c6 = g.Circle(Ic, g.dist(Ic, Tp))
    a12 = g.line_circle_intersect(g.Line(B, C), c6)
    b12 = g.line_circle_intersect(g.Line(C, A), c6)
    c12 = g.line_circle_intersect(g.Line(A, B), c6)
    for l_side, pts_pair, avoid_s, l1, l2 in [
        (g.Line(B, C), a12, [B, C], "A1", "A2"),
        (g.Line(C, A), b12, [C, A], "B1", "B2"),
        (g.Line(A, B), c12, [A, B], "C1", "C2"),
    ]:
        d.construct_intersection(
            g.pick_safe_click_on_line(l_side, avoid_s + list(pts_pair), bounds=BOUNDS),
            g.pick_safe_click_on_circle(c6, [Tp] + list(a12) + list(b12) + list(c12), bounds=BOUNDS),
        )
        d.label_point(pts_pair[0], l1); d.label_point(pts_pair[1], l2)

    # Pair each vertex with its two traces -> two families of 3 PARALLEL lines (green & orange)!
    # Match direction 1 by checking dot product of unit vectors from A->a12[0] with B->b12 and C->c12!
    uA0 = g.unit(g.sub(a12[0], A))
    B1 = max(b12, key=lambda pt: abs(uA0[0]*g.unit(g.sub(pt, B))[0] + uA0[1]*g.unit(g.sub(pt, B))[1]))
    B2 = b12[1] if B1 == b12[0] else b12[0]
    C1 = max(c12, key=lambda pt: abs(uA0[0]*g.unit(g.sub(pt, C))[0] + uA0[1]*g.unit(g.sub(pt, C))[1]))
    C2 = c12[1] if C1 == c12[0] else c12[0]
    for V, P1, P2 in [(A, a12[0], a12[1]), (B, B1, B2), (C, C1, C2)]:
        d.construct_segment(V, P1); d.style(color="green", weight="medium")
        d.construct_segment(V, P2); d.style(color="orange", weight="medium")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_rev_ex77.png")
    d.drag_vertex(A, [(1150, 600), (1090, 645), A], step_dur=0.55)
    d.finish_problem("sketches/ch03/rev_ex77_two_directions_six_concyclic_traces.gsp")


def build_rev_78(d: GSPDriver) -> None:
    """Ch. III Misc Ex. 78: Midpoint Ma of altitude AD, excircle touchpoint Xa on BC, and incenter I are collinear."""
    d.begin_problem("videos/ch03_rev_ex78_mid_altitude_excontact_I_collinear.mp4")
    A, B, C = _tri(d, (860, 290), (540, 1040), (1480, 990))
    d.invoke_tool("Incircle", A, B, C)
    I = g.incenter(A, B, C); d.label_point(I, "I")
    d.construct_perp(I, g.lerp(B, C, 0.25)); d.style(color="sky", weight="thin")
    X = g.Line(B, C).project(I)
    d.construct_intersection(g.midpoint(I, X), g.lerp(B, C, 0.25), "X")
    Ap = g.midpoint(B, C); d.construct_midpoint(Ap, "A'")
    Xa = r.reflect_point_across_point(d, X, Ap, label="Xa")

    # Altitude AD and its midpoint Ma
    d.construct_perp(A, g.lerp(B, C, 0.72)); d.style(color="green", weight="thin")
    D = g.Line(B, C).project(A)
    d.construct_intersection(g.midpoint(A, D), g.lerp(B, C, 0.72), "D")
    d.construct_segment(A, D); d.style(color="green", weight="medium")
    Ma = g.midpoint(A, D); d.construct_midpoint(Ma, "Ma")

    # Segment Ma-Xa passes DEAD THROUGH incenter I!
    d.construct_segment(Ma, Xa); d.style(color="red", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_rev_ex78.png")
    d.drag_vertex(A, [(1000, 280), (750, 340), A], step_dur=0.55)
    d.finish_problem("sketches/ch03/rev_ex78_mid_altitude_excontact_I_collinear.gsp")


def build_rev_79(d: GSPDriver) -> None:
    """Ch. III Misc Ex. 79: Line OI passes through orthocenter H' of contact triangle XYZ, with H'I : OI = r : R."""
    d.begin_problem("videos/ch03_rev_ex79_line_OI_orthocenter_contact_tri.mp4")
    A, B, C = _tri(d, (880, 290), (540, 1040), (1480, 980))
    d.invoke_tool("Circumcircle", A, B, C)
    O = g.circumcenter(A, B, C); d.label_point(O, "O")
    d.invoke_tool("Incircle", A, B, C)
    I = g.incenter(A, B, C); d.label_point(I, "I")

    # Contact triangle XYZ
    for (U, V), lbl in [((B, C), "X"), ((C, A), "Y"), ((A, B), "Z")]:
        d.construct_perp(I, g.lerp(U, V, 0.25)); d.style(color="sky", weight="hairline")
    X = g.Line(B, C).project(I); Y = g.Line(C, A).project(I); Z = g.Line(A, B).project(I)
    d.construct_intersection(g.midpoint(I, X), g.lerp(B, C, 0.25), "X")
    d.construct_intersection(g.midpoint(I, Y), g.lerp(C, A, 0.25), "Y")
    d.construct_intersection(g.midpoint(I, Z), g.lerp(A, B, 0.25), "Z")
    for U, V in [(X, Y), (Y, Z), (Z, X)]:
        d.construct_segment(U, V); d.style(color="green", weight="thick")

    # Orthocenter H' of contact triangle XYZ sits DEAD ON line OI!
    d.invoke_tool("Orthocenter", X, Y, Z)
    Hp = g.orthocenter(X, Y, Z); d.label_point(Hp, "H'")
    d.construct_line(O, I); d.style(color="red", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_rev_ex79.png")
    d.drag_vertex(A, [(1020, 280), (760, 340), A], step_dur=0.55)
    d.finish_problem("sketches/ch03/rev_ex79_line_OI_orthocenter_contact_tri.gsp")


def build_rev_80(d: GSPDriver) -> None:
    """Ch. III Misc Ex. 80: Symmetrics X', Y', Z' of incircle contacts across AI, BI, CI => A'X', B'Y', C'Z' concur."""
    d.begin_problem("videos/ch03_rev_ex80_reflected_contacts_midpoints_concur.mp4")
    A, B, C = _tri(d, (880, 290), (540, 1040), (1480, 990))
    d.invoke_tool("Incircle", A, B, C)
    I = g.incenter(A, B, C); d.label_point(I, "I")
    Ap = g.midpoint(B, C); d.construct_midpoint(Ap, "A'")
    Bp = g.midpoint(C, A); d.construct_midpoint(Bp, "B'")
    Cp = g.midpoint(A, B); d.construct_midpoint(Cp, "C'")

    # Contacts X, Y, Z
    for (U, V) in [(B, C), (C, A), (A, B)]:
        d.construct_perp(I, g.lerp(U, V, 0.25)); d.style(color="sky", weight="hairline")
    X = g.Line(B, C).project(I); Y = g.Line(C, A).project(I); Z = g.Line(A, B).project(I)
    d.construct_intersection(g.midpoint(I, X), g.lerp(B, C, 0.25), "X")
    d.construct_intersection(g.midpoint(I, Y), g.lerp(C, A, 0.25), "Y")
    d.construct_intersection(g.midpoint(I, Z), g.lerp(A, B, 0.25), "Z")

    # Reflect X across AI -> X', Y across BI -> Y', Z across CI -> Z'
    d.construct_segment(A, I); d.style(color="green", weight="thin")
    d.construct_segment(B, I); d.style(color="green", weight="thin")
    d.construct_segment(C, I); d.style(color="green", weight="thin")
    pts_p = []
    for V, Pt_c, lbl in [(A, X, "X'"), (B, Y, "Y'"), (C, Z, "Z'")]:
        d.select_objects(g.midpoint(V, I)); d.transform("mark_mirror")
        d.select_objects(Pt_c); d.transform("reflect")
        Pp = g.sub(g.scale(g.Line(V, I).project(Pt_c), 2), Pt_c)
        d.label_point(Pp, lbl)
        pts_p.append(Pp)
    Xp, Yp, Zp = pts_p

    # Lines A'X', B'Y', C'Z' concur at K!
    d.construct_line(Ap, Xp); d.style(color="red", weight="thick")
    d.construct_line(Bp, Yp); d.style(color="red", weight="thick")
    d.construct_line(Cp, Zp); d.style(color="red", weight="thick")
    K = g.line_line_intersect(g.Line(Ap, Xp), g.Line(Bp, Yp))
    d.construct_intersection(g.pick_safe_click_on_line(g.Line(Ap, Xp), [Ap, Xp, K], bounds=BOUNDS),
                             g.pick_safe_click_on_line(g.Line(Bp, Yp), [Bp, Yp, K], bounds=BOUNDS), "K")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_rev_ex80.png")
    d.drag_vertex(A, [(1020, 280), (760, 340), A], step_dur=0.55)
    d.finish_problem("sketches/ch03/rev_ex80_reflected_contacts_midpoints_concur.gsp")


def build_rev_81(d: GSPDriver) -> None:
    """Ch. III Misc Ex. 81: D on circumcircle => orthocenters U, V of ABD, ACD satisfy UV equal & parallel to BC."""
    d.begin_problem("videos/ch03_rev_ex81_orthocenters_ABD_ACD_UV_parallel_BC.mp4")
    A, B, C = _tri(d, (880, 330), (580, 960), (1420, 930))
    d.invoke_tool("Circumcircle", A, B, C)
    O = g.circumcenter(A, B, C); d.label_point(O, "O")
    c_o = g.Circle(O, g.dist(O, A))

    D = g.circle_point_at_angle(O, c_o.radius, 76)
    d.add_point(D, "D")
    d.construct_segment(A, D); d.style(color="green", weight="medium")
    d.construct_segment(B, D); d.style(color="sky", weight="thin")
    d.construct_segment(C, D); d.style(color="sky", weight="thin")

    d.invoke_tool("Orthocenter", A, B, D); U = g.orthocenter(A, B, D); d.label_point(U, "U")
    d.invoke_tool("Orthocenter", A, C, D); V = g.orthocenter(A, C, D); d.label_point(V, "V")
    d.construct_segment(U, V); d.style(color="red", weight="thick")
    d.construct_segment(B, U); d.style(color="orange", pattern="dashed", weight="thin")
    d.construct_segment(C, V); d.style(color="orange", pattern="dashed", weight="thin")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_rev_ex81.png")
    D1 = g.circle_point_at_angle(O, c_o.radius, 52)
    D2 = g.circle_point_at_angle(O, c_o.radius, 112)
    d.drag_vertex(D, [D1, D2, D], step_dur=0.6)
    d.finish_problem("sketches/ch03/rev_ex81_orthocenters_ABD_ACD_UV_parallel_BC.gsp")


def build_rev_82(d: GSPDriver) -> None:
    """Ch. III Misc Ex. 82: Internal bisectors BI, CI meet Nagel line AXa in L, M => AL : AM = AB : AC."""
    d.begin_problem("videos/ch03_rev_ex82_bisectors_meet_Nagel_line_ratio.mp4")
    A, B, C = _tri(d, (840, 290), (540, 1040), (1500, 990))
    d.invoke_tool("Incircle", A, B, C)
    I = g.incenter(A, B, C); d.label_point(I, "I")
    d.construct_perp(I, g.lerp(B, C, 0.25)); d.style(color="sky", weight="thin")
    X = g.Line(B, C).project(I)
    d.construct_intersection(g.midpoint(I, X), g.lerp(B, C, 0.25), "X")
    Ap = g.midpoint(B, C); d.construct_midpoint(Ap, "A'")
    Xa = r.reflect_point_across_point(d, X, Ap, label="Xa")

    d.construct_segment(A, Xa); d.style(color="red", weight="thick")
    d.construct_line(B, I); d.style(color="green", weight="medium")
    d.construct_line(C, I); d.style(color="green", weight="medium")
    L = g.line_line_intersect(g.Line(B, I), g.Line(A, Xa))
    M = g.line_line_intersect(g.Line(C, I), g.Line(A, Xa))
    d.construct_intersection(g.midpoint(B, L), g.lerp(A, Xa, 0.35), "L")
    d.construct_intersection(g.midpoint(C, M), g.lerp(A, Xa, 0.65), "M")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_rev_ex82.png")
    d.drag_vertex(A, [(980, 280), (740, 340), A], step_dur=0.55)
    d.finish_problem("sketches/ch03/rev_ex82_bisectors_meet_Nagel_line_ratio.gsp")


def build_rev_83(d: GSPDriver) -> None:
    """Ch. III Misc Ex. 83: Construct triangle given length ta of bisector AU and the directions of all three bisectors."""
    d.begin_problem("videos/ch03_rev_ex83_given_ta_and_three_bisector_dirs.mp4")
    # Given ta at top-left and three concurrent direction lines la, lb, lc at I0!
    t1, t2 = (140, 180), (620, 180)   # ta = 480
    d.add_point(t1, "t1"); d.add_point(t2, "t2"); d.construct_segment(t1, t2); d.style(color="green", weight="medium")

    # Three bisector directions meeting at I0 (angles chosen to match an acute triangle!)
    I0 = (1020, 740)
    Da = (980, 420)    # direction of AI
    Db = (660, 940)    # direction of BI
    Dc = (1380, 910)   # direction of CI
    d.add_point(I0, "I0"); d.add_point(Da, "Da"); d.add_point(Db, "Db"); d.add_point(Dc, "Dc")
    d.construct_line(I0, Da); d.style(color="orange", weight="thin")
    d.construct_line(I0, Db); d.style(color="orange", weight="thin")
    d.construct_line(I0, Dc); d.style(color="orange", weight="thin")
    la, lb, lc = g.Line(I0, Da), g.Line(I0, Db), g.Line(I0, Dc)

    # Pick A0 = Da -> perp to la at A0 is side Ib0-Ic0 of excentral triangle -> meets lb, lc at Ib0, Ic0!
    A0 = Da
    d.construct_perp(A0, g.midpoint(I0, A0)); d.style(color="sky", weight="thin")
    l_ext_a = g.perp_line(A0, la)
    Ib0 = g.line_line_intersect(l_ext_a, lb)
    Ic0 = g.line_line_intersect(l_ext_a, lc)
    d.construct_intersection(g.pick_safe_click_on_line(l_ext_a, [A0, Ib0], bounds=BOUNDS),
                             g.pick_safe_click_on_line(lb, [I0, Db, Ib0], bounds=BOUNDS), "Ib0")
    d.construct_intersection(g.pick_safe_click_on_line(l_ext_a, [A0, Ic0], bounds=BOUNDS),
                             g.pick_safe_click_on_line(lc, [I0, Dc, Ic0], bounds=BOUNDS), "Ic0")

    # Perps to lb at Ib0 and lc at Ic0 are external bisectors -> meet at Ia0!
    d.construct_perp(Ib0, g.midpoint(I0, Db)); d.style(color="sky", weight="thin")
    d.construct_perp(Ic0, g.midpoint(I0, Dc)); d.style(color="sky", weight="thin")
    l_ext_b = g.perp_line(Ib0, lb); l_ext_c = g.perp_line(Ic0, lc)
    # Feet B0 = lb n l_ext_b? No: B0 = lb n (line Ic0-Ia0), C0 = lc n (line Ib0-Ia0)!
    #Wait: Ib0-Ia0 IS l_ext_c (perp to lc at Ic0? NO! Perp to lb at Ib0 is Ia0-Ic0, perp to lc at Ic0 is Ia0-Ib0!)
    # Check: I0 is orthocenter of Ia0 Ib0 Ic0, so A0 = foot of Ia0 on Ib0Ic0, B0 = foot of Ib0 on Ic0Ia0 (= lb n l_ext_c!),
    # C0 = foot of Ic0 on Ia0Ib0 (= lc n l_ext_b!)! Wait: Ib0-I0 is perp to Ic0-Ia0, so perp to lb at Ib0 IS Ic0-Ia0?
    # NO!! Perp to lb at Ib0 passes through Ib0, so it is the line through Ib0 perp to Ib0-I0, which is line Ib0-Ia0?
    # Wait: in excentral triangle Ia Ib Ic, the side Ia-Ib is PERPENDICULAR to C-I (line lc!), and passes through C!
    # The line through Ib0 perpendicular to lb (= B-I) is tangent/parallel to Ia-Ic? No: Ib0-I0 IS altitude from Ib0 to Ic0-Ia0!
    # So the side Ic0-Ia0 is PERPENDICULAR to lb AND passes through Ic0!! (Not Ib0!)
    # WHOA THANK GOODNESS I CHECKED THAT!!
    # Side Ib0-Ic0: perp to la at A0 (passes through A0, meets lb at Ib0 and lc at Ic0) -> DONE!
    # Side Ic0-Ia0: perp to lb THROUGH Ic0!!
    # Side Ia0-Ib0: perp to lc THROUGH Ib0!!
    # Then B0 = lb n (Ic0-Ia0), C0 = lc n (Ia0-Ib0)!!
    d.construct_perp(Ic0, g.midpoint(I0, Db)); d.style(color="sky", weight="thin")
    d.construct_perp(Ib0, g.midpoint(I0, Dc)); d.style(color="sky", weight="thin")
    l_ic_ia = g.perp_line(Ic0, lb)
    l_ib_ia = g.perp_line(Ib0, lc)
    B0 = g.line_line_intersect(lb, l_ic_ia)
    C0 = g.line_line_intersect(lc, l_ib_ia)
    d.construct_intersection(g.pick_safe_click_on_line(lb, [I0, Db, Ib0, B0], bounds=BOUNDS),
                             g.pick_safe_click_on_line(l_ic_ia, [Ic0, B0], bounds=BOUNDS), "B0")
    d.construct_intersection(g.pick_safe_click_on_line(lc, [I0, Dc, Ic0, C0], bounds=BOUNDS),
                             g.pick_safe_click_on_line(l_ib_ia, [Ib0, C0], bounds=BOUNDS), "C0")
    d.construct_line(A0, B0); d.style(color="sky", weight="thin")
    d.construct_line(A0, C0); d.style(color="sky", weight="thin")
    d.construct_segment(B0, C0); d.style(color="sky", weight="thin")

    # Homothety from A = A0 scaling bisector A0-U0 to length ta!
    U = r.lay_off_on_ray(d, A0, I0, g.midpoint(t1, t2), g.dist(t1, t2),
                         label="U", hide_ray=True, hide_dir_pt=False, ray_already_exists=True)
    d.construct_parallel(U, g.midpoint(B0, C0)); d.style(color="sky", weight="thin")
    l_bc = g.parallel_line(U, g.Line(B0, C0))
    B = g.line_line_intersect(l_bc, g.Line(A0, B0))
    C = g.line_line_intersect(l_bc, g.Line(A0, C0))
    d.construct_intersection(g.pick_safe_click_on_line(l_bc, [U, B], bounds=BOUNDS),
                             g.pick_safe_click_on_line(g.Line(A0, B0), [A0, B0, B], bounds=BOUNDS), "B")
    d.construct_intersection(g.pick_safe_click_on_line(l_bc, [U, B, C], bounds=BOUNDS),
                             g.pick_safe_click_on_line(g.Line(A0, C0), [A0, C0, C], bounds=BOUNDS), "C")
    A = A0
    for X, Y in [(A, B), (B, C), (C, A)]:
        d.construct_segment(X, Y); d.style(color="blue", weight="thick")
    d.construct_segment(A, U); d.style(color="green", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_rev_ex83.png")
    d.drag_vertex(t2, [(670, 180), (560, 180), t2], step_dur=0.55)
    d.finish_problem("sketches/ch03/rev_ex83_given_ta_and_three_bisector_dirs.gsp")


def build_rev_84(d: GSPDriver) -> None:
    """Ch. III Misc Ex. 84: Product of distances from incenter to vertices IA*IB*IC = 4*R*r^2."""
    d.begin_problem("videos/ch03_rev_ex84_product_IA_IB_IC_equals_4Rr2.mp4")
    A, B, C = _tri(d, (900, 300), (540, 1020), (1460, 980))
    d.invoke_tool("Circumcircle", A, B, C)
    O = g.circumcenter(A, B, C); d.label_point(O, "O")
    d.invoke_tool("Incircle", A, B, C)
    I = g.incenter(A, B, C); d.label_point(I, "I")
    for V in [A, B, C]:
        d.construct_segment(I, V); d.style(color="red", weight="thick")
    # Show arc midpoint M of BC (circle(M, MB) through I illustrates IB*IC = 2R*r_a_proj -> IA*IB*IC = 4Rr^2!)
    c_o = g.Circle(O, g.dist(O, A))
    M = max(g.line_circle_intersect(g.Line(A, I), c_o), key=lambda pt: g.dist(pt, A))
    d.construct_line(A, I); d.style(color="green", weight="thin")
    d.construct_intersection(g.pick_safe_click_on_line(g.Line(A, I), [A, I, M], bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_o, [A, B, C, M], bounds=BOUNDS))
    d.label_point(M, "M")
    d.construct_circle(M, B); d.style(color="orange", pattern="dashed", weight="thin")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_rev_ex84.png")
    d.drag_vertex(A, [(1040, 290), (780, 340), A], step_dur=0.55)
    d.finish_problem("sketches/ch03/rev_ex84_product_IA_IB_IC_equals_4Rr2.gsp")


def build_rev_85(d: GSPDriver) -> None:
    """Ch. III Misc Ex. 85: Inverses U, V, W of A, B, C wrt circles (A',B),(B',C),(C',A) lie on circle with diameter GH."""
    d.begin_problem("videos/ch03_rev_ex85_median_inverses_UVW_circle_diameter_GH.mp4")
    A, B, C = _tri(d, (880, 310), (540, 1020), (1460, 970))
    Ap = g.midpoint(B, C); d.construct_midpoint(Ap, "A'")
    Bp = g.midpoint(C, A); d.construct_midpoint(Bp, "B'")
    Cp = g.midpoint(A, B); d.construct_midpoint(Cp, "C'")

    # Use our Custom Tool "Inverse Point" (Givens: center, circle_pt, external_pt)!
    d.invoke_tool("Inverse Point", Ap, B, A); U = g.invert_point(A, g.Circle(Ap, g.dist(Ap, B))); d.label_point(U, "U")
    d.invoke_tool("Inverse Point", Bp, C, B); V = g.invert_point(B, g.Circle(Bp, g.dist(Bp, C))); d.label_point(V, "V")
    d.invoke_tool("Inverse Point", Cp, A, C); W = g.invert_point(C, g.Circle(Cp, g.dist(Cp, A))); d.label_point(W, "W")
    for X, Y in [(U, V), (V, W), (W, U)]:
        d.construct_segment(X, Y); d.style(color="green", weight="thick")

    # Orthocenter H and centroid G -> circle on diameter GH passes RIGHT THROUGH U, V, W!
    d.invoke_tool("Orthocenter", A, B, C)
    H = g.orthocenter(A, B, C); d.label_point(H, "H")
    G = _centroid(d, A, B, C, "G", sides_exist=True)
    d.construct_segment(G, H); d.style(color="purple", weight="thick")
    Mgh = g.midpoint(G, H); d.construct_midpoint(Mgh, "M")
    d.construct_circle(Mgh, G); d.style(color="red", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_rev_ex85.png")
    d.drag_vertex(A, [(1020, 300), (770, 360), A], step_dur=0.55)
    d.finish_problem("sketches/ch03/rev_ex85_median_inverses_UVW_circle_diameter_GH.gsp")


def build_rev_86(d: GSPDriver) -> None:
    """Ch. III Misc Ex. 86: Parallel to median AA' meets BC,CA,AB in H0,N,D => symmetrics of H0 wrt mid(NC), mid(BD) are symmetric wrt A."""
    d.begin_problem("videos/ch03_rev_ex86_parallel_median_symmetrics_wrt_A.mp4")
    A, B, C = _tri(d, (960, 440), (660, 1000), (1380, 970))
    Ap = g.midpoint(B, C); d.construct_midpoint(Ap, "A'")
    d.construct_segment(A, Ap); d.style(color="green", weight="medium")

    # Parallel to AA' through free point H0 on BC meeting CA in N and AB in D!
    H0 = g.lerp(B, C, 0.34)
    d.add_point(H0, "H0")
    d.construct_parallel(H0, g.midpoint(A, Ap)); d.style(color="orange", weight="medium")
    l_par = g.parallel_line(H0, g.Line(A, Ap))
    d.construct_line(C, A); d.style(color="sky", weight="hairline")
    d.construct_line(A, B); d.style(color="sky", weight="hairline")
    N = g.line_line_intersect(l_par, g.Line(C, A))
    D = g.line_line_intersect(l_par, g.Line(A, B))
    d.construct_intersection(g.pick_safe_click_on_line(l_par, [H0, N, D], bounds=BOUNDS),
                             g.pick_safe_click_on_line(g.Line(C, A), [C, A, N], bounds=BOUNDS), "N")
    d.construct_intersection(g.pick_safe_click_on_line(l_par, [H0, N, D], bounds=BOUNDS),
                             g.pick_safe_click_on_line(g.Line(A, B), [A, B, D], bounds=BOUNDS), "D")

    d.construct_segment(N, C); d.style(color="sky", weight="hairline")
    d.construct_segment(B, D); d.style(color="sky", weight="hairline")
    M1 = g.midpoint(N, C); d.construct_midpoint(M1, "M1")
    M2 = g.midpoint(B, D); d.construct_midpoint(M2, "M2")
    P1 = r.reflect_point_across_point(d, H0, M1, label="P1")
    P2 = r.reflect_point_across_point(d, H0, M2, label="P2")
    # Segment P1-P2 passes right through A with A = mid(P1, P2)!
    d.construct_segment(P1, P2); d.style(color="red", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_rev_ex86.png")
    d.drag_vertex(H0, [g.lerp(B, C, 0.25), g.lerp(B, C, 0.44), H0], step_dur=0.55)
    d.finish_problem("sketches/ch03/rev_ex86_parallel_median_symmetrics_wrt_A.gsp")


def build_rev_87(d: GSPDriver) -> None:
    """Ch. III Misc Ex. 87: Isotomic transversal circumcircles (AP1Q1) & (AP2Q2): O1O2 passes through mid(A,O) & K lies on circle(AO)."""
    d.begin_problem("videos/ch03_rev_ex87_isotomic_circumcircles_fixed_pt_circle.mp4")
    A, B, C = _tri(d, (920, 290), (520, 1050), (1480, 990))
    d.invoke_tool("Circumcircle", A, B, C)
    O = g.circumcenter(A, B, C); d.label_point(O, "O")
    d.construct_segment(A, O); d.style(color="sky", weight="thin")
    Mao = g.midpoint(A, O); d.construct_midpoint(Mao, "Mao")
    # Fixed circle on diameter AO (center Mao)!
    d.construct_circle(Mao, A); d.style(color="red", weight="thick")

    # Side midpoints C' of AB, B' of AC -> free P1 on AB, Q1 on AC -> isotomics P2, Q2!
    Cp = g.midpoint(A, B); d.construct_midpoint(Cp, "C'")
    Bp = g.midpoint(C, A); d.construct_midpoint(Bp, "B'")
    P1 = g.lerp(A, B, 0.32); Q1 = g.lerp(A, C, 0.64)
    d.add_point(P1, "P1"); d.add_point(Q1, "Q1")
    P2 = r.reflect_point_across_point(d, P1, Cp, label="P2")
    Q2 = r.reflect_point_across_point(d, Q1, Bp, label="Q2")
    d.construct_segment(P1, Q1); d.style(color="green", weight="medium")
    d.construct_segment(P2, Q2); d.style(color="orange", weight="medium")

    d.invoke_tool("Circumcircle", A, P1, Q1); O1 = g.circumcenter(A, P1, Q1); d.label_point(O1, "O1")
    d.invoke_tool("Circumcircle", A, P2, Q2); O2 = g.circumcenter(A, P2, Q2); d.label_point(O2, "O2")
    c1 = g.circumcircle(A, P1, Q1); c2 = g.circumcircle(A, P2, Q2)
    # Line O1-O2 passes right through fixed midpoint Mao!
    d.construct_segment(O1, O2); d.style(color="purple", weight="thick")
    # Second intersection K of (AP1Q1) and (AP2Q2) glides along fixed red circle (Mao, A)!
    K = max(g.circle_circle_intersect(c1, c2), key=lambda pt: g.dist(pt, A))
    d.construct_intersection(
        g.pick_safe_click_on_circle(c1, [A, P1, Q1, K], bounds=BOUNDS),
        g.pick_safe_click_on_circle(c2, [A, P2, Q2, K], bounds=BOUNDS),
    )
    d.label_point(K, "K")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_rev_ex87.png")
    d.drag_vertex(P1, [g.lerp(A, B, 0.22), g.lerp(A, B, 0.44), P1], step_dur=0.6)
    d.finish_problem("sketches/ch03/rev_ex87_isotomic_circumcircles_fixed_pt_circle.gsp")


def build_rev_88(d: GSPDriver) -> None:
    """Ch. III Misc Ex. 88: Cevians AX, BY, CZ to incircle contacts meet (I) again in X', Y', Z': AX*XX'*a = 4rS."""
    d.begin_problem("videos/ch03_rev_ex88_gergonne_cevians_chords_4rS.mp4")
    A, B, C = _tri(d, (900, 290), (540, 1040), (1480, 990))
    d.invoke_tool("Incircle", A, B, C)
    c_in = g.incircle(A, B, C); I = c_in.center; d.label_point(I, "I")

    for U, V in [(B, C), (C, A), (A, B)]:
        d.construct_perp(I, g.lerp(U, V, 0.25)); d.style(color="sky", weight="hairline")
    X = g.Line(B, C).project(I); Y = g.Line(C, A).project(I); Z = g.Line(A, B).project(I)
    d.construct_intersection(g.midpoint(I, X), g.lerp(B, C, 0.25), "X")
    d.construct_intersection(g.midpoint(I, Y), g.lerp(C, A, 0.25), "Y")
    d.construct_intersection(g.midpoint(I, Z), g.lerp(A, B, 0.25), "Z")

    for V, Pt_c, lbl in [(A, X, "X'"), (B, Y, "Y'"), (C, Z, "Z'")]:
        d.construct_segment(V, Pt_c); d.style(color="green", weight="medium")
        Pp = max(g.line_circle_intersect(g.Line(V, Pt_c), c_in), key=lambda pt: g.dist(pt, Pt_c))
        d.construct_intersection(
            g.lerp(V, Pp, 0.5),
            g.pick_safe_click_on_circle(c_in, [X, Y, Z, Pp], bounds=BOUNDS),
        )
        d.label_point(Pp, lbl)
        d.construct_segment(Pt_c, Pp); d.style(color="red", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_rev_ex88.png")
    d.drag_vertex(A, [(1040, 280), (780, 340), A], step_dur=0.55)
    d.finish_problem("sketches/ch03/rev_ex88_gergonne_cevians_chords_4rS.gsp")


def build_rev_89(d: GSPDriver) -> None:
    """Ch. III Misc Ex. 89: Perps DP, DQ from foot D to AB, AC meet perps BP, CQ to BC in P, Q => PQ passes through H."""
    d.begin_problem("videos/ch03_rev_ex89_perps_from_D_and_BC_line_PQ_through_H.mp4")
    A, B, C = _tri(d, (880, 310), (580, 1020), (1440, 980))
    d.invoke_tool("Orthocenter", A, B, C)
    H = g.orthocenter(A, B, C); d.label_point(H, "H")
    D = g.Line(B, C).project(A); d.label_point(D, "D")

    # Perps DP to AB, DQ to AC, and perps to BC at B, C
    d.construct_perp(D, g.lerp(A, B, 0.35)); d.style(color="green", weight="medium")
    d.construct_perp(D, g.lerp(A, C, 0.35)); d.style(color="green", weight="medium")
    d.construct_perp(B, g.lerp(B, C, 0.25)); d.style(color="orange", weight="medium")
    d.construct_perp(C, g.lerp(B, C, 0.75)); d.style(color="orange", weight="medium")
    l_dp = g.perp_line(D, g.Line(A, B)); l_dq = g.perp_line(D, g.Line(A, C))
    l_bp = g.perp_line(B, g.Line(B, C)); l_cq = g.perp_line(C, g.Line(B, C))
    P = g.line_line_intersect(l_dp, l_bp)
    Q = g.line_line_intersect(l_dq, l_cq)
    d.construct_intersection(g.midpoint(D, P), g.midpoint(B, P), "P")
    d.construct_intersection(g.midpoint(D, Q), g.midpoint(C, Q), "Q")
    # Line PQ passes DEAD THROUGH orthocenter H!
    d.construct_segment(P, Q); d.style(color="red", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_rev_ex89.png")
    d.drag_vertex(A, [(1020, 300), (770, 350), A], step_dur=0.55)
    d.finish_problem("sketches/ch03/rev_ex89_perps_from_D_and_BC_line_PQ_through_H.gsp")


def build_rev_90(d: GSPDriver) -> None:
    """Ch. III Misc Ex. 90: Symmetrics through A, B, C of anticomplementary sides wrt given direction concur on circumcircle."""
    d.begin_problem("videos/ch03_rev_ex90_reflected_anticomplementary_sides_concur_circumcircle.mp4")
    A, B, C = _tri(d, (960, 620), (740, 920), (1260, 900))
    d.invoke_tool("Circumcircle", A, B, C)
    O = g.circumcenter(A, B, C); d.label_point(O, "O")

    # Given direction line d_dir (defined by U1-U2 at top-left)
    U1, U2 = (160, 240), (480, 320)
    d.add_point(U1, "U1"); d.add_point(U2, "U2")
    d.construct_segment(U1, U2); d.style(color="orange", weight="thick")
    l_dir = g.Line(U1, U2)

    # For each vertex V and opposite side (S1, S2):
    # Parallel to (S1, S2) through V reflected across parallel to l_dir through V!
    refl_lines = []
    for V, S1, S2 in [(A, B, C), (B, C, A), (C, A, B)]:
        d.construct_parallel(V, g.midpoint(U1, U2)); d.style(color="sky", weight="hairline")
        l_m = g.parallel_line(V, l_dir)
        # Pick point W = V + (S2 - S1)/4 on parallel to S1S2 through V, reflect across l_m!
        # Even cleaner: reflect S1 across l_m -> S1', reflect S2 across l_m -> S2', draw parallel to S1'S2' through V!
        d.select_objects(g.pick_safe_click_on_line(l_m, [V], bounds=BOUNDS))
        d.transform("mark_mirror")
        d.select_objects(S1, S2)
        d.transform("reflect")
        S1p = g.sub(g.scale(l_m.project(S1), 2), S1)
        S2p = g.sub(g.scale(l_m.project(S2), 2), S2)
        d.construct_segment(S1p, S2p); d.style(color="sky", weight="hairline")
        d.construct_parallel(V, g.midpoint(S1p, S2p)); d.style(color="red", weight="thick")
        refl_lines.append(g.parallel_line(V, g.Line(S1p, S2p)))

    K = g.line_line_intersect(refl_lines[0], refl_lines[1])
    d.construct_intersection(
        g.pick_safe_click_on_line(refl_lines[0], [A, K], bounds=BOUNDS),
        g.pick_safe_click_on_line(refl_lines[1], [B, K], bounds=BOUNDS),
        "K",
    )

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_rev_ex90.png")
    d.drag_vertex(U2, [(460, 400), (490, 220), U2], step_dur=0.55)
    d.finish_problem("sketches/ch03/rev_ex90_reflected_anticomplementary_sides_concur_circumcircle.gsp")


def build_rev_91(d: GSPDriver) -> None:
    """Ch. III Misc Ex. 91: Produce altitudes beyond D,E,F by AH,BH,CH to P,Q,R => parallels form A1B1C1 with centroid H & circumcenter O."""
    d.begin_problem("videos/ch03_rev_ex91_produced_altitudes_homothetic_tri_H_O.mp4")
    # Compact inner triangle so A1B1C1 (3x scale around O!) fits cleanly on canvas!
    A, B, C = _tri(d, (970, 580), (830, 860), (1190, 845))
    d.invoke_tool("Circumcircle", A, B, C)
    O = g.circumcenter(A, B, C); d.label_point(O, "O")
    d.invoke_tool("Orthocenter", A, B, C)
    H = g.orthocenter(A, B, C); d.label_point(H, "H")
    D = g.Line(B, C).project(A); E = g.Line(C, A).project(B); F = g.Line(A, B).project(C)

    # Lay off AH beyond D along A->D -> P (and similarly Q, R)
    d.construct_segment(A, H); d.style(color="sky", weight="hairline")
    d.construct_segment(B, H); d.style(color="sky", weight="hairline")
    d.construct_segment(C, H); d.style(color="sky", weight="hairline")
    P = r.lay_off_on_ray(d, D, g.sub(g.scale(D, 2), A), g.midpoint(A, H), g.dist(A, H),
                         label="P", hide_ray=True, hide_dir_pt=False, ray_already_exists=False)
    Q = r.lay_off_on_ray(d, E, g.sub(g.scale(E, 2), B), g.midpoint(B, H), g.dist(B, H),
                         label="Q", hide_ray=True, hide_dir_pt=False, ray_already_exists=False)
    R = r.lay_off_on_ray(d, F, g.sub(g.scale(F, 2), C), g.midpoint(C, H), g.dist(C, H),
                         label="R", hide_ray=True, hide_dir_pt=False, ray_already_exists=False)

    d.construct_parallel(P, g.lerp(B, C, 0.25)); d.style(color="green", weight="thin")
    d.construct_parallel(Q, g.lerp(C, A, 0.25)); d.style(color="green", weight="thin")
    d.construct_parallel(R, g.lerp(A, B, 0.25)); d.style(color="green", weight="thin")
    lp = g.parallel_line(P, g.Line(B, C))
    lq = g.parallel_line(Q, g.Line(C, A))
    lr = g.parallel_line(R, g.Line(A, B))
    A1 = g.line_line_intersect(lq, lr)
    B1 = g.line_line_intersect(lr, lp)
    C1 = g.line_line_intersect(lp, lq)
    d.construct_intersection(g.pick_safe_click_on_line(lq, [Q, A1], bounds=BOUNDS),
                             g.pick_safe_click_on_line(lr, [R, A1], bounds=BOUNDS), "A1")
    d.construct_intersection(g.pick_safe_click_on_line(lr, [R, B1], bounds=BOUNDS),
                             g.pick_safe_click_on_line(lp, [P, B1], bounds=BOUNDS), "B1")
    d.construct_intersection(g.pick_safe_click_on_line(lp, [P, C1], bounds=BOUNDS),
                             g.pick_safe_click_on_line(lq, [Q, C1], bounds=BOUNDS), "C1")
    for X, Y in [(A1, B1), (B1, C1), (C1, A1)]:
        d.construct_segment(X, Y); d.style(color="red", weight="thick")
    # Common circumcenter O is homothetic center (A-O-A1, B-O-B1, C-O-C1)!
    d.construct_circle(O, A1); d.style(color="purple", pattern="dashed", weight="thin")
    d.construct_segment(A, A1); d.style(color="orange", pattern="dashed", weight="thin")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_rev_ex91.png")
    d.drag_vertex(A, [(1010, 565), (930, 600), A], step_dur=0.55)
    d.finish_problem("sketches/ch03/rev_ex91_produced_altitudes_homothetic_tri_H_O.gsp")


def build_rev_92(d: GSPDriver) -> None:
    """Ch. III Misc Ex. 92: P, P' symm wrt mediator of BC; perp(P,BC) meets BC in P1 & OP' in P''; M=mid(HP) => 2MP1=AP'', symm(P1,mid(OM)) on AP'."""
    d.begin_problem("videos/ch03_rev_ex92_symmetric_pts_mediator_BC_H_O.mp4")
    A, B, C = _tri(d, (880, 320), (540, 1020), (1460, 990))
    d.invoke_tool("Circumcircle", A, B, C)
    O = g.circumcenter(A, B, C); d.label_point(O, "O")
    d.invoke_tool("Orthocenter", A, B, C)
    H = g.orthocenter(A, B, C); d.label_point(H, "H")
    d.invoke_tool("Perp Bisector", B, C)
    l_med = g.perp_bisector(B, C)

    # Free point P, symmetric P' across mediator of BC
    P = (760, 580)
    d.add_point(P, "P")
    d.select_objects(g.pick_safe_click_on_line(l_med, [O, g.midpoint(B, C)], bounds=BOUNDS))
    d.transform("mark_mirror")
    d.select_objects(P); d.transform("reflect")
    Pp = g.sub(g.scale(l_med.project(P), 2), P); d.label_point(Pp, "P'")

    # Perp from P to BC meets BC in P1 and line OP' in P''
    d.construct_perp(P, g.lerp(B, C, 0.25)); d.style(color="green", weight="thin")
    l_pp1 = g.perp_line(P, g.Line(B, C))
    P1 = g.Line(B, C).project(P)
    d.construct_intersection(g.midpoint(P, P1), g.lerp(B, C, 0.25), "P1")
    d.construct_line(O, Pp); d.style(color="orange", weight="thin")
    Ppp = g.line_line_intersect(l_pp1, g.Line(O, Pp))
    d.construct_intersection(g.pick_safe_click_on_line(l_pp1, [P, P1, Ppp], bounds=BOUNDS),
                             g.pick_safe_click_on_line(g.Line(O, Pp), [O, Pp, Ppp], bounds=BOUNDS), "P''")

    # M = mid(H, P), Mom = mid(O, M), P2 = reflect(P1, Mom) lies DEAD ON AP'!
    d.construct_segment(H, P); d.style(color="sky", weight="thin")
    M = g.midpoint(H, P); d.construct_midpoint(M, "M")
    d.construct_segment(M, P1); d.style(color="purple", weight="thick")
    d.construct_segment(A, Ppp); d.style(color="purple", weight="thick")
    d.construct_segment(O, M); d.style(color="sky", weight="thin")
    Mom = g.midpoint(O, M); d.construct_midpoint(Mom, "Mom")
    P2 = r.reflect_point_across_point(d, P1, Mom, label="P2")
    d.construct_line(A, Pp); d.style(color="red", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_rev_ex92.png")
    d.drag_vertex(P, [(820, 520), (700, 650), P], step_dur=0.55)
    d.finish_problem("sketches/ch03/rev_ex92_symmetric_pts_mediator_BC_H_O.gsp")


def build_rev_93(d: GSPDriver) -> None:
    """Ch. III Misc Ex. 93: Parallelogram ABCD, produce AB to E (BE=AD), perp(E, AB) meets perp(C, BD) in F => AF bisects <A."""
    d.begin_problem("videos/ch03_rev_ex93_parallelogram_AF_bisects_angleA.mp4")
    # Dynamic parallelogram ABCD from free A, B, D!
    A, B, D = (460, 980), (960, 980), (660, 540)
    d.add_point(A, "A"); d.add_point(B, "B"); d.add_point(D, "D")
    d.construct_segment(A, B); d.style(color="blue", weight="thick")
    d.construct_segment(A, D); d.style(color="blue", weight="thick")
    d.construct_parallel(D, g.midpoint(A, B)); d.style(color="sky", weight="thin")
    d.construct_parallel(B, g.midpoint(A, D)); d.style(color="sky", weight="thin")
    C = g.add(B, g.sub(D, A))
    d.construct_intersection(g.midpoint(D, C), g.midpoint(B, C), "C")
    d.construct_segment(B, C); d.style(color="blue", weight="thick")
    d.construct_segment(C, D); d.style(color="blue", weight="thick")
    d.construct_segment(B, D); d.style(color="orange", weight="medium")

    # Produce AB to E with BE = AD!
    E = r.lay_off_on_ray(d, B, g.add(B, g.sub(B, A)), g.midpoint(A, D), g.dist(A, D),
                         label="E", hide_ray=False, hide_dir_pt=False, ray_already_exists=False)
    # Perp to ABE at E meets perp from C to BD in F!
    d.construct_perp(E, g.midpoint(A, B)); d.style(color="green", weight="medium")
    d.construct_perp(C, g.midpoint(B, D)); d.style(color="green", weight="medium")
    l_ef = g.perp_line(E, g.Line(A, B))
    l_cf = g.perp_line(C, g.Line(B, D))
    F = g.line_line_intersect(l_ef, l_cf)
    d.construct_intersection(g.midpoint(E, F), g.midpoint(C, F), "F")

    # AF bisects <DAB! Draw AF (red thick) and angle bisector (purple dashed) coinciding!
    d.construct_segment(A, F); d.style(color="red", weight="thick")
    d.construct_angle_bisector(B, A, D); d.style(color="purple", pattern="dashed", weight="medium")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_rev_ex93.png")
    d.drag_vertex(D, [(740, 500), (580, 600), D], step_dur=0.55)
    d.finish_problem("sketches/ch03/rev_ex93_parallelogram_AF_bisects_angleA.gsp")


ALL_BUILDERS = {
    "rev_73": build_rev_73,
    "rev_74": build_rev_74,
    "rev_75": build_rev_75,
    "rev_76": build_rev_76,
    "rev_77": build_rev_77,
    "rev_78": build_rev_78,
    "rev_79": build_rev_79,
    "rev_80": build_rev_80,
    "rev_81": build_rev_81,
    "rev_82": build_rev_82,
    "rev_83": build_rev_83,
    "rev_84": build_rev_84,
    "rev_85": build_rev_85,
    "rev_86": build_rev_86,
    "rev_87": build_rev_87,
    "rev_88": build_rev_88,
    "rev_89": build_rev_89,
    "rev_90": build_rev_90,
    "rev_91": build_rev_91,
    "rev_92": build_rev_92,
    "rev_93": build_rev_93,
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

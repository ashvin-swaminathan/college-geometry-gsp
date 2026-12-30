#!/usr/bin/env python3
"""
Chapter III — Review Exercises Part 3 (pp. 118–120, Exercises 49–72)
  Altitudes Part 2 (Ex. 49–62)
  The Nine-Point Circle (Ex. 63–72)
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
# REVIEW EXERCISES — ALTITUDES PART 2 (Ex. 49–62)
# ============================================================================

def build_rev_49(d: GSPDriver) -> None:
    """Ch. III Rev Ex. 49: P, Q, R on altitudes AD, BE, CF => perps from midpoints of QR, RP, PQ to BC, CA, AB concur."""
    d.begin_problem("videos/ch03_rev_ex49_midpoints_tri_on_altitudes_concur.mp4")
    A, B, C = _tri(d, (900, 300), (540, 1040), (1480, 990))
    d.invoke_tool("Orthocenter", A, B, C)
    H = g.orthocenter(A, B, C); d.label_point(H, "H")
    D = g.Line(B, C).project(A); E = g.Line(C, A).project(B); F = g.Line(A, B).project(C)

    # Free points P, Q, R on altitudes AD, BE, CF
    P = g.lerp(A, D, 0.32); Q = g.lerp(B, E, 0.28); R = g.lerp(C, F, 0.35)
    d.add_point(P, "P"); d.add_point(Q, "Q"); d.add_point(R, "R")
    for U, V in [(P, Q), (Q, R), (R, P)]:
        d.construct_segment(U, V); d.style(color="green", weight="thick")

    Mp = g.midpoint(Q, R); d.construct_midpoint(Mp, "Mp")
    Mq = g.midpoint(R, P); d.construct_midpoint(Mq, "Mq")
    Mr = g.midpoint(P, Q); d.construct_midpoint(Mr, "Mr")

    # Perps from Mp to BC, Mq to CA, Mr to AB concur at K!
    d.construct_perp(Mp, g.lerp(B, C, 0.22)); d.style(color="red", weight="thick")
    d.construct_perp(Mq, g.lerp(C, A, 0.22)); d.style(color="red", weight="thick")
    d.construct_perp(Mr, g.lerp(A, B, 0.22)); d.style(color="red", weight="thick")
    l1 = g.perp_line(Mp, g.Line(B, C)); l2 = g.perp_line(Mq, g.Line(C, A))
    K = g.line_line_intersect(l1, l2)
    d.construct_intersection(
        g.pick_safe_click_on_line(l1, [Mp, K], bounds=BOUNDS),
        g.pick_safe_click_on_line(l2, [Mq, K], bounds=BOUNDS),
        "K",
    )

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_rev_ex49.png")
    d.drag_vertex(P, [g.lerp(A, D, 0.52), g.lerp(A, D, 0.18), P], step_dur=0.55)
    d.finish_problem("sketches/ch03/rev_ex49_midpoints_tri_on_altitudes_concur.gsp")


def build_rev_50(d: GSPDriver) -> None:
    """Ch. III Rev Ex. 50: D' = AD n (O), P = perp(D', AC) n BC => AP, AO make equal angles with bisector of <DAC."""
    d.begin_problem("videos/ch03_rev_ex50_isogonal_AP_AO_in_DAC.mp4")
    A, B, C = _tri(d, (860, 300), (540, 960), (1440, 920))
    d.invoke_tool("Circumcircle", A, B, C)
    O = g.circumcenter(A, B, C); d.label_point(O, "O")
    c_o = g.Circle(O, g.dist(O, A))

    # Altitude AD extended to second intersection D' with circumcircle (O)
    d.construct_perp(A, g.lerp(B, C, 0.25)); d.style(color="green", weight="medium")
    l_ad = g.perp_line(A, g.Line(B, C))
    D = g.Line(B, C).project(A)
    d.construct_intersection(g.midpoint(A, D), g.lerp(B, C, 0.25), "D")
    Dp = max(g.line_circle_intersect(l_ad, c_o), key=lambda pt: g.dist(pt, A))
    d.construct_intersection(
        g.pick_safe_click_on_line(l_ad, [A, D, Dp], bounds=BOUNDS),
        g.pick_safe_click_on_circle(c_o, [A, B, C, Dp], bounds=BOUNDS),
    )
    d.label_point(Dp, "D'")

    # Perp from D' to AC meets BC at P!
    d.construct_perp(Dp, g.lerp(A, C, 0.45)); d.style(color="orange", weight="medium")
    l_dp = g.perp_line(Dp, g.Line(A, C))
    P = g.line_line_intersect(l_dp, g.Line(B, C))
    d.construct_intersection(
        g.pick_safe_click_on_line(l_dp, [Dp, P], bounds=BOUNDS),
        g.lerp(B, C, 0.72),
        "P",
    )
    # Show AP, AO symmetric across internal bisector of <DAC!
    d.construct_angle_bisector(D, A, C); d.style(color="purple", pattern="dashed", weight="medium")
    d.construct_segment(A, P); d.style(color="red", weight="thick")
    d.construct_segment(A, O); d.style(color="red", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_rev_ex50.png")
    d.drag_vertex(A, [(980, 290), (760, 340), A], step_dur=0.55)
    d.finish_problem("sketches/ch03/rev_ex50_isogonal_AP_AO_in_DAC.gsp")


def build_rev_51(d: GSPDriver) -> None:
    """Ch. III Rev Ex. 51: Fixed H, midpoint A', and base direction => circumcircle passes through 2 fixed pts; G on a line."""
    d.begin_problem("videos/ch03_rev_ex51_fixed_H_Ap_dirBC_circumcircle_locus_G.mp4")
    H, Ap, U = (880, 680), (1080, 960), (1540, 960)
    d.add_point(H, "H"); d.add_point(Ap, "A'"); d.add_point(U, "U")
    d.construct_line(Ap, U); d.style(color="sky", weight="thin")
    l_bc = g.Line(Ap, U)

    # Fixed foot D of H on BC -> fixed point D' = reflect(H, D) on EVERY circumcircle!
    d.construct_perp(H, g.midpoint(Ap, U)); d.style(color="sky", weight="thin")
    D = l_bc.project(H)
    d.construct_intersection(g.midpoint(H, D), g.lerp(Ap, U, 0.35), "D")
    Dp = r.reflect_point_across_point(d, H, D, label="D'")

    # Fixed line m = perp to BC at A' -> second fixed point D'' = reflect(D', m)!
    d.construct_perp(Ap, g.lerp(Ap, U, 0.65)); d.style(color="sky", weight="thin")
    l_m = g.perp_line(Ap, l_bc)
    d.select_objects(g.pick_safe_click_on_line(l_m, [Ap], bounds=BOUNDS))
    d.transform("mark_mirror")
    d.select_objects(Dp)
    d.transform("reflect")
    Dpp = g.sub(g.scale(l_m.project(Dp), 2), Dp)
    d.label_point(Dpp, "D''")

    # Variable circumcenter O on m -> circumcircle (O, OD') passes through D' and D''!
    O = (1080, 740)
    d.add_point(O, "O")
    d.construct_circle(O, Dp); d.style(color="purple", weight="thick")
    c_o = g.Circle(O, g.dist(O, Dp))
    bc = g.line_circle_intersect(l_bc, c_o)
    B = min(bc, key=lambda pt: pt[0]); C = max(bc, key=lambda pt: pt[0])
    d.construct_intersection(
        g.pick_safe_click_on_line(l_bc, [D, Ap, U, B, C], bounds=BOUNDS),
        g.pick_safe_click_on_circle(c_o, [Dp, Dpp, B, C], bounds=BOUNDS),
    )
    d.label_point(B, "B"); d.label_point(C, "C")
    A = max(g.line_circle_intersect(g.Line(H, D), c_o), key=lambda pt: g.dist(pt, Dp))
    d.construct_intersection(
        g.pick_safe_click_on_line(g.Line(H, D), [H, D, Dp, A], bounds=BOUNDS),
        g.pick_safe_click_on_circle(c_o, [Dp, Dpp, B, C, A], bounds=BOUNDS),
    )
    d.label_point(A, "A")
    for X, Y in [(A, B), (B, C), (C, A)]:
        d.construct_segment(X, Y); d.style(color="blue", weight="thick")

    G = _centroid(d, A, B, C, "G", sides_exist=True)
    d.construct_locus(G, O); d.style(color="red", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_rev_ex51.png")
    d.drag_vertex(O, [(1080, 620), (1080, 820), O], step_dur=0.6)
    d.finish_problem("sketches/ch03/rev_ex51_fixed_H_Ap_dirBC_circumcircle_locus_G.gsp")


def build_rev_52(d: GSPDriver) -> None:
    """Ch. III Rev Ex. 52: Construct triangle given h_b, h_c, t_a."""
    d.begin_problem("videos/ch03_rev_ex52_given_hb_hc_ta.mp4")
    # dU = hb*hc/(hb + hc) -> right tri (AU=ta, UP=dU) gives rays AB, AC -> parallels at hb, hc give B, C!
    hb1, hb2 = (140, 170), (620, 170)   # hb = 480
    hc1, hc2 = (140, 235), (520, 235)   # hc = 380 -> dU = 480*380/860 = 212.1
    ta1, ta2 = (140, 300), (680, 300)   # ta = 540
    d.add_point(hb1, "hb1"); d.add_point(hb2, "hb2"); d.construct_segment(hb1, hb2); d.style(color="green", weight="medium")
    d.add_point(hc1, "hc1"); d.add_point(hc2, "hc2"); d.construct_segment(hc1, hc2); d.style(color="orange", weight="medium")
    d.add_point(ta1, "ta1"); d.add_point(ta2, "ta2"); d.construct_segment(ta1, ta2); d.style(color="purple", weight="medium")

    # Fourth proportional dU = hb*hc/(hb + hc) at O0 = (200, 1280)!
    O0 = (200, 1280); u0 = (1180, 1280); v0 = (200, 620)
    d.add_point(O0, "O0"); d.add_point(u0); d.add_point(v0)
    d.construct_ray(O0, u0); d.style(color="sky", pattern="solid", weight="thin")
    P_hb = r.lay_off_on_ray(d, O0, u0, g.midpoint(hb1, hb2), g.dist(hb1, hb2),
                            label="Phb", hide_ray=False, hide_dir_pt=False, ray_already_exists=True)
    P_sum = r.lay_off_on_ray(d, P_hb, u0, g.midpoint(hc1, hc2), g.dist(hc1, hc2),
                             label="Psum", hide_ray=True, hide_dir_pt=False, ray_already_exists=True)
    d.construct_ray(O0, v0); d.style(color="sky", pattern="solid", weight="thin")
    P_hc = r.lay_off_on_ray(d, O0, v0, g.midpoint(hc1, hc2), g.dist(hc1, hc2),
                            label="Phc", hide_ray=False, hide_dir_pt=False, ray_already_exists=True)
    d.construct_segment(P_sum, P_hc); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_parallel(P_hb, g.midpoint(P_sum, P_hc)); d.style(color="sky", pattern="solid", weight="thin")
    Q_dU = g.line_line_intersect(g.parallel_line(P_hb, g.Line(P_sum, P_hc)), g.Line(O0, v0))
    # Parallel line is ALREADY selected; add solid ray O0->v0 ABOVE P_hc (100% unobstructed!) directly!
    d.select_objects(g.lerp(P_hc, v0, 0.5), clear_first=False)
    d.construct("intersection"); d.show_labels(); d.rename_selected_label("QdU")
    Q_dU = r.find_actual_dot(d, Q_dU, radius=30)
    # Hide vertical ray O0->v0 BEFORE constructing segment O0-QdU!
    d.select_objects(g.lerp(P_hc, v0, 0.5)); d.hide_selected()
    d.construct_segment(O0, Q_dU); d.style(color="red", pattern="solid", weight="medium")  # len = dU!

    # Place A = (1140, 260), vertical AU = ta downward -> circle on diameter AU meets circle(U, dU) at P, Q!
    A = (1140, 260); A_dn = (1140, 960)
    d.add_point(A, "A"); d.add_point(A_dn)
    U = r.lay_off_on_ray(d, A, A_dn, g.midpoint(ta1, ta2), g.dist(ta1, ta2),
                         label="U", hide_ray=True, hide_dir_pt=True, ray_already_exists=False)
    d.construct_segment(A, U); d.style(color="purple", pattern="solid", weight="medium")
    Mau = g.midpoint(A, U); d.construct("midpoint")
    d.construct_circle(Mau, A); d.style(color="sky", pattern="solid", weight="thin")
    c_au = g.Circle(Mau, g.dist(Mau, A))
    d.construct_circle_by_radius(U, g.midpoint(O0, Q_dU)); d.style(color="red", pattern="solid", weight="thin")
    c_du = g.Circle(U, g.dist(O0, Q_dU))
    pqs = g.circle_circle_intersect(c_au, c_du)
    P = min(pqs, key=lambda pt: pt[0]); Q = max(pqs, key=lambda pt: pt[0])
    # c_du is ALREADY selected; add c_au at top-right (315 deg, clear of A, U, P, Q!) directly!
    d.select_objects(c_au.point_at_angle(-45.0), clear_first=False)
    d.construct("intersection")
    d.deselect()
    P = r.find_actual_dot(d, P, radius=30); Q = r.find_actual_dot(d, Q, radius=30)
    d.label_point(P, "P"); d.label_point(Q, "Q")
    d.construct_ray(A, P); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_ray(A, Q); d.style(color="sky", pattern="solid", weight="thin")

    # Parallel to AQ at distance hb (left of AQ, toward P) meets AP at B!
    d.construct_perp(Q, g.lerp(A, Q, 0.5)); d.style(color="sky", weight="thin")
    l_qp = g.perp_line(Q, g.Line(A, Q))
    d.construct_circle_by_radius(Q, g.midpoint(hb1, hb2)); d.style(color="green", weight="thin")
    c_qhb = g.Circle(Q, g.dist(hb1, hb2))
    Qb = min(g.line_circle_intersect(l_qp, c_qhb), key=lambda pt: pt[0])
    d.construct_intersection(g.pick_safe_click_on_line(l_qp, [Q, Qb], bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_qhb, [Qb], bounds=BOUNDS))
    d.construct_parallel(Qb, g.lerp(A, Q, 0.5)); d.style(color="green", pattern="solid", weight="thin")
    B = g.line_line_intersect(g.parallel_line(Qb, g.Line(A, Q)), g.Line(A, P))
    d.select_objects(g.pick_safe_click_on_ray(A, P, [A, P, B], bounds=BOUNDS), clear_first=False)
    d.construct("intersection"); d.show_labels(); d.rename_selected_label("B")
    B = r.find_actual_dot(d, B, radius=30)

    # Parallel to AP at distance hc (right of AP, toward Q) meets AQ at C!
    d.construct_perp(P, g.lerp(A, P, 0.5)); d.style(color="sky", pattern="solid", weight="thin")
    l_pp = g.perp_line(P, g.Line(A, P))
    d.construct_circle_by_radius(P, g.midpoint(hc1, hc2)); d.style(color="orange", pattern="solid", weight="thin")
    c_phc = g.Circle(P, g.dist(hc1, hc2))
    Pc = max(g.line_circle_intersect(l_pp, c_phc), key=lambda pt: pt[0])
    d.construct_intersection(g.pick_safe_click_on_line(l_pp, [P, Pc], bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_phc, [Pc], bounds=BOUNDS))
    d.construct_parallel(Pc, g.lerp(A, P, 0.5)); d.style(color="orange", pattern="solid", weight="thin")
    C = g.line_line_intersect(g.parallel_line(Pc, g.Line(A, P)), g.Line(A, Q))
    d.select_objects(g.pick_safe_click_on_ray(A, Q, [A, Q, C], bounds=BOUNDS), clear_first=False)
    d.construct("intersection"); d.show_labels(); d.rename_selected_label("C")
    C = r.find_actual_dot(d, C, radius=30)

    for X, Y in [(A, B), (B, C), (C, A)]:
        d.construct_segment(X, Y); d.style(color="blue", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_rev_ex52.png")
    d.drag_vertex(ta2, [(720, 300), (630, 300), ta2], step_dur=0.55)
    d.finish_problem("sketches/ch03/rev_ex52_given_hb_hc_ta.gsp")


def build_rev_53(d: GSPDriver) -> None:
    """Ch. III Rev Ex. 53: Foot D and midpoints Mb, Mc of altitudes BE, CF form tri ~ ABC; circumcircle passes through H, A'."""
    d.begin_problem("videos/ch03_rev_ex53_foot_D_midpoints_altitudes_similar_circle_H_Ap.mp4")
    A, B, C = _tri(d, (900, 300), (540, 1040), (1480, 990))
    d.invoke_tool("Orthocenter", A, B, C)
    H = g.orthocenter(A, B, C); d.label_point(H, "H")
    D = g.Line(B, C).project(A); E = g.Line(C, A).project(B); F = g.Line(A, B).project(C)
    d.label_point(D, "D"); d.label_point(E, "E"); d.label_point(F, "F")
    Ap = g.midpoint(B, C); d.construct_midpoint(Ap, "A'")

    d.construct_segment(B, E); d.style(color="green", weight="thin")
    d.construct_segment(C, F); d.style(color="green", weight="thin")
    Mb = g.midpoint(B, E); d.construct_midpoint(Mb, "Mb")
    Mc = g.midpoint(C, F); d.construct_midpoint(Mc, "Mc")
    for X, Y in [(D, Mb), (Mb, Mc), (Mc, D)]:
        d.construct_segment(X, Y); d.style(color="red", weight="thick")
    d.invoke_tool("Circumcircle", D, Mb, Mc)

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_rev_ex53.png")
    d.drag_vertex(A, [(1040, 290), (780, 340), A], step_dur=0.55)
    d.finish_problem("sketches/ch03/rev_ex53_foot_D_midpoints_altitudes_similar_circle_H_Ap.gsp")


def build_rev_54(d: GSPDriver) -> None:
    """Ch. III Rev Ex. 54: Angle between lines C'E and B'F equals 3A (or its supplement)."""
    d.begin_problem("videos/ch03_rev_ex54_angle_CpE_BpF_equals_3A.mp4")
    A, B, C = _tri(d, (920, 290), (540, 1060), (1460, 1000))
    d.invoke_tool("Orthocenter", A, B, C)
    E = g.Line(C, A).project(B); F = g.Line(A, B).project(C)
    d.label_point(E, "E"); d.label_point(F, "F")
    Bp = g.midpoint(C, A); d.construct_midpoint(Bp, "B'")
    Cp = g.midpoint(A, B); d.construct_midpoint(Cp, "C'")

    d.construct_line(Cp, E); d.style(color="red", weight="thick")
    d.construct_line(Bp, F); d.style(color="red", weight="thick")
    K = g.line_line_intersect(g.Line(Cp, E), g.Line(Bp, F))
    d.construct_intersection(
        g.pick_safe_click_on_line(g.Line(Cp, E), [Cp, E, K], bounds=BOUNDS),
        g.pick_safe_click_on_line(g.Line(Bp, F), [Bp, F, K], bounds=BOUNDS),
        "K",
    )
    # Highlight isosceles circles (B', A) through F and (C', A) through E!
    d.construct_circle(Bp, A); d.style(color="orange", pattern="dashed", weight="thin")
    d.construct_circle(Cp, A); d.style(color="green", pattern="dashed", weight="thin")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_rev_ex54.png")
    d.drag_vertex(A, [(1040, 280), (800, 340), A], step_dur=0.55)
    d.finish_problem("sketches/ch03/rev_ex54_angle_CpE_BpF_equals_3A.gsp")


def build_rev_55(d: GSPDriver) -> None:
    """Ch. III Rev Ex. 55: Symmetrics P, Q of L wrt Ox, Oy and P'=(LQ,Ox), Q'=(LP,Oy) lie on circle through O."""
    d.begin_problem("videos/ch03_rev_ex55_symmetrics_P_Q_Pp_Qp_concyclic_O.mp4")
    O = (560, 760)
    X = (1520, 480); Y = (1520, 1080)
    L = (1060, 720)
    d.add_point(O, "O"); d.add_point(X, "X"); d.add_point(Y, "Y"); d.add_point(L, "L")
    d.construct_line(O, X); d.style(color="blue", weight="thick")
    d.construct_line(O, Y); d.style(color="blue", weight="thick")

    # Reflect L across OX -> P, across OY -> Q
    d.select_objects(g.midpoint(O, X)); d.transform("mark_mirror")
    d.select_objects(L); d.transform("reflect")
    P = g.sub(g.scale(g.Line(O, X).project(L), 2), L); d.label_point(P, "P")

    d.select_objects(g.midpoint(O, Y)); d.transform("mark_mirror")
    d.select_objects(L); d.transform("reflect")
    Q = g.sub(g.scale(g.Line(O, Y).project(L), 2), L); d.label_point(Q, "Q")

    d.construct_line(L, Q); d.style(color="green", weight="medium")
    d.construct_line(L, P); d.style(color="green", weight="medium")
    Pp = g.line_line_intersect(g.Line(L, Q), g.Line(O, X))
    Qp = g.line_line_intersect(g.Line(L, P), g.Line(O, Y))
    d.construct_intersection(g.pick_safe_click_on_line(g.Line(L, Q), [L, Q, Pp], bounds=BOUNDS),
                             g.pick_safe_click_on_line(g.Line(O, X), [O, X, Pp], bounds=BOUNDS), "P'")
    d.construct_intersection(g.pick_safe_click_on_line(g.Line(L, P), [L, P, Qp], bounds=BOUNDS),
                             g.pick_safe_click_on_line(g.Line(O, Y), [O, Y, Qp], bounds=BOUNDS), "Q'")

    # Circle through O, P, Q passes right through P' and Q'!
    d.invoke_tool("Circumcircle", O, P, Q)

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_rev_ex55.png")
    d.drag_vertex(L, [(1140, 660), (980, 810), L], step_dur=0.55)
    d.finish_problem("sketches/ch03/rev_ex55_symmetrics_P_Q_Pp_Qp_concyclic_O.gsp")


def build_rev_56(d: GSPDriver) -> None:
    """Ch. III Rev Ex. 56: Anticomplementary sides meet circumcircle in P, Q, R => [PQR] = 4*[orthic DEF]."""
    d.begin_problem("videos/ch03_rev_ex56_anticomplementary_circumcircle_area_4_orthic.mp4")
    A, B, C = _tri(d, (860, 340), (580, 980), (1440, 940))
    d.invoke_tool("Circumcircle", A, B, C)
    O = g.circumcenter(A, B, C); d.label_point(O, "O")
    c_o = g.Circle(O, g.dist(O, A))
    d.invoke_tool("Orthocenter", A, B, C)
    D = g.Line(B, C).project(A); E = g.Line(C, A).project(B); F = g.Line(A, B).project(C)
    d.label_point(D, "D"); d.label_point(E, "E"); d.label_point(F, "F")
    for U, V in [(D, E), (E, F), (F, D)]:
        d.construct_segment(U, V); d.style(color="green", weight="thick")

    # Parallels through A to BC, B to CA, C to AB meet circumcircle (O) at P, Q, R!
    d.construct_parallel(A, g.lerp(B, C, 0.25)); d.style(color="sky", weight="thin")
    d.construct_parallel(B, g.lerp(C, A, 0.25)); d.style(color="sky", weight="thin")
    d.construct_parallel(C, g.lerp(A, B, 0.25)); d.style(color="sky", weight="thin")
    lp = g.parallel_line(A, g.Line(B, C))
    lq = g.parallel_line(B, g.Line(C, A))
    lr = g.parallel_line(C, g.Line(A, B))
    P = max(g.line_circle_intersect(lp, c_o), key=lambda pt: g.dist(pt, A))
    Q = max(g.line_circle_intersect(lq, c_o), key=lambda pt: g.dist(pt, B))
    R = max(g.line_circle_intersect(lr, c_o), key=lambda pt: g.dist(pt, C))
    for ll, V, Pt_x, lbl in [(lp, A, P, "P"), (lq, B, Q, "Q"), (lr, C, R, "R")]:
        d.construct_intersection(
            g.pick_safe_click_on_line(ll, [V, Pt_x], bounds=BOUNDS),
            g.pick_safe_click_on_circle(c_o, [A, B, C, P, Q, R], bounds=BOUNDS),
        )
        d.label_point(Pt_x, lbl)
    for U, V in [(P, Q), (Q, R), (R, P)]:
        d.construct_segment(U, V); d.style(color="red", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_rev_ex56.png")
    d.drag_vertex(A, [(980, 320), (760, 380), A], step_dur=0.55)
    d.finish_problem("sketches/ch03/rev_ex56_anticomplementary_circumcircle_area_4_orthic.gsp")


def build_rev_57(d: GSPDriver) -> None:
    """Ch. III Rev Ex. 57: B', C' projs on AB, AC of P on circle(BC) => orthocenter of AB'C' describes circle(EF)."""
    d.begin_problem("videos/ch03_rev_ex57_orthocenter_ABpCp_locus_circle_EF.mp4")
    A, B, C = _tri(d, (900, 290), (540, 1020), (1460, 980))
    Ap = g.midpoint(B, C); d.construct_midpoint(Ap, "A'")
    d.construct_circle(Ap, B); d.style(color="purple", weight="medium")
    c_bc = g.Circle(Ap, g.dist(Ap, B))

    # Feet E, F of altitudes BE, CF -> fixed locus circle on diameter EF!
    d.construct_perp(B, g.lerp(C, A, 0.35)); d.style(color="sky", weight="thin")
    d.construct_perp(C, g.lerp(A, B, 0.35)); d.style(color="sky", weight="thin")
    E = g.Line(C, A).project(B); F = g.Line(A, B).project(C)
    d.construct_intersection(g.midpoint(B, E), g.lerp(C, A, 0.35), "E")
    d.construct_intersection(g.midpoint(C, F), g.lerp(A, B, 0.35), "F")
    d.construct_segment(E, F); d.style(color="red", weight="thin")
    Mef = g.midpoint(E, F); d.construct_midpoint(Mef, "Mef")
    d.construct_circle(Mef, E); d.style(color="red", weight="thick")

    # Free point P on circle(BC) -> projections Bp on AB, Cp on AC -> orthocenter H' of A-Bp-Cp lies on circle(EF)!
    P = g.circle_point_at_angle(Ap, c_bc.radius, -75)
    d.add_point(P, "P")
    d.construct_perp(P, g.lerp(A, B, 0.2)); d.style(color="sky", weight="thin")
    d.construct_perp(P, g.lerp(A, C, 0.2)); d.style(color="sky", weight="thin")
    Bp = g.Line(A, B).project(P); Cp = g.Line(A, C).project(P)
    d.construct_intersection(g.midpoint(P, Bp), g.lerp(A, B, 0.2), "B'")
    d.construct_intersection(g.midpoint(P, Cp), g.lerp(A, C, 0.2), "C'")
    d.construct_segment(Bp, Cp); d.style(color="green", weight="thick")
    d.invoke_tool("Orthocenter", A, Bp, Cp)
    Hp = g.orthocenter(A, Bp, Cp); d.label_point(Hp, "H'")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_rev_ex57.png")
    P1 = g.circle_point_at_angle(Ap, c_bc.radius, -45)
    P2 = g.circle_point_at_angle(Ap, c_bc.radius, -125)
    d.drag_vertex(P, [P1, P2, P], step_dur=0.6)
    d.finish_problem("sketches/ch03/rev_ex57_orthocenter_ABpCp_locus_circle_EF.gsp")


def build_rev_58(d: GSPDriver) -> None:
    """Ch. III Rev Ex. 58: Heptagonal triangle (180/7, 360/7, 720/7) is similar to its orthic triangle DEF."""
    d.begin_problem("videos/ch03_rev_ex58_heptagonal_triangle_similar_orthic.mp4")
    # Inscribe exact heptagonal triangle (central arcs 2*pi/7, 4*pi/7, 8*pi/7 -> angles pi/7, 2*pi/7, 4*pi/7) in (O, R)!
    O, R = (1020, 760), 390.0
    d.add_point(O, "O")
    A = g.circle_point_at_angle(O, R, -90)
    B = g.circle_point_at_angle(O, R, -90 + 360.0 * 1 / 7.0)
    C = g.circle_point_at_angle(O, R, -90 + 360.0 * 3 / 7.0)
    d.add_point(A, "A"); d.add_point(B, "B"); d.add_point(C, "C")
    d.construct_circle(O, A); d.style(color="purple", weight="medium")
    for U, V in [(A, B), (B, C), (C, A)]:
        d.construct_segment(U, V); d.style(color="blue", weight="thick")

    # Orthic triangle DEF (via Orthocenter tool!) — directly similar to ABC with angles 180/7, 360/7, 720/7!
    d.invoke_tool("Orthocenter", A, B, C)
    H = g.orthocenter(A, B, C); d.label_point(H, "H")
    D = g.Line(B, C).project(A); E = g.Line(C, A).project(B); F = g.Line(A, B).project(C)
    d.label_point(D, "D"); d.label_point(E, "E"); d.label_point(F, "F")
    for U, V in [(D, E), (E, F), (F, D)]:
        d.construct_segment(U, V); d.style(color="red", weight="thick")
    d.invoke_tool("Circumcircle", D, E, F)

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_rev_ex58.png")
    d.drag_vertex(A, [(A[0] + 35, A[1] + 5), (A[0] - 35, A[1] + 5), A], step_dur=0.55)
    d.finish_problem("sketches/ch03/rev_ex58_heptagonal_triangle_similar_orthic.gsp")


def build_rev_59(d: GSPDriver) -> None:
    """Ch. III Rev Ex. 59: Fixed base BC and fixed circumcircle (O) => EF joining altitude feet has constant length."""
    d.begin_problem("videos/ch03_rev_ex59_fixed_BC_circumcircle_constant_EF.mp4")
    O, R = (1020, 760), 390.0
    K = (O[0] + R, O[1])
    d.add_point(O, "O"); d.add_point(K, "K")
    d.construct_circle(O, K); d.style(color="purple", weight="thick")
    c_o = g.Circle(O, R)

    B = g.circle_point_at_angle(O, R, 145)
    C = g.circle_point_at_angle(O, R, 35)
    A = g.circle_point_at_angle(O, R, -110)
    d.add_point(B, "B"); d.add_point(C, "C"); d.add_point(A, "A")
    for U, V in [(A, B), (B, C), (C, A)]:
        d.construct_segment(U, V); d.style(color="blue", weight="thick")

    d.construct_perp(B, g.lerp(C, A, 0.35)); d.style(color="green", weight="thin")
    d.construct_perp(C, g.lerp(A, B, 0.35)); d.style(color="green", weight="thin")
    E = g.Line(C, A).project(B); F = g.Line(A, B).project(C)
    d.construct_intersection(g.midpoint(B, E), g.lerp(C, A, 0.35), "E")
    d.construct_intersection(g.midpoint(C, F), g.lerp(A, B, 0.35), "F")
    d.construct_segment(E, F); d.style(color="red", weight="thick")
    # Also circle on diameter BC passes through E and F (so EF is a chord of fixed circle (A', A'B) subtending fixed angle 2A!)
    Ap = g.midpoint(B, C); d.construct_midpoint(Ap, "A'")
    d.construct_circle(Ap, B); d.style(color="orange", pattern="dashed", weight="thin")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_rev_ex59.png")
    A1 = g.circle_point_at_angle(O, R, -70)
    A2 = g.circle_point_at_angle(O, R, -145)
    d.drag_vertex(A, [A1, A2, A], step_dur=0.6)
    d.finish_problem("sketches/ch03/rev_ex59_fixed_BC_circumcircle_constant_EF.gsp")


def build_rev_60(d: GSPDriver) -> None:
    """Ch. III Rev Ex. 60: Concentric circles (O, R) & (O, r0), fixed A on outer, variable tangent BC to inner => H on circle (A, 2r0)."""
    d.begin_problem("videos/ch03_rev_ex60_concentric_circles_tangent_BC_locus_H.mp4")
    O, R, r0 = (1020, 760), 390.0, 170.0
    K_out = (O[0] + R, O[1])
    K_in = (O[0] + r0, O[1])
    d.add_point(O, "O"); d.add_point(K_out, "Ko"); d.add_point(K_in, "Ki")
    d.construct_circle(O, K_out); d.style(color="purple", weight="thick")
    d.construct_circle(O, K_in); d.style(color="orange", weight="thick")
    c_out = g.Circle(O, R); c_in = g.Circle(O, r0)

    # Fixed A on outer circle; fixed locus circle (A, 2*r0) = diameter of inner circle!
    A = g.circle_point_at_angle(O, R, -108)
    d.add_point(A, "A")
    K_in2 = r.reflect_point_across_point(d, K_in, O)
    d.construct_segment(K_in, K_in2); d.style(color="sky", weight="thin")
    d.construct_circle_by_radius(A, g.lerp(K_in, K_in2, 0.25)); d.style(color="red", weight="thick")

    # Free touchpoint T on inner circle -> tangent BC meets outer circle at B, C -> H lies on red circle (A, 2*r0)!
    T = g.circle_point_at_angle(O, r0, 78)
    d.add_point(T, "T")
    d.construct_segment(O, T); d.style(color="sky", weight="thin")
    d.construct_perp(T, g.midpoint(O, T)); d.style(color="sky", weight="thin")
    l_bc = g.perp_line(T, g.Line(O, T))
    bc = g.line_circle_intersect(l_bc, c_out)
    B = min(bc, key=lambda pt: pt[0]); C = max(bc, key=lambda pt: pt[0])
    d.construct_intersection(
        g.pick_safe_click_on_line(l_bc, [T, B, C], bounds=BOUNDS),
        g.pick_safe_click_on_circle(c_out, [K_out, A, B, C], bounds=BOUNDS),
    )
    d.label_point(B, "B"); d.label_point(C, "C")
    for U, V in [(A, B), (B, C), (C, A)]:
        d.construct_segment(U, V); d.style(color="blue", weight="thick")
    d.invoke_tool("Orthocenter", A, B, C)
    H = g.orthocenter(A, B, C); d.label_point(H, "H")
    d.construct_segment(A, H); d.style(color="green", weight="medium")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_rev_ex60.png")
    T1 = g.circle_point_at_angle(O, r0, 42)
    T2 = g.circle_point_at_angle(O, r0, 125)
    d.drag_vertex(T, [T1, T2, T], step_dur=0.6)
    d.finish_problem("sketches/ch03/rev_ex60_concentric_circles_tangent_BC_locus_H.gsp")


def build_rev_61(d: GSPDriver) -> None:
    """Ch. III Rev Ex. 61: Parallels through H to AB, AC meet BC in D, E; perps at D, E meet AB, AC in D', E' collinear with B1, C1."""
    d.begin_problem("videos/ch03_rev_ex61_parallels_H_perps_collinear_antipodes.mp4")
    A, B, C = _tri(d, (880, 380), (620, 960), (1380, 940))
    d.invoke_tool("Circumcircle", A, B, C)
    O = g.circumcenter(A, B, C); d.label_point(O, "O")
    d.invoke_tool("Orthocenter", A, B, C)
    H = g.orthocenter(A, B, C); d.label_point(H, "H")

    # Parallels through H to AB and AC meeting BC in D, E
    d.construct_parallel(H, g.lerp(A, B, 0.25)); d.style(color="green", weight="thin")
    d.construct_parallel(H, g.lerp(A, C, 0.25)); d.style(color="green", weight="thin")
    l_hd = g.parallel_line(H, g.Line(A, B))
    l_he = g.parallel_line(H, g.Line(A, C))
    D = g.line_line_intersect(l_hd, g.Line(B, C))
    E = g.line_line_intersect(l_he, g.Line(B, C))
    d.construct_intersection(g.midpoint(H, D), g.lerp(B, C, 0.25), "D")
    d.construct_intersection(g.midpoint(H, E), g.lerp(B, C, 0.72), "E")

    # Perps to BC at D, E meet AB, AC in D', E'
    d.construct_perp(D, g.lerp(B, C, 0.18)); d.style(color="orange", weight="thin")
    d.construct_perp(E, g.lerp(B, C, 0.82)); d.style(color="orange", weight="thin")
    l_ddp = g.perp_line(D, g.Line(B, C))
    l_eep = g.perp_line(E, g.Line(B, C))
    Dp = g.line_line_intersect(l_ddp, g.Line(A, B))
    Ep = g.line_line_intersect(l_eep, g.Line(A, C))
    d.construct_intersection(g.midpoint(D, Dp), g.lerp(A, B, 0.72), "D'")
    d.construct_intersection(g.midpoint(E, Ep), g.lerp(A, C, 0.72), "E'")

    # Antipodes B1, C1 of B, C on circumcircle -> line B1C1 passes RIGHT through D' and E'!
    B1 = r.reflect_point_across_point(d, B, O, label="B1")
    C1 = r.reflect_point_across_point(d, C, O, label="C1")
    d.construct_line(B1, C1); d.style(color="red", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_rev_ex61.png")
    d.drag_vertex(A, [(980, 360), (790, 410), A], step_dur=0.55)
    d.finish_problem("sketches/ch03/rev_ex61_parallels_H_perps_collinear_antipodes.gsp")


def build_rev_62(d: GSPDriver) -> None:
    """Ch. III Rev Ex. 62: Projections of side midpoints A', B', C' onto circumradii OA, OB, OC: sum sqrt(DD'/a) = (R+r)/R."""
    d.begin_problem("videos/ch03_rev_ex62_midpoint_projections_on_circumradii.mp4")
    A, B, C = _tri(d, (920, 300), (540, 1020), (1460, 980))
    d.invoke_tool("Circumcircle", A, B, C)
    O = g.circumcenter(A, B, C); d.label_point(O, "O")
    d.construct_segment(O, A); d.style(color="purple", weight="thin")
    d.construct_segment(O, B); d.style(color="purple", weight="thin")
    d.construct_segment(O, C); d.style(color="purple", weight="thin")

    Ap = g.midpoint(B, C); d.construct_midpoint(Ap, "A'")
    Bp = g.midpoint(C, A); d.construct_midpoint(Bp, "B'")
    Cp = g.midpoint(A, B); d.construct_midpoint(Cp, "C'")

    for Mpt, V1, V2, l1, l2, col in [
        (Ap, B, C, "D", "D'", "red"),
        (Bp, C, A, "E", "E'", "green"),
        (Cp, A, B, "F", "F'", "orange"),
    ]:
        d.construct_perp(Mpt, g.lerp(O, V1, 0.5)); d.style(color="sky", weight="hairline")
        d.construct_perp(Mpt, g.lerp(O, V2, 0.5)); d.style(color="sky", weight="hairline")
        P1 = g.Line(O, V1).project(Mpt); P2 = g.Line(O, V2).project(Mpt)
        d.construct_intersection(g.midpoint(Mpt, P1), g.lerp(O, V1, 0.35), l1)
        d.construct_intersection(g.midpoint(Mpt, P2), g.lerp(O, V2, 0.35), l2)
        d.construct_segment(P1, P2); d.style(color=col, weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_rev_ex62.png")
    d.drag_vertex(A, [(1050, 290), (800, 340), A], step_dur=0.55)
    d.finish_problem("sketches/ch03/rev_ex62_midpoint_projections_on_circumradii.gsp")


# ============================================================================
# REVIEW EXERCISES — THE NINE-POINT CIRCLE (Ex. 63–72)
# ============================================================================

def build_rev_63(d: GSPDriver) -> None:
    """Ch. III Rev Ex. 63: Parallels through A', B', C' to external bisectors of A, B, C form tri with same nine-point circle."""
    d.begin_problem("videos/ch03_rev_ex63_parallels_midpoints_ext_bisectors_same_ninepoint.mp4")
    # Compact central triangle so outer triangle PQR fits cleanly inside canvas!
    A, B, C = _tri(d, (960, 480), (740, 920), (1260, 900))
    d.invoke_tool("Nine-Point Circle", A, B, C)
    d.invoke_tool("Incircle", A, B, C)
    I = g.incenter(A, B, C); d.label_point(I, "I")
    Ap = g.midpoint(B, C); d.construct_midpoint(Ap, "A'")
    Bp = g.midpoint(C, A); d.construct_midpoint(Bp, "B'")
    Cp = g.midpoint(A, B); d.construct_midpoint(Cp, "C'")

    # Lines through A', B', C' parallel to external bisectors = PERPENDICULAR to AI, BI, CI!
    d.construct_segment(A, I); d.style(color="sky", weight="thin")
    d.construct_segment(B, I); d.style(color="sky", weight="thin")
    d.construct_segment(C, I); d.style(color="sky", weight="thin")
    d.construct_perp(Ap, g.midpoint(A, I)); d.style(color="green", weight="thin")
    d.construct_perp(Bp, g.midpoint(B, I)); d.style(color="green", weight="thin")
    d.construct_perp(Cp, g.midpoint(C, I)); d.style(color="green", weight="thin")
    la = g.perp_line(Ap, g.Line(A, I))
    lb = g.perp_line(Bp, g.Line(B, I))
    lc = g.perp_line(Cp, g.Line(C, I))
    P = g.line_line_intersect(lb, lc)
    Q = g.line_line_intersect(lc, la)
    R = g.line_line_intersect(la, lb)
    d.construct_intersection(g.pick_safe_click_on_line(lb, [Bp, P], bounds=BOUNDS),
                             g.pick_safe_click_on_line(lc, [Cp, P], bounds=BOUNDS), "P")
    d.construct_intersection(g.pick_safe_click_on_line(lc, [Cp, Q], bounds=BOUNDS),
                             g.pick_safe_click_on_line(la, [Ap, Q], bounds=BOUNDS), "Q")
    d.construct_intersection(g.pick_safe_click_on_line(la, [Ap, R], bounds=BOUNDS),
                             g.pick_safe_click_on_line(lb, [Bp, R], bounds=BOUNDS), "R")
    for X, Y in [(P, Q), (Q, R), (R, P)]:
        d.construct_segment(X, Y); d.style(color="red", weight="thick")
    d.invoke_tool("Nine-Point Circle", P, Q, R)

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_rev_ex63.png")
    d.drag_vertex(A, [(1020, 465), (900, 515), A], step_dur=0.55)
    d.finish_problem("sketches/ch03/rev_ex63_parallels_midpoints_ext_bisectors_same_ninepoint.gsp")


def build_rev_64(d: GSPDriver) -> None:
    """Ch. III Rev Ex. 64: Construct triangle given H, a point K on nine-point circle, midpoint A' of BC, and line BC."""
    d.begin_problem("videos/ch03_rev_ex64_given_H_K_Ap_lineBC.mp4")
    # Pick clean coordinates from a real triangle: A=(880,310), B=(560,1020), C=(1440,980)
    A_ref, B_ref, C_ref = (880, 310), (560, 1020), (1440, 980)
    H = g.orthocenter(A_ref, B_ref, C_ref)
    Ap = g.midpoint(B_ref, C_ref)
    U = (1580, 974)  # on line BC!
    U = g.Line(B_ref, C_ref).point_at(1.2)
    c9_ref = g.nine_point_circle(A_ref, B_ref, C_ref)
    K = c9_ref.point_at_angle(-35)
    d.add_point(H, "H"); d.add_point(Ap, "A'"); d.add_point(U, "U"); d.add_point(K, "K")
    d.construct_line(Ap, U); d.style(color="sky", weight="thin")
    l_bc = g.Line(Ap, U)

    # Foot D of H on line BC -> nine-point circle IS circumcircle of (D, A', K)!
    d.construct_perp(H, g.midpoint(Ap, U)); d.style(color="sky", weight="thin")
    D = l_bc.project(H)
    d.construct_intersection(g.midpoint(H, D), g.lerp(Ap, U, 0.35), "D")
    d.invoke_tool("Circumcircle", D, Ap, K)
    N = g.circumcenter(D, Ap, K); d.label_point(N, "N")

    # O = reflect(H, N), P = reflect(A', N), A = reflect(H, P), B, C = circle(O, OA) n line BC!
    O = r.reflect_point_across_point(d, H, N, label="O")
    P = r.reflect_point_across_point(d, Ap, N, label="P")
    A = r.reflect_point_across_point(d, H, P, label="A")
    d.construct_circle(O, A); d.style(color="purple", weight="medium")
    c_o = g.Circle(O, g.dist(O, A))
    bc = g.line_circle_intersect(l_bc, c_o)
    B = min(bc, key=lambda pt: pt[0]); C = max(bc, key=lambda pt: pt[0])
    d.construct_intersection(
        g.pick_safe_click_on_line(l_bc, [D, Ap, U, B, C], bounds=BOUNDS),
        g.pick_safe_click_on_circle(c_o, [A, B, C], bounds=BOUNDS),
    )
    d.label_point(B, "B"); d.label_point(C, "C")
    for X, Y in [(A, B), (B, C), (C, A)]:
        d.construct_segment(X, Y); d.style(color="blue", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_rev_ex64.png")
    d.drag_vertex(K, [(K[0] + 25, K[1] - 25), (K[0] - 25, K[1] + 25), K], step_dur=0.55)
    d.finish_problem("sketches/ch03/rev_ex64_given_H_K_Ap_lineBC.gsp")


def build_rev_65(d: GSPDriver) -> None:
    """Ch. III Rev Ex. 65: Line HA' meets circumcircle in A1, A2 => orthocenters of ABC, A1BC, A2BC form a right triangle."""
    d.begin_problem("videos/ch03_rev_ex65_orthocenters_HA_prime_right_triangle.mp4")
    A, B, C = _tri(d, (900, 320), (650, 840), (1350, 820))
    d.invoke_tool("Circumcircle", A, B, C)
    O = g.circumcenter(A, B, C); d.label_point(O, "O")
    c_o = g.Circle(O, g.dist(O, A))
    d.invoke_tool("Orthocenter", A, B, C)
    H = g.orthocenter(A, B, C); d.label_point(H, "H")
    Ap = g.midpoint(B, C); d.construct_midpoint(Ap, "A'")

    d.construct_line(H, Ap); d.style(color="orange", weight="medium")
    l_ha = g.Line(H, Ap)
    a12 = g.line_circle_intersect(l_ha, c_o)
    A1 = max(a12, key=lambda pt: pt[1])  # antipode of A (lower!)
    A2 = min(a12, key=lambda pt: pt[1])  # upper intersection
    d.construct_intersection(
        g.pick_safe_click_on_line(l_ha, [H, Ap, A1, A2], bounds=BOUNDS),
        g.pick_safe_click_on_circle(c_o, [A, B, C, A1, A2], bounds=BOUNDS),
    )
    d.label_point(A1, "A1"); d.label_point(A2, "A2")

    # Orthocenters H1 of A1BC and H2 of A2BC!
    d.invoke_tool("Orthocenter", A1, B, C); H1 = g.orthocenter(A1, B, C); d.label_point(H1, "H1")
    d.invoke_tool("Orthocenter", A2, B, C); H2 = g.orthocenter(A2, B, C); d.label_point(H2, "H2")
    for X, Y in [(H, H1), (H1, H2), (H2, H)]:
        d.construct_segment(X, Y); d.style(color="red", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_rev_ex65.png")
    d.drag_vertex(A, [(1000, 320), (780, 380), A], step_dur=0.55)
    d.finish_problem("sketches/ch03/rev_ex65_orthocenters_HA_prime_right_triangle.gsp")


def build_rev_66(d: GSPDriver) -> None:
    """Ch. III Rev Ex. 66: Fixed base BC and fixed angle A => (a) B'Q has fixed dir (= OB), (b) nine-point circle tangent to fixed (A', R)."""
    d.begin_problem("videos/ch03_rev_ex66_fixed_BC_angleA_BpQ_dir_ninepoint_envelope.mp4")
    O, R = (1020, 760), 380.0
    K = (O[0] + R, O[1])
    d.add_point(O, "O"); d.add_point(K, "K")
    d.construct_circle(O, K); d.style(color="purple", weight="medium")
    c_o = g.Circle(O, R)

    B = g.circle_point_at_angle(O, R, 145)
    C = g.circle_point_at_angle(O, R, 35)
    A = g.circle_point_at_angle(O, R, -110)
    d.add_point(B, "B"); d.add_point(C, "C"); d.add_point(A, "A")
    for U, V in [(A, B), (B, C), (C, A)]:
        d.construct_segment(U, V); d.style(color="blue", weight="thick")

    # Fixed radius OB (matches B'Q in direction AND length!) and fixed tangent envelope circle (A', R)!
    d.construct_segment(O, B); d.style(color="orange", weight="thick")
    Ap = g.midpoint(B, C); d.construct_midpoint(Ap, "A'")
    d.construct_circle_by_radius(Ap, g.midpoint(O, B)); d.style(color="red", weight="thick")

    # Nine-point circle (N, NA'), midpoint B' of AC, Euler point Q = mid(B, H) -> B'Q || OB!
    d.invoke_tool("Orthocenter", A, B, C)
    H = g.orthocenter(A, B, C); d.label_point(H, "H")
    d.construct_segment(O, H); d.style(color="sky", weight="thin")
    N = g.midpoint(O, H); d.construct_midpoint(N, "N")
    d.construct_circle(N, Ap); d.style(color="green", weight="thick")
    Bp = g.midpoint(C, A); d.construct_midpoint(Bp, "B'")
    d.construct_segment(B, H); d.style(color="sky", weight="thin")
    Q = g.midpoint(B, H); d.construct_midpoint(Q, "Q")
    d.construct_segment(Bp, Q); d.style(color="orange", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_rev_ex66.png")
    A1 = g.circle_point_at_angle(O, R, -70)
    A2 = g.circle_point_at_angle(O, R, -145)
    d.drag_vertex(A, [A1, A2, A], step_dur=0.6)
    d.finish_problem("sketches/ch03/rev_ex66_fixed_BC_angleA_BpQ_dir_ninepoint_envelope.gsp")


def build_rev_67(d: GSPDriver) -> None:
    """Ch. III Rev Ex. 67: Altitude foot D, midpoint M0 of circumdiameter segment AS (S = AO n BC), and N are collinear."""
    d.begin_problem("videos/ch03_rev_ex67_D_mid_circumdiameter_seg_N_collinear.mp4")
    A, B, C = _tri(d, (880, 300), (540, 1020), (1460, 980))
    d.invoke_tool("Circumcircle", A, B, C)
    O = g.circumcenter(A, B, C); d.label_point(O, "O")
    d.invoke_tool("Orthocenter", A, B, C)
    H = g.orthocenter(A, B, C); d.label_point(H, "H")
    D = g.Line(B, C).project(A); d.label_point(D, "D")
    d.construct_segment(O, H); d.style(color="sky", weight="thin")
    N = g.midpoint(O, H); d.construct_midpoint(N, "N")

    # Circumdiameter AO meets BC at S; midpoint M0 of AS is collinear with D and N!
    d.construct_line(A, O); d.style(color="purple", weight="medium")
    S = g.line_line_intersect(g.Line(A, O), g.Line(B, C))
    d.construct_intersection(g.pick_safe_click_on_line(g.Line(A, O), [A, O, S], bounds=BOUNDS),
                             g.lerp(B, C, 0.72), "S")
    d.construct_segment(A, S); d.style(color="green", weight="thin")
    M0 = g.midpoint(A, S); d.construct_midpoint(M0, "M0")
    d.construct_line(D, M0); d.style(color="red", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_rev_ex67.png")
    d.drag_vertex(A, [(1020, 290), (770, 350), A], step_dur=0.55)
    d.finish_problem("sketches/ch03/rev_ex67_D_mid_circumdiameter_seg_N_collinear.gsp")


def build_rev_68(d: GSPDriver) -> None:
    """Ch. III Rev Ex. 68: Johnson's Theorem — 3 equal circles (A),(B),(C) through L meet in D,E,F => circle(DEF) has radius r & center H(ABC)."""
    d.begin_problem("videos/ch03_rev_ex68_johnsons_theorem_three_equal_circles.mp4")
    L, r_c = (1000, 760), 270.0
    A = g.circle_point_at_angle(L, r_c, -108)
    B = g.circle_point_at_angle(L, r_c, 148)
    C = g.circle_point_at_angle(L, r_c, 22)
    d.add_point(L, "L"); d.add_point(A, "A")
    d.construct_circle(L, A); d.style(color="sky", pattern="dashed", weight="thin")
    d.add_point(B, "B"); d.add_point(C, "C")
    for U, V in [(A, B), (B, C), (C, A)]:
        d.construct_segment(U, V); d.style(color="blue", pattern="solid", weight="thick")

    # Three equal circles (A, L), (B, L), (C, L)
    d.construct_circle(A, L); d.style(color="green", weight="medium")
    d.construct_circle(B, L); d.style(color="green", weight="medium")
    d.construct_circle(C, L); d.style(color="green", weight="medium")
    cA = g.Circle(A, r_c); cB = g.Circle(B, r_c); cC = g.Circle(C, r_c)

    D = max(g.circle_circle_intersect(cB, cC), key=lambda pt: g.dist(pt, L))
    E = max(g.circle_circle_intersect(cC, cA), key=lambda pt: g.dist(pt, L))
    F = max(g.circle_circle_intersect(cA, cB), key=lambda pt: g.dist(pt, L))
    for c1, c2, Pt_x, lbl in [(cB, cC, D, "D"), (cC, cA, E, "E"), (cA, cB, F, "F")]:
        d.construct_intersection(
            g.pick_safe_click_on_circle(c1, [L, D, E, F], bounds=BOUNDS),
            g.pick_safe_click_on_circle(c2, [L, D, E, F], bounds=BOUNDS),
        )
        d.label_point(Pt_x, lbl)
    for U, V in [(D, E), (E, F), (F, D)]:
        d.construct_segment(U, V); d.style(color="orange", weight="thick")

    # Orthocenter H of ABC IS the center of circle DEF (of the same radius r)!
    d.invoke_tool("Orthocenter", A, B, C)
    H = g.orthocenter(A, B, C); d.label_point(H, "H")
    d.construct_circle(H, D); d.style(color="red", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_rev_ex68.png")
    A1 = g.circle_point_at_angle(L, r_c, -78)
    A2 = g.circle_point_at_angle(L, r_c, -135)
    d.drag_vertex(A, [A1, A2, A], step_dur=0.6)
    d.finish_problem("sketches/ch03/rev_ex68_johnsons_theorem_three_equal_circles.gsp")


def build_rev_69(d: GSPDriver) -> None:
    """Ch. III Rev Ex. 69: Parallels through Euler points P, Q, R to bisectors AI, BI, CI concur at K with KN || OI."""
    d.begin_problem("videos/ch03_rev_ex69_parallels_euler_pts_to_bisectors_KN_parallel_OI.mp4")
    A, B, C = _tri(d, (880, 300), (540, 1040), (1480, 990))
    d.invoke_tool("Circumcircle", A, B, C)
    O = g.circumcenter(A, B, C); d.label_point(O, "O")
    d.invoke_tool("Incircle", A, B, C)
    I = g.incenter(A, B, C); d.label_point(I, "I")
    d.invoke_tool("Orthocenter", A, B, C)
    H = g.orthocenter(A, B, C); d.label_point(H, "H")
    d.construct_segment(O, H); d.style(color="sky", weight="thin")
    N = g.midpoint(O, H); d.construct_midpoint(N, "N")

    # Euler points P, Q, R
    d.construct_segment(H, A); d.style(color="sky", weight="thin")
    d.construct_segment(H, B); d.style(color="sky", weight="thin")
    d.construct_segment(H, C); d.style(color="sky", weight="thin")
    P = g.midpoint(H, A); d.construct_midpoint(P, "P")
    Q = g.midpoint(H, B); d.construct_midpoint(Q, "Q")
    R = g.midpoint(H, C); d.construct_midpoint(R, "R")

    # Internal bisectors AI, BI, CI and parallels through P, Q, R concurring at K!
    d.construct_segment(A, I); d.style(color="green", weight="thin")
    d.construct_segment(B, I); d.style(color="green", weight="thin")
    d.construct_segment(C, I); d.style(color="green", weight="thin")
    d.construct_parallel(P, g.midpoint(A, I)); d.style(color="orange", weight="medium")
    d.construct_parallel(Q, g.midpoint(B, I)); d.style(color="orange", weight="medium")
    d.construct_parallel(R, g.midpoint(C, I)); d.style(color="orange", weight="medium")
    lp = g.parallel_line(P, g.Line(A, I)); lq = g.parallel_line(Q, g.Line(B, I))
    K = g.line_line_intersect(lp, lq)
    d.construct_intersection(g.pick_safe_click_on_line(lp, [P, K], bounds=BOUNDS),
                             g.pick_safe_click_on_line(lq, [Q, K], bounds=BOUNDS), "K")
    # Highlight OI and KN (parallel and 2:1!)
    d.construct_segment(O, I); d.style(color="red", weight="thick")
    d.construct_segment(N, K); d.style(color="red", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_rev_ex69.png")
    d.drag_vertex(A, [(1020, 290), (770, 350), A], step_dur=0.55)
    d.finish_problem("sketches/ch03/rev_ex69_parallels_euler_pts_to_bisectors_KN_parallel_OI.gsp")


def build_rev_70(d: GSPDriver) -> None:
    """Ch. III Rev Ex. 70: Nine-point center Na of IBC lies on internal bisector of <A' of complementary triangle A'B'C'."""
    d.begin_problem("videos/ch03_rev_ex70_ninepoint_center_IBC_on_bisector_Ap.mp4")
    A, B, C = _tri(d, (880, 290), (540, 1040), (1480, 990))
    d.invoke_tool("Incircle", A, B, C)
    I = g.incenter(A, B, C); d.label_point(I, "I")
    Ap = g.midpoint(B, C); d.construct_midpoint(Ap, "A'")
    Bp = g.midpoint(C, A); d.construct_midpoint(Bp, "B'")
    Cp = g.midpoint(A, B); d.construct_midpoint(Cp, "C'")
    for U, V in [(Ap, Bp), (Bp, Cp), (Cp, Ap)]:
        d.construct_segment(U, V); d.style(color="green", weight="medium")

    # Internal bisector of <B' A' C'
    d.construct_angle_bisector(Bp, Ap, Cp); d.style(color="red", weight="thick")
    # Nine-point circle of IBC -> center Na sits DEAD ON the red bisector of <A'!
    d.construct_segment(I, B); d.style(color="sky", weight="thin")
    d.construct_segment(I, C); d.style(color="sky", weight="thin")
    d.invoke_tool("Nine-Point Circle", I, B, C)
    Na = g.nine_point_circle(I, B, C).center
    d.label_point(Na, "Na")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_rev_ex70.png")
    d.drag_vertex(A, [(1020, 280), (760, 340), A], step_dur=0.55)
    d.finish_problem("sketches/ch03/rev_ex70_ninepoint_center_IBC_on_bisector_Ap.gsp")


def build_rev_71(d: GSPDriver) -> None:
    """Ch. III Rev Ex. 71: Nine-point circles of OHA, OHB, OHC have two points in common (N and second point K)."""
    d.begin_problem("videos/ch03_rev_ex71_ninepoint_circles_OHA_OHB_OHC_two_common_pts.mp4")
    A, B, C = _tri(d, (860, 290), (540, 1040), (1480, 990))
    d.invoke_tool("Circumcircle", A, B, C)
    O = g.circumcenter(A, B, C); d.label_point(O, "O")
    d.invoke_tool("Orthocenter", A, B, C)
    H = g.orthocenter(A, B, C); d.label_point(H, "H")
    d.construct_segment(O, H); d.style(color="purple", weight="thick")
    N = g.midpoint(O, H); d.construct_midpoint(N, "N")

    # Nine-point circles of OHA, OHB, OHC!
    d.invoke_tool("Nine-Point Circle", O, H, A)
    d.invoke_tool("Nine-Point Circle", O, H, B)
    d.invoke_tool("Nine-Point Circle", O, H, C)
    c1 = g.nine_point_circle(O, H, A)
    c2 = g.nine_point_circle(O, H, B)
    pts = g.circle_circle_intersect(c1, c2)
    K = max(pts, key=lambda pt: g.dist(pt, N))
    d.construct_intersection(
        g.pick_safe_click_on_circle(c1, [N, K], bounds=BOUNDS),
        g.pick_safe_click_on_circle(c2, [N, K], bounds=BOUNDS),
    )
    d.label_point(K, "K")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_rev_ex71.png")
    d.drag_vertex(A, [(1000, 280), (740, 340), A], step_dur=0.55)
    d.finish_problem("sketches/ch03/rev_ex71_ninepoint_circles_OHA_OHB_OHC_two_common_pts.gsp")


def build_rev_72(d: GSPDriver) -> None:
    """Ch. III Rev Ex. 72: Nine-point centers Na, Nb, Nc of AB'C', BC'A', CA'B' form tri homothetic to ABC (ratio 1:2, center N)."""
    d.begin_problem("videos/ch03_rev_ex72_ninepoint_centers_corner_tris_homothety_half.mp4")
    A, B, C = _tri(d, (900, 290), (540, 1040), (1480, 990))
    Ap = g.midpoint(B, C); d.construct_midpoint(Ap, "A'")
    Bp = g.midpoint(C, A); d.construct_midpoint(Bp, "B'")
    Cp = g.midpoint(A, B); d.construct_midpoint(Cp, "C'")
    for U, V in [(Ap, Bp), (Bp, Cp), (Cp, Ap)]:
        d.construct_segment(U, V); d.style(color="green", weight="medium")

    d.invoke_tool("Nine-Point Circle", A, Bp, Cp)
    d.invoke_tool("Nine-Point Circle", B, Cp, Ap)
    d.invoke_tool("Nine-Point Circle", C, Ap, Bp)
    Na = g.nine_point_circle(A, Bp, Cp).center; d.label_point(Na, "Na")
    Nb = g.nine_point_circle(B, Cp, Ap).center; d.label_point(Nb, "Nb")
    Nc = g.nine_point_circle(C, Ap, Bp).center; d.label_point(Nc, "Nc")
    for U, V in [(Na, Nb), (Nb, Nc), (Nc, Na)]:
        d.construct_segment(U, V); d.style(color="red", weight="thick")

    # Homothetic rays A-Na, B-Nb, C-Nc concur at the nine-point center N of ABC!
    d.construct_segment(A, Na); d.style(color="orange", pattern="dashed", weight="thin")
    d.construct_segment(B, Nb); d.style(color="orange", pattern="dashed", weight="thin")
    d.construct_segment(C, Nc); d.style(color="orange", pattern="dashed", weight="thin")
    d.invoke_tool("Nine-Point Circle", A, B, C)
    N = g.nine_point_circle(A, B, C).center; d.label_point(N, "N")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_rev_ex72.png")
    d.drag_vertex(A, [(1040, 280), (780, 340), A], step_dur=0.55)
    d.finish_problem("sketches/ch03/rev_ex72_ninepoint_centers_corner_tris_homothety_half.gsp")


ALL_BUILDERS = {
    "rev_49": build_rev_49,
    "rev_50": build_rev_50,
    "rev_51": build_rev_51,
    "rev_52": build_rev_52,
    "rev_53": build_rev_53,
    "rev_54": build_rev_54,
    "rev_55": build_rev_55,
    "rev_56": build_rev_56,
    "rev_57": build_rev_57,
    "rev_58": build_rev_58,
    "rev_59": build_rev_59,
    "rev_60": build_rev_60,
    "rev_61": build_rev_61,
    "rev_62": build_rev_62,
    "rev_63": build_rev_63,
    "rev_64": build_rev_64,
    "rev_65": build_rev_65,
    "rev_66": build_rev_66,
    "rev_67": build_rev_67,
    "rev_68": build_rev_68,
    "rev_69": build_rev_69,
    "rev_70": build_rev_70,
    "rev_71": build_rev_71,
    "rev_72": build_rev_72,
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

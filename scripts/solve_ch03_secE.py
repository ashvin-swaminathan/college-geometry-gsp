#!/usr/bin/env python3
"""
Chapter III — Section E: Altitudes (pp. 96–103, ALL 30 Exercises!)
  a. The Orthocenter §182 (pp. 96–97, Ex. 1–12)
  b. The Orthic Triangle §194 (p. 99, Ex. 1–6) & §200 (p. 101, Ex. 1–7)
  c. The Euler Line §205 (pp. 102–103, Ex. 1–5)
30 dynamic Euclidean constructions built live in Geometer's Sketchpad 5.11.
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


def _acute_tri(
    d: GSPDriver,
    A: g.Pt = (940, 320),
    B: g.Pt = (580, 1020),
    C: g.Pt = (1460, 980),
) -> tuple[g.Pt, g.Pt, g.Pt]:
    d.add_point(A, "A"); d.add_point(B, "B"); d.add_point(C, "C")
    for U, V in [(A, B), (B, C), (C, A)]:
        d.construct_segment(U, V); d.style(color="blue", pattern="solid", weight="thick")
    return A, B, C


def _orthic_and_H(d: GSPDriver, A: g.Pt, B: g.Pt, C: g.Pt) -> tuple[g.Pt, g.Pt, g.Pt, g.Pt]:
    """Invoke Orthocenter tool on A, B, C and return (H, D, E, F)."""
    d.invoke_tool("Orthocenter", A, B, C)
    H = g.orthocenter(A, B, C)
    D = g.Line(B, C).project(A)
    E = g.Line(C, A).project(B)
    F = g.Line(A, B).project(C)
    d.label_point(H, "H"); d.label_point(D, "D"); d.label_point(E, "E"); d.label_point(F, "F")
    return H, D, E, F


# ============================================================================
# §182 (pp. 96–97, Exercises 1–12 — The Orthocenter)
# ============================================================================

def build_s182_01(d: GSPDriver) -> None:
    """§182 Ex. 1: Construct triangle ABC given in position vertices B, C and orthocenter H."""
    d.begin_problem("videos/ch03_s182_ex01_given_B_C_H.mp4")
    B, C, H = (580, 1020), (1460, 980), (960, 740)
    d.add_point(B, "B"); d.add_point(C, "C"); d.add_point(H, "H")
    d.construct_segment(B, C); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_segment(B, H); d.style(color="green", pattern="solid", weight="medium")
    d.construct_segment(C, H); d.style(color="green", pattern="solid", weight="medium")

    # AB perp CH at B; AC perp BH at C -> intersection is A!
    d.construct_perp(B, g.midpoint(C, H)); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_perp(C, g.midpoint(B, H)); d.style(color="sky", pattern="solid", weight="thin")
    l_ab = g.perp_line(B, g.Line(C, H))
    l_ac = g.perp_line(C, g.Line(B, H))
    A = g.line_line_intersect(l_ab, l_ac)
    d.construct_intersection(g.midpoint(B, A), g.midpoint(C, A), "A")
    d.construct_segment(A, B); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_segment(C, A); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_segment(A, H); d.style(color="green", pattern="solid", weight="medium")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s182_ex01.png")
    d.drag_vertex(H, [(1060, 700), (860, 790), (960, 740)], step_dur=0.55)
    d.finish_problem("sketches/ch03/s182_ex01_given_B_C_H.gsp")


def build_s182_02(d: GSPDriver) -> None:
    """§182 Ex. 2: Construct triangle ABC given in position vertex A, orthocenter H, and midpoint A' of BC."""
    d.begin_problem("videos/ch03_s182_ex02_given_A_H_midBC.mp4")
    # K = reflect(H, A') is antipode of A on circumcircle -> O = mid(A, K) -> circle(O, A) n perp(A', AH) -> B, C!
    A, H, Ap = (920, 320), (920, 760), (1040, 960)
    d.add_point(A, "A"); d.add_point(H, "H"); d.add_point(Ap, "A'")
    d.construct_line(A, H); d.style(color="green", pattern="solid", weight="thin")
    d.construct_perp(Ap, g.midpoint(A, H)); d.style(color="sky", pattern="solid", weight="thin")
    l_bc = g.perp_line(Ap, g.Line(A, H))

    K = r.reflect_point_across_point(d, H, Ap, label="K")
    d.construct_segment(A, K); d.style(color="sky", pattern="solid", weight="thin")
    O = g.midpoint(A, K); d.construct_midpoint(O, "O")
    d.construct_circle(O, A); d.style(color="purple", pattern="solid", weight="medium")
    c_o = g.Circle(O, g.dist(O, A))

    bc = g.line_circle_intersect(l_bc, c_o)
    B = bc[0] if bc[0][0] < bc[1][0] else bc[1]
    C = bc[1] if B == bc[0] else bc[0]
    d.construct_intersection(g.pick_safe_click_on_line(l_bc, [Ap, B, C], bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_o, [O, A, K, B, C], bounds=BOUNDS))
    d.label_point(B, "B"); d.label_point(C, "C")
    for U, V in [(A, B), (B, C), (C, A)]:
        d.construct_segment(U, V); d.style(color="blue", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s182_ex02.png")
    d.drag_vertex(H, [(920, 680), (920, 820), (920, 760)], step_dur=0.55)
    d.finish_problem("sketches/ch03/s182_ex02_given_A_H_midBC.gsp")


def build_s182_03(d: GSPDriver) -> None:
    """§182 Ex. 3: Construct triangle ABC given foot D of altitude AD and midpoints B', C' of sides AC, AB."""
    d.begin_problem("videos/ch03_s182_ex03_given_alt_foot_two_midpoints.mp4")
    # B'C' || BC halfway between A and BC => A = reflect(D, line B'C')! Then B = reflect(A, C'), C = reflect(A, B')!
    D, Cp, Bp = (940, 1020), (760, 680), (1200, 660)
    d.add_point(D, "D"); d.add_point(Cp, "C'"); d.add_point(Bp, "B'")
    d.construct_line(Cp, Bp); d.style(color="green", pattern="solid", weight="medium")
    l_mid = g.Line(Cp, Bp)

    d.select_objects(g.midpoint(Cp, Bp)); d.transform("mark_mirror")
    d.select_objects(D); d.transform("reflect")
    d.show_labels(); d.rename_selected_label("A")
    proj = l_mid.project(D)
    A = (2.0 * proj[0] - D[0], 2.0 * proj[1] - D[1])
    B = r.reflect_point_across_point(d, A, Cp, label="B")
    C = r.reflect_point_across_point(d, A, Bp, label="C")
    for U, V in [(A, B), (B, C), (C, A)]:
        d.construct_segment(U, V); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_segment(A, D); d.style(color="red", pattern="solid", weight="medium")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s182_ex03.png")
    d.drag_vertex(D, [(1060, 1020), (820, 1020), (940, 1020)], step_dur=0.55)
    d.finish_problem("sketches/ch03/s182_ex03_given_alt_foot_two_midpoints.gsp")


def build_s182_04(d: GSPDriver) -> None:
    """§182 Ex. 4: Construct triangle ABC given feet E, F of altitudes to AC, AB and line l of base BC."""
    d.begin_problem("videos/ch03_s182_ex04_given_two_alt_feet_base_line.mp4")
    # Circle on diameter BC passes through E, F => center A' = l n perp_bis(E, F) -> circle(A', E) n l -> B, C -> A = BF n CE!
    L1, L2 = (420, 1040), (1660, 1040)
    F, E = (780, 640), (1240, 680)
    d.add_point(L1); d.add_point(L2); d.add_point(F, "F"); d.add_point(E, "E")
    d.construct_line(L1, L2); d.style(color="black", pattern="solid", weight="thin")
    l_bc = g.Line(L1, L2)

    d.invoke_tool("Perp Bisector", F, E)
    pb = g.perp_bisector(F, E)
    Ap = g.line_line_intersect(pb, l_bc)
    d.construct_intersection(g.pick_safe_click_on_line(pb, [F, E, Ap], bounds=BOUNDS),
                             g.pick_safe_click_on_line(l_bc, [L1, L2, Ap], bounds=BOUNDS), "A'")
    d.construct_circle(Ap, E); d.style(color="purple", pattern="solid", weight="medium")
    c_bc = g.Circle(Ap, g.dist(Ap, E))
    bc = g.line_circle_intersect(l_bc, c_bc)
    B = bc[0] if bc[0][0] < bc[1][0] else bc[1]
    C = bc[1] if B == bc[0] else bc[0]
    d.construct_intersection(g.pick_safe_click_on_line(l_bc, [L1, L2, Ap, B, C], bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_bc, [Ap, E, F, B, C], bounds=BOUNDS))
    d.label_point(B, "B"); d.label_point(C, "C")

    d.construct_line(B, F); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_line(C, E); d.style(color="sky", pattern="solid", weight="thin")
    A = g.line_line_intersect(g.Line(B, F), g.Line(C, E))
    d.construct_intersection(g.midpoint(F, A), g.midpoint(E, A), "A")
    for U, V in [(A, B), (B, C), (C, A)]:
        d.construct_segment(U, V); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_segment(B, E); d.style(color="green", pattern="solid", weight="medium")
    d.construct_segment(C, F); d.style(color="green", pattern="solid", weight="medium")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s182_ex04.png")
    d.drag_vertex(F, [(820, 610), (740, 680), (780, 640)], step_dur=0.55)
    d.finish_problem("sketches/ch03/s182_ex04_given_two_alt_feet_base_line.gsp")


def build_s182_05(d: GSPDriver) -> None:
    """§182 Ex. 5: Interior point P distances p, q, r to sides satisfy p/h_a + q/h_b + r/h_c = 1."""
    d.begin_problem("videos/ch03_s182_ex05_distance_altitude_ratios_sum_1.mp4")
    A, B, C = _acute_tri(d)
    H, D, E, F = _orthic_and_H(d, A, B, C)
    P = (1040, 760)
    d.add_point(P, "P")
    for (U, V, lbl) in [(B, C, "Pa"), (C, A, "Pb"), (A, B, "Pc")]:
        ft = g.Line(U, V).project(P)
        d.construct_perp(P, g.lerp(U, V, 0.25)); d.style(color="sky", pattern="solid", weight="thin")
        d.construct_intersection(g.midpoint(P, ft), g.lerp(U, V, 0.25), lbl)
        d.construct_segment(P, ft); d.style(color="red", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s182_ex05.png")
    d.drag_vertex(P, [(1120, 820), (880, 820), (1040, 760)], step_dur=0.55)
    d.finish_problem("sketches/ch03/s182_ex05_distance_altitude_ratios_sum_1.gsp")


def build_s182_06(d: GSPDriver) -> None:
    """§182 Ex. 6: Perpendiculars to sides at points D', E', F' isotomic to altitude feet D, E, F concur at reflect(H, O)."""
    d.begin_problem("videos/ch03_s182_ex06_isotomic_altitude_perps_concurrent.mp4")
    A, B, C = _acute_tri(d)
    H, D, E, F = _orthic_and_H(d, A, B, C)
    d.invoke_tool("Circumcircle", A, B, C)
    O = g.circumcircle(A, B, C).center; d.label_point(O, "O")

    Ap, Bp, Cp = g.midpoint(B, C), g.midpoint(C, A), g.midpoint(A, B)
    d.construct_midpoint(Ap); d.construct_midpoint(Bp); d.construct_midpoint(Cp)
    Dp = r.reflect_point_across_point(d, D, Ap, label="D'")
    Ep = r.reflect_point_across_point(d, E, Bp, label="E'")
    Fp = r.reflect_point_across_point(d, F, Cp, label="F'")

    d.construct_perp(Dp, g.lerp(B, C, 0.2)); d.style(color="red", pattern="solid", weight="thick")
    d.construct_perp(Ep, g.lerp(C, A, 0.2)); d.style(color="red", pattern="solid", weight="thick")
    d.construct_perp(Fp, g.lerp(A, B, 0.2)); d.style(color="red", pattern="solid", weight="thick")
    Q = (2.0 * O[0] - H[0], 2.0 * O[1] - H[1])
    d.construct_intersection(g.midpoint(Dp, Q), g.midpoint(Ep, Q), "Q")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s182_ex06.png")
    d.drag_vertex(A, [(1080, 310), (820, 360), (940, 320)], step_dur=0.55)
    d.finish_problem("sketches/ch03/s182_ex06_isotomic_altitude_perps_concurrent.gsp")


def build_s182_07(d: GSPDriver) -> None:
    """§182 Ex. 7: Constructing a triangle whose sides are the three altitudes h_a, h_b, h_c of triangle ABC."""
    d.begin_problem("videos/ch03_s182_ex07_triangle_of_altitudes.mp4")
    A, B, C = _acute_tri(d, A=(580, 340), B=(320, 960), C=(940, 920))
    H, D, E, F = _orthic_and_H(d, A, B, C)
    d.construct_segment(A, D); d.style(color="green", pattern="solid", weight="medium")
    d.construct_segment(B, E); d.style(color="purple", pattern="solid", weight="medium")
    d.construct_segment(C, F); d.style(color="red", pattern="solid", weight="medium")
    lha, lhb, lhc = g.dist(A, D), g.dist(B, E), g.dist(C, F)

    # Build the altitude triangle PQR with sides PQ = h_a, PR = h_b, QR = h_c on the right!
    P = (1140, 980)
    Pdir = (1820, 980)
    d.add_point(P, "P"); d.add_point(Pdir)
    d.construct_ray(P, Pdir); d.style(color="sky", pattern="solid", weight="thin")
    Q = r.lay_off_on_ray(d, P, Pdir, g.lerp(A, D, 0.25), lha, label="Q", hide_ray=True, hide_dir_pt=True, ray_already_exists=True)

    d.construct_circle_by_radius(P, g.lerp(B, E, 0.25)); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_circle_by_radius(Q, g.lerp(C, F, 0.25)); d.style(color="sky", pattern="solid", weight="thin")
    cp, cq = g.Circle(P, lhb), g.Circle(Q, lhc)
    r_pts = g.circle_circle_intersect(cp, cq)
    Rpt = r_pts[0] if r_pts[0][1] < r_pts[1][1] else r_pts[1]
    d.construct_intersection(g.pick_safe_click_on_circle(cp, [P, Q, r_pts[0], r_pts[1]], bounds=BOUNDS),
                             g.pick_safe_click_on_circle(cq, [P, Q, r_pts[0], r_pts[1]], bounds=BOUNDS))
    d.label_point(Rpt, "R")
    d.select_objects(g.pick_safe_click_on_circle(cp, [P, Q, r_pts[0], r_pts[1]], bounds=BOUNDS),
                     g.pick_safe_click_on_circle(cq, [P, Q, r_pts[0], r_pts[1]], bounds=BOUNDS))
    d.hide_selected()
    for U, V, col in [(P, Q, "green"), (P, Rpt, "purple"), (Q, Rpt, "red")]:
        d.construct_segment(U, V); d.style(color=col, pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s182_ex07.png")
    d.drag_vertex(A, [(640, 320), (520, 380), (580, 340)], step_dur=0.55)
    d.finish_problem("sketches/ch03/s182_ex07_triangle_of_altitudes.gsp")


def build_s182_08(d: GSPDriver) -> None:
    """§182 Ex. 8: Perp at H to HC meets circumcircle(HBC) in P => ABPH is a parallelogram."""
    d.begin_problem("videos/ch03_s182_ex08_perp_at_H_parallelogram_ABPH.mp4")
    A, B, C = _acute_tri(d, A=(840, 360), B=(560, 960), C=(1320, 920))
    H, D, E, F = _orthic_and_H(d, A, B, C)
    d.invoke_tool("Circumcircle", H, B, C)
    c_hbc = g.circumcircle(H, B, C)

    d.construct_perp(H, g.midpoint(C, H)); d.style(color="green", pattern="solid", weight="medium")
    l_hp = g.perp_line(H, g.Line(C, H))
    p_pts = g.line_circle_intersect(l_hp, c_hbc)
    P = p_pts[0] if g.dist(p_pts[0], H) > g.dist(p_pts[1], H) else p_pts[1]
    d.construct_intersection(g.pick_safe_click_on_line(l_hp, [H, C, P], bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_hbc, [c_hbc.center, H, B, C, P], bounds=BOUNDS))
    d.label_point(P, "P")
    # Bold red parallelogram A-B-P-H!
    for U, V in [(A, B), (B, P), (P, H), (H, A)]:
        d.construct_segment(U, V); d.style(color="red", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s182_ex08.png")
    d.drag_vertex(A, [(940, 340), (740, 400), (840, 360)], step_dur=0.55)
    d.finish_problem("sketches/ch03/s182_ex08_perp_at_H_parallelogram_ABPH.gsp")


def build_s182_09(d: GSPDriver) -> None:
    """§182 Ex. 9: Construct triangle ABC given h_b, h_c, m_a."""
    d.begin_problem("videos/ch03_s182_ex09_hb_hc_ma.mp4")
    # A' is at distances h_b/2 from AC and h_c/2 from AB! Semicircle on AA' = m_a meets (A', h_b/2) & (A', h_c/2)!
    hb1, hb2, hb_mid, lhb = r.add_given_segment(d, (210, 210), (630, 210), labels=("hb1", "hb2"))  # 420 -> half=210
    hc1, hc2, hc_mid, lhc = r.add_given_segment(d, (210, 280), (570, 280), labels=("hc1", "hc2"))  # 360 -> half=180
    m1, m2, m_mid, lma = r.add_given_segment(d, (210, 350), (610, 350), labels=("ma1", "ma2"))     # 400

    d.construct_midpoint(hb_mid); d.construct_segment(hb1, hb_mid); d.style(color="green", pattern="solid", weight="medium")
    d.construct_midpoint(hc_mid); d.construct_segment(hc1, hc_mid); d.style(color="purple", pattern="solid", weight="medium")
    hb_half = g.midpoint(hb1, hb_mid)
    hc_half = g.midpoint(hc1, hc_mid)

    # Vertical segment AA' = m_a at x = 1120 (A=(1120, 320), A'=(1120, 720), K=reflect(A, A')=(1120, 1120))
    A = (1120, 320)
    Adir = (1120, 1180)
    d.add_point(A, "A"); d.add_point(Adir)
    d.construct_ray(A, Adir); d.style(color="sky", pattern="solid", weight="thin")
    Ap = r.lay_off_on_ray(d, A, Adir, m_mid, lma, label="A'", hide_ray=True, hide_dir_pt=True, ray_already_exists=True)
    d.construct_segment(A, Ap); d.style(color="green", pattern="solid", weight="medium")
    M = g.midpoint(A, Ap); d.construct_midpoint(M)
    d.construct_circle(M, A); d.style(color="sky", pattern="solid", weight="thin")
    c_m = g.Circle(M, lma / 2.0)

    # Circle(A', h_b/2) meets c_m on RIGHT at E1 (line AE1 = AC); circle(A', h_c/2) meets c_m on LEFT at F1 (line AF1 = AB)!
    d.construct_circle_by_radius(Ap, hb_half); d.style(color="sky", pattern="solid", weight="thin")
    c_b = g.Circle(Ap, lhb / 2.0)
    e_pts = g.circle_circle_intersect(c_m, c_b)
    E1 = e_pts[0] if e_pts[0][0] > e_pts[1][0] else e_pts[1]
    d.construct_intersection(g.pick_safe_click_on_circle(c_m, [A, Ap, M, e_pts[0], e_pts[1]], bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_b, [A, Ap, e_pts[0], e_pts[1]], bounds=BOUNDS))
    d.label_point(E1, "E1")
    d.select_objects(g.pick_safe_click_on_circle(c_b, [A, Ap, e_pts[0], e_pts[1]], bounds=BOUNDS)); d.hide_selected()

    d.construct_circle_by_radius(Ap, hc_half); d.style(color="sky", pattern="solid", weight="thin")
    c_c = g.Circle(Ap, lhc / 2.0)
    f_pts = g.circle_circle_intersect(c_m, c_c)
    F1 = f_pts[0] if f_pts[0][0] < f_pts[1][0] else f_pts[1]
    d.construct_intersection(g.pick_safe_click_on_circle(c_m, [A, Ap, M, E1, f_pts[0], f_pts[1]], bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_c, [A, Ap, f_pts[0], f_pts[1]], bounds=BOUNDS))
    d.label_point(F1, "F1")
    d.select_objects(g.pick_safe_click_on_circle(c_c, [A, Ap, f_pts[0], f_pts[1]], bounds=BOUNDS)); d.hide_selected()

    d.construct_line(A, F1); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_line(A, E1); d.style(color="sky", pattern="solid", weight="thin")
    l_ab, l_ac = g.Line(A, F1), g.Line(A, E1)

    # K = reflect(A, A') -> parallels to AB, AC through K meet AC at C and AB at B!
    K = r.reflect_point_across_point(d, A, Ap, label="K")
    d.construct_parallel(K, g.midpoint(A, F1)); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_parallel(K, g.midpoint(A, E1)); d.style(color="sky", pattern="solid", weight="thin")
    p_c = g.parallel_line(K, l_ab)
    p_b = g.parallel_line(K, l_ac)
    C = g.line_line_intersect(p_c, l_ac)
    B = g.line_line_intersect(p_b, l_ab)
    avoid = [A, Ap, M, E1, F1, K, B, C]
    d.construct_intersection(g.pick_safe_click_on_line(p_c, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_line(l_ac, avoid, bounds=BOUNDS), "C")
    d.construct_intersection(g.pick_safe_click_on_line(p_b, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_line(l_ab, avoid, bounds=BOUNDS), "B")
    for U, V in [(A, B), (B, C), (C, A)]:
        d.construct_segment(U, V); d.style(color="blue", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s182_ex09.png")
    d.drag_vertex(hb2, [(670, 210), (590, 210), (630, 210)], step_dur=0.55)
    d.finish_problem("sketches/ch03/s182_ex09_hb_hc_ma.gsp")


def build_s182_10(d: GSPDriver) -> None:
    """§182 Ex. 10: Construct triangle ABC given h_a, m_a, h_b."""
    d.begin_problem("videos/ch03_s182_ex10_ha_ma_hb.mp4")
    ha1, ha2, ha_mid, lha = r.add_given_segment(d, (210, 210), (590, 210), labels=("ha1", "ha2"))  # 380
    m1, m2, m_mid, lma = r.add_given_segment(d, (210, 280), (640, 280), labels=("ma1", "ma2"))     # 430
    hb1, hb2, hb_mid, lhb = r.add_given_segment(d, (210, 350), (630, 350), labels=("hb1", "hb2"))  # 420 -> half=210

    d.construct_midpoint(hb_mid); d.construct_segment(hb1, hb_mid); d.style(color="green", pattern="solid", weight="medium")
    hb_half = g.midpoint(hb1, hb_mid)

    # Horizontal line BC at y = 1040, foot D=(920, 1040), A above D at height h_a, circle(A, m_a) meets BC at A'!
    D = (920, 1040)
    Ddir = (1680, 1040)
    d.add_point(D, "D"); d.add_point(Ddir)
    d.construct_line(D, Ddir); d.style(color="sky", pattern="solid", weight="thin")
    l_bc = g.Line(D, Ddir)
    d.construct_perp(D, g.midpoint(D, Ddir)); d.style(color="sky", pattern="solid", weight="thin")
    l_ad = g.perp_line(D, l_bc)
    A = (D[0], D[1] - lha)
    d.construct_circle_by_radius(D, ha_mid); d.style(color="sky", pattern="solid", weight="thin")
    c_ha = g.Circle(D, lha)
    d.construct_intersection(g.pick_safe_click_on_line(l_ad, [D, Ddir, A], bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_ha, [D, Ddir, A], bounds=BOUNDS))
    d.label_point(A, "A")
    d.select_objects(g.pick_safe_click_on_circle(c_ha, [D, Ddir, A], bounds=BOUNDS)); d.hide_selected()

    d.construct_circle_by_radius(A, m_mid); d.style(color="sky", pattern="solid", weight="thin")
    c_ma = g.Circle(A, lma)
    ap_pts = g.line_circle_intersect(l_bc, c_ma)
    Ap = ap_pts[0] if ap_pts[0][0] > ap_pts[1][0] else ap_pts[1]
    d.construct_intersection(g.pick_safe_click_on_line(l_bc, [D, Ddir, ap_pts[0], ap_pts[1]], bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_ma, [A, D, ap_pts[0], ap_pts[1]], bounds=BOUNDS))
    d.label_point(Ap, "A'")
    d.select_objects(g.pick_safe_click_on_circle(c_ma, [A, D, ap_pts[0], ap_pts[1]], bounds=BOUNDS)); d.hide_selected()

    # Circle on diameter AA' meets circle(A', h_b/2) at E1 -> line AE1 meets BC at C -> B = reflect(C, A')!
    d.construct_segment(A, Ap); d.style(color="green", pattern="solid", weight="medium")
    M = g.midpoint(A, Ap); d.construct_midpoint(M)
    d.construct_circle(M, A); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_circle_by_radius(Ap, hb_half); d.style(color="sky", pattern="solid", weight="thin")
    c_m, c_b = g.Circle(M, lma / 2.0), g.Circle(Ap, lhb / 2.0)
    e_pts = g.circle_circle_intersect(c_m, c_b)
    E1 = e_pts[0] if e_pts[0][0] > e_pts[1][0] else e_pts[1]
    d.construct_intersection(g.pick_safe_click_on_circle(c_m, [A, Ap, M, e_pts[0], e_pts[1]], bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_b, [A, Ap, e_pts[0], e_pts[1]], bounds=BOUNDS))
    d.label_point(E1, "E1")
    d.select_objects(g.pick_safe_click_on_circle(c_b, [A, Ap, e_pts[0], e_pts[1]], bounds=BOUNDS)); d.hide_selected()

    d.construct_line(A, E1); d.style(color="sky", pattern="solid", weight="thin")
    l_ac = g.Line(A, E1)
    C = g.line_line_intersect(l_ac, l_bc)
    d.construct_intersection(g.midpoint(E1, C), g.pick_safe_click_on_line(l_bc, [D, Ddir, Ap, C], bounds=BOUNDS), "C")
    B = r.reflect_point_across_point(d, C, Ap, label="B")
    for U, V in [(A, B), (B, C), (C, A)]:
        d.construct_segment(U, V); d.style(color="blue", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s182_ex10.png")
    d.drag_vertex(hb2, [(670, 350), (590, 350), (630, 350)], step_dur=0.55)
    d.finish_problem("sketches/ch03/s182_ex10_ha_ma_hb.gsp")


def build_s182_11(d: GSPDriver) -> None:
    """§182 Ex. 11: Locus of orthocenter H of variable triangle with fixed base BC and constant angle A."""
    d.begin_problem("videos/ch03_s182_ex11_locus_orthocenter_fixed_base_angle.mp4")
    O = (1020, 620)
    R = 260.0
    Rpt = (O[0] + R, O[1])
    d.add_point(O, "O"); d.add_point(Rpt)
    d.construct_circle(O, Rpt); d.style(color="purple", pattern="solid", weight="medium")
    c_o = g.Circle(O, R)

    B, C, A = c_o.point_at_angle(142.0), c_o.point_at_angle(38.0), c_o.point_at_angle(-115.0)
    d.add_point(B, "B"); d.add_point(C, "C"); d.add_point(A, "A")
    for U, V in [(A, B), (B, C), (C, A)]:
        d.construct_segment(U, V); d.style(color="blue", pattern="solid", weight="thick")
    H, D, E, F = _orthic_and_H(d, A, B, C)

    # Dynamic locus of H as A moves around circumcircle (O, R) -> congruent reflected circle!
    d.select_objects(H, A); d.construct("locus"); d.style(color="red", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s182_ex11.png")
    d.drag_vertex(A, [c_o.point_at_angle(-65.0), c_o.point_at_angle(-145.0), A], step_dur=0.6)
    d.finish_problem("sketches/ch03/s182_ex11_locus_orthocenter_fixed_base_angle.gsp")


def build_s182_12(d: GSPDriver) -> None:
    """§182 Ex. 12: Line through M and inaccessible intersection of lines p, q via orthocenter construction."""
    d.begin_problem("videos/ch03_s182_ex12_inaccessible_intersection_orthocenter.mp4")
    P1, P2 = (420, 460), (1460, 660)
    Q1, Q2 = (420, 1080), (1460, 860)
    M = (880, 780)
    d.add_point(P1); d.add_point(P2); d.add_point(Q1); d.add_point(Q2); d.add_point(M, "M")
    d.construct_line(P1, P2); d.style(color="black", pattern="solid", weight="thick")
    d.construct_line(Q1, Q2); d.style(color="black", pattern="solid", weight="thick")
    lp, lq = g.Line(P1, P2), g.Line(Q1, Q2)

    # Drop u perp p from M -> intersects q at Uq; drop v perp q from M -> intersects p at Pv!
    d.construct_perp(M, g.midpoint(P1, P2)); d.style(color="green", pattern="solid", weight="medium")
    d.construct_perp(M, g.midpoint(Q1, Q2)); d.style(color="green", pattern="solid", weight="medium")
    lu, lv = g.perp_line(M, lp), g.perp_line(M, lq)
    Uq = g.line_line_intersect(lu, lq)
    Pv = g.line_line_intersect(lv, lp)
    d.construct_intersection(g.midpoint(M, Uq), g.midpoint(Q1, Q2), "Uq")
    d.construct_intersection(g.midpoint(M, Pv), g.midpoint(P1, P2), "Pv")

    d.construct_segment(Uq, Pv); d.style(color="purple", pattern="solid", weight="medium")
    # Perp from M to line (Uq, Pv) passes dead-center through p n q (since M is orthocenter of (p n q, Uq, Pv)!)
    d.construct_perp(M, g.midpoint(Uq, Pv)); d.style(color="red", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s182_ex12.png")
    d.drag_vertex(M, [(980, 740), (760, 820), (880, 780)], step_dur=0.55)
    d.finish_problem("sketches/ch03/s182_ex12_inaccessible_intersection_orthocenter.gsp")


# ============================================================================
# §194 (p. 99, Exercises 1–6 — The Orthic Triangle)
# ============================================================================

def build_s194_01(d: GSPDriver) -> None:
    """§194 Ex. 1: Side EF of orthic triangle is perpendicular to circumradius OA (and FD perp OB, DE perp OC)."""
    d.begin_problem("videos/ch03_s194_ex01_orthic_sides_perp_circumradii.mp4")
    A, B, C = _acute_tri(d)
    H, D, E, F = _orthic_and_H(d, A, B, C)
    d.invoke_tool("Circumcircle", A, B, C)
    O = g.circumcircle(A, B, C).center; d.label_point(O, "O")
    for U, V in [(D, E), (E, F), (F, D)]:
        d.construct_segment(U, V); d.style(color="red", pattern="solid", weight="thick")
    for V in (A, B, C):
        d.construct_segment(O, V); d.style(color="green", pattern="solid", weight="medium")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s194_ex01.png")
    d.drag_vertex(A, [(1080, 310), (800, 370), (940, 320)], step_dur=0.55)
    d.finish_problem("sketches/ch03/s194_ex01_orthic_sides_perp_circumradii.gsp")


def build_s194_02(d: GSPDriver) -> None:
    """§194 Ex. 2: Symmetrics of altitude foot D wrt AB, AC lie on line EF (with Dc-Db = perimeter(DEF)!)."""
    d.begin_problem("videos/ch03_s194_ex02_alt_foot_symmetrics_collinear_EF.mp4")
    A, B, C = _acute_tri(d, A=(980, 380), B=(640, 1020), C=(1420, 980))
    H, D, E, F = _orthic_and_H(d, A, B, C)
    for U, V in [(D, E), (E, F), (F, D)]:
        d.construct_segment(U, V); d.style(color="green", pattern="solid", weight="thick")

    # Reflect D across AB -> Dc; reflect D across AC -> Db!
    d.select_objects(g.lerp(A, B, 0.2)); d.transform("mark_mirror")
    d.select_objects(D); d.transform("reflect"); d.show_labels(); d.rename_selected_label("Dc")
    p_ab = g.Line(A, B).project(D)
    Dc = (2 * p_ab[0] - D[0], 2 * p_ab[1] - D[1])

    d.select_objects(g.lerp(A, C, 0.2)); d.transform("mark_mirror")
    d.select_objects(D); d.transform("reflect"); d.show_labels(); d.rename_selected_label("Db")
    p_ac = g.Line(A, C).project(D)
    Db = (2 * p_ac[0] - D[0], 2 * p_ac[1] - D[1])

    # Segment Dc-Db passes dead-center through BOTH F and E!!
    d.construct_segment(Dc, Db); d.style(color="red", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s194_ex02.png")
    d.drag_vertex(A, [(1080, 360), (860, 420), (980, 380)], step_dur=0.55)
    d.finish_problem("sketches/ch03/s194_ex02_alt_foot_symmetrics_collinear_EF.gsp")


def build_s194_03(d: GSPDriver) -> None:
    """§194 Ex. 3: Construct triangle ABC given in position its orthic triangle DEF (external bisectors of DEF!)."""
    d.begin_problem("videos/ch03_s194_ex03_construct_from_orthic_triangle.mp4")
    D, E, F = (980, 960), (1140, 720), (820, 760)
    d.add_point(D, "D"); d.add_point(E, "E"); d.add_point(F, "F")
    for U, V in [(D, E), (E, F), (F, D)]:
        d.construct_segment(U, V); d.style(color="red", pattern="solid", weight="thick")

    # Internal bisectors of D, E, F (meet at H!) -> external bisectors (perps at D, E, F) form triangle ABC!
    ext = []
    for (V, U, W) in [(D, E, F), (E, F, D), (F, D, E)]:
        d.construct_angle_bisector(U, V, W); d.style(color="green", pattern="solid", weight="thin")
        lb = g.angle_bisector(U, V, W)
        d.construct_perp(V, g.pick_safe_click_on_line(lb, [D, E, F], bounds=BOUNDS)); d.style(color="sky", pattern="solid", weight="thin")
        ext.append(g.perp_line(V, lb))
    l_bc, l_ca, l_ab = ext
    A = g.line_line_intersect(l_ca, l_ab)
    B = g.line_line_intersect(l_ab, l_bc)
    C = g.line_line_intersect(l_bc, l_ca)
    avoid = [D, E, F, A, B, C]
    for (l1, l2, lbl) in [(l_ca, l_ab, "A"), (l_ab, l_bc, "B"), (l_bc, l_ca, "C")]:
        d.construct_intersection(g.pick_safe_click_on_line(l1, avoid, bounds=BOUNDS),
                                 g.pick_safe_click_on_line(l2, avoid, bounds=BOUNDS), lbl)
    for U, V in [(A, B), (B, C), (C, A)]:
        d.construct_segment(U, V); d.style(color="blue", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s194_ex03.png")
    d.drag_vertex(E, [(1180, 690), (1100, 750), (1140, 720)], step_dur=0.55)
    d.finish_problem("sketches/ch03/s194_ex03_construct_from_orthic_triangle.gsp")


def build_s194_04(d: GSPDriver) -> None:
    """§194 Ex. 4: Projections of B and C onto orthic side EF (and circumcenter O -> perp from A to EF)."""
    d.begin_problem("videos/ch03_s194_ex04_orthic_projections_perps_circumcenter.mp4")
    A, B, C = _acute_tri(d)
    H, D, E, F = _orthic_and_H(d, A, B, C)
    d.construct_line(E, F); d.style(color="red", pattern="solid", weight="thick")
    l_ef = g.Line(E, F)
    # Projections P, Q of B, C onto line EF (showing PE = QF since midpoint A' of BC projects to midpoint of EF!)
    P = l_ef.project(B)
    Q = l_ef.project(C)
    d.construct_perp(B, g.midpoint(E, F)); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_intersection(g.midpoint(B, P), g.pick_safe_click_on_line(l_ef, [E, F, P, Q], bounds=BOUNDS), "P")
    d.construct_perp(C, g.midpoint(E, F)); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_intersection(g.midpoint(C, Q), g.pick_safe_click_on_line(l_ef, [E, F, P, Q], bounds=BOUNDS), "Q")
    d.construct_segment(B, P); d.style(color="green", pattern="solid", weight="medium")
    d.construct_segment(C, Q); d.style(color="green", pattern="solid", weight="medium")
    Ap = g.midpoint(B, C); d.construct_midpoint(Ap, "A'")
    M = l_ef.project(Ap)
    d.construct_perp(Ap, g.midpoint(E, F)); d.style(color="purple", pattern="solid", weight="medium")
    d.construct_intersection(g.midpoint(Ap, M), g.midpoint(E, F), "M")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s194_ex04.png")
    d.drag_vertex(A, [(1060, 310), (820, 360), (940, 320)], step_dur=0.55)
    d.finish_problem("sketches/ch03/s194_ex04_orthic_projections_perps_circumcenter.gsp")


def build_s194_05(d: GSPDriver) -> None:
    """§194 Ex. 5: Projections of altitude foot D onto the other two sides AB, AC and altitudes BE, CF are 4 collinear points!"""
    d.begin_problem("videos/ch03_s194_ex05_four_collinear_projections_of_D.mp4")
    A, B, C = _acute_tri(d)
    H, D, E, F = _orthic_and_H(d, A, B, C)
    # 4 projections of D onto AB, CF, BE, AC -> P1, P2, P3, P4 ALL lie on a single straight line (parallel to EF)!
    P1 = g.Line(A, B).project(D)
    P2 = g.Line(C, F).project(D)
    P3 = g.Line(B, E).project(D)
    P4 = g.Line(A, C).project(D)
    for (U, V, ft, lbl) in [(A, B, P1, "P1"), (C, F, P2, "P2"), (B, E, P3, "P3"), (A, C, P4, "P4")]:
        d.construct_perp(D, g.lerp(U, V, 0.25)); d.style(color="sky", pattern="solid", weight="thin")
        d.construct_intersection(g.midpoint(D, ft), g.lerp(U, V, 0.25), lbl)
        d.construct_segment(D, ft); d.style(color="green", pattern="solid", weight="thin")
    # Bold red line P1-P4 passes dead-center through P2 and P3!
    d.construct_segment(P1, P4); d.style(color="red", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s194_ex05.png")
    d.drag_vertex(A, [(1080, 310), (800, 370), (940, 320)], step_dur=0.55)
    d.finish_problem("sketches/ch03/s194_ex05_four_collinear_projections_of_D.gsp")


def build_s194_06(d: GSPDriver) -> None:
    """§194 Ex. 6: Perimeter of orthic triangle DEF equals 2S/R (and triangles OEF, OFD, ODE cover ABC!)."""
    d.begin_problem("videos/ch03_s194_ex06_orthic_perimeter_2S_over_R.mp4")
    A, B, C = _acute_tri(d)
    H, D, E, F = _orthic_and_H(d, A, B, C)
    d.invoke_tool("Circumcircle", A, B, C)
    O = g.circumcircle(A, B, C).center; d.label_point(O, "O")
    # Quadrilaterals AEOF, BFOD, CDOE have diagonals OA perp EF, OB perp FD, OC perp DE =>
    # 2*Area(ABC) = R*(EF + FD + DE) => EF + FD + DE = 2S / R!
    for U, V in [(D, E), (E, F), (F, D)]:
        d.construct_segment(U, V); d.style(color="red", pattern="solid", weight="thick")
    for V in (A, B, C):
        d.construct_segment(O, V); d.style(color="purple", pattern="solid", weight="thick")
    for P in (D, E, F):
        d.construct_segment(O, P); d.style(color="green", pattern="solid", weight="thin")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s194_ex06.png")
    d.drag_vertex(A, [(1080, 310), (800, 370), (940, 320)], step_dur=0.55)
    d.finish_problem("sketches/ch03/s194_ex06_orthic_perimeter_2S_over_R.gsp")


# ============================================================================
# §200 (p. 101, Exercises 1–7 — Orthic Triangle & Circumcircle)
# ============================================================================

def build_s200_01(d: GSPDriver) -> None:
    """§200 Ex. 1: Circumcircles of HBC, HCA, HAB are congruent to circumcircle (O) of ABC."""
    d.begin_problem("videos/ch03_s200_ex01_congruent_orthocentric_circumcircles.mp4")
    A, B, C = _acute_tri(d, A=(980, 520), B=(720, 940), C=(1280, 910))
    H, D, E, F = _orthic_and_H(d, A, B, C)
    d.invoke_tool("Circumcircle", A, B, C)
    d.invoke_tool("Circumcircle", H, B, C)
    d.invoke_tool("Circumcircle", H, C, A)
    d.invoke_tool("Circumcircle", H, A, B)

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s200_ex01.png")
    d.drag_vertex(A, [(1060, 500), (900, 560), (980, 520)], step_dur=0.55)
    d.finish_problem("sketches/ch03/s200_ex01_congruent_orthocentric_circumcircles.gsp")


def build_s200_02(d: GSPDriver) -> None:
    """§200 Ex. 2: Centers Oa, Ob, Oc of circles (HBC), (HCA), (HAB) form triangle symmetric to ABC across N."""
    d.begin_problem("videos/ch03_s200_ex02_three_circumcenters_symmetric_ABC.mp4")
    A, B, C = _acute_tri(d, A=(980, 480), B=(700, 960), C=(1320, 920))
    H, D, E, F = _orthic_and_H(d, A, B, C)
    d.invoke_tool("Circumcircle", A, B, C); O = g.circumcircle(A, B, C).center; d.label_point(O, "O")
    d.invoke_tool("Nine-Point Circle", A, B, C); N = g.nine_point_circle(A, B, C).center; d.label_point(N, "N")

    # Centers Oa, Ob, Oc are reflections of O across BC, CA, AB (equivalently reflections of A, B, C across N)!
    Oa = r.reflect_point_across_point(d, A, N, label="Oa")
    Ob = r.reflect_point_across_point(d, B, N, label="Ob")
    Oc = r.reflect_point_across_point(d, C, N, label="Oc")
    for U, V in [(Oa, Ob), (Ob, Oc), (Oc, Oa)]:
        d.construct_segment(U, V); d.style(color="red", pattern="solid", weight="thick")
    for U, V in [(A, Oa), (B, Ob), (C, Oc)]:
        d.construct_segment(U, V); d.style(color="green", pattern="solid", weight="thin")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s200_ex02.png")
    d.drag_vertex(A, [(1060, 460), (900, 520), (980, 480)], step_dur=0.55)
    d.finish_problem("sketches/ch03/s200_ex02_three_circumcenters_symmetric_ABC.gsp")


def build_s200_03(d: GSPDriver) -> None:
    """§200 Ex. 3: O is the orthocenter and H is the circumcenter of triangle Oa Ob Oc."""
    d.begin_problem("videos/ch03_s200_ex03_O_orthocenter_H_circumcenter_OaObOc.mp4")
    A, B, C = _acute_tri(d, A=(980, 480), B=(700, 960), C=(1320, 920))
    H, D, E, F = _orthic_and_H(d, A, B, C)
    d.invoke_tool("Circumcircle", A, B, C); O = g.circumcircle(A, B, C).center; d.label_point(O, "O")
    d.construct_segment(O, H); d.style(color="sky", pattern="solid", weight="thin")
    N = g.midpoint(O, H); d.construct_midpoint(N, "N")
    Oa = r.reflect_point_across_point(d, A, N, label="Oa")
    Ob = r.reflect_point_across_point(d, B, N, label="Ob")
    Oc = r.reflect_point_across_point(d, C, N, label="Oc")
    for U, V in [(Oa, Ob), (Ob, Oc), (Oc, Oa)]:
        d.construct_segment(U, V); d.style(color="red", pattern="solid", weight="thick")
    # Circle (H, Oa) passes through Ob and Oc (H = circumcenter of OaObOc!); altitudes from Oa, Ob, Oc concur at O!
    d.construct_circle(H, Oa); d.style(color="purple", pattern="solid", weight="medium")
    d.invoke_tool("Orthocenter", Oa, Ob, Oc)

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s200_ex03.png")
    d.drag_vertex(A, [(1060, 460), (900, 520), (980, 480)], step_dur=0.55)
    d.finish_problem("sketches/ch03/s200_ex03_O_orthocenter_H_circumcenter_OaObOc.gsp")


def build_s200_04(d: GSPDriver) -> None:
    """§200 Ex. 4: Construct triangle ABC given in position vertex A, circumcenter O, and orthocenter H."""
    d.begin_problem("videos/ch03_s200_ex04_given_A_O_H.mp4")
    # K = reflect(A, O) is antipode of A -> A' = midpoint(H, K) is midpoint of BC -> perp to OA' at A' meets (O, A) at B, C!
    A, O, H = (920, 360), (1020, 740), (940, 860)
    d.add_point(A, "A"); d.add_point(O, "O"); d.add_point(H, "H")
    d.construct_circle(O, A); d.style(color="purple", pattern="solid", weight="medium")
    c_o = g.Circle(O, g.dist(O, A))

    K = r.reflect_point_across_point(d, A, O, label="K")
    d.construct_segment(H, K); d.style(color="green", pattern="solid", weight="medium")
    Ap = g.midpoint(H, K); d.construct_midpoint(Ap, "A'")
    d.construct_segment(O, Ap); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_perp(Ap, g.midpoint(O, Ap)); d.style(color="sky", pattern="solid", weight="thin")
    l_bc = g.perp_line(Ap, g.Line(O, Ap))
    bc = g.line_circle_intersect(l_bc, c_o)
    B = bc[0] if bc[0][0] < bc[1][0] else bc[1]
    C = bc[1] if B == bc[0] else bc[0]
    d.construct_intersection(g.pick_safe_click_on_line(l_bc, [Ap, B, C], bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_o, [O, A, K, B, C], bounds=BOUNDS))
    d.label_point(B, "B"); d.label_point(C, "C")
    for U, V in [(A, B), (B, C), (C, A)]:
        d.construct_segment(U, V); d.style(color="blue", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s200_ex04.png")
    d.drag_vertex(H, [(1000, 840), (880, 890), (940, 860)], step_dur=0.55)
    d.finish_problem("sketches/ch03/s200_ex04_given_A_O_H.gsp")


def build_s200_05(d: GSPDriver) -> None:
    """§200 Ex. 5: Construct triangle ABC given in position Oa, Ob, Oc (centers of (HBC), (HCA), (HAB))."""
    d.begin_problem("videos/ch03_s200_ex05_given_Oa_Ob_Oc.mp4")
    # H = circumcenter(Oa, Ob, Oc), O = orthocenter(Oa, Ob, Oc), N = mid(O, H) -> reflect Oa, Ob, Oc across N -> A, B, C!
    Oa, Ob, Oc = (1060, 1040), (1380, 520), (680, 560)
    d.add_point(Oa, "Oa"); d.add_point(Ob, "Ob"); d.add_point(Oc, "Oc")
    for U, V in [(Oa, Ob), (Ob, Oc), (Oc, Oa)]:
        d.construct_segment(U, V); d.style(color="purple", pattern="solid", weight="medium")
    d.invoke_tool("Circumcircle", Oa, Ob, Oc); H = g.circumcircle(Oa, Ob, Oc).center; d.label_point(H, "H")
    d.invoke_tool("Orthocenter", Oa, Ob, Oc); O = g.orthocenter(Oa, Ob, Oc); d.label_point(O, "O")
    d.construct_segment(O, H); d.style(color="green", pattern="solid", weight="medium")
    N = g.midpoint(O, H); d.construct_midpoint(N, "N")

    A = r.reflect_point_across_point(d, Oa, N, label="A")
    B = r.reflect_point_across_point(d, Ob, N, label="B")
    C = r.reflect_point_across_point(d, Oc, N, label="C")
    for U, V in [(A, B), (B, C), (C, A)]:
        d.construct_segment(U, V); d.style(color="blue", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s200_ex05.png")
    d.drag_vertex(Oa, [(1160, 1020), (960, 1050), (1060, 1040)], step_dur=0.55)
    d.finish_problem("sketches/ch03/s200_ex05_given_Oa_Ob_Oc.gsp")


def build_s200_06(d: GSPDriver) -> None:
    """§200 Ex. 6: Identity AH^2 + BC^2 = 4 R^2 (via right triangle A-B-K where BK = AH and AK = 2R!)."""
    d.begin_problem("videos/ch03_s200_ex06_AH2_plus_BC2_equals_4R2.mp4")
    A, B, C = _acute_tri(d)
    H, D, E, F = _orthic_and_H(d, A, B, C)
    d.invoke_tool("Circumcircle", A, B, C)
    O = g.circumcircle(A, B, C).center; d.label_point(O, "O")
    K = r.reflect_point_across_point(d, A, O, label="K")
    # Right triangle C-B-K has hyp CK = ? No: right triangle A-C-K? Wait: B-C-K has angle BCK = 90 - ...
    # Actually: BK = CH and CK = BH, wait: antipode K of B gives angle BCK = 90 deg and CK = AH!
    Kb = r.reflect_point_across_point(d, B, O, label="K'")
    d.construct_segment(B, Kb); d.style(color="purple", pattern="solid", weight="thick")   # 2R!
    d.construct_segment(C, Kb); d.style(color="red", pattern="solid", weight="thick")      # = AH!
    d.construct_segment(A, H); d.style(color="red", pattern="solid", weight="thick")       # AH!
    d.construct_segment(A, Kb); d.style(color="green", pattern="solid", weight="thin")     # parallelogram AHC K'!

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s200_ex06.png")
    d.drag_vertex(A, [(1080, 310), (800, 370), (940, 320)], step_dur=0.55)
    d.finish_problem("sketches/ch03/s200_ex06_AH2_plus_BC2_equals_4R2.gsp")


def build_s200_07(d: GSPDriver) -> None:
    """§200 Ex. 7: Power of orthocenter: AH*HD = BH*HE = CH*HF (and reflections of H lie on circumcircle!)."""
    d.begin_problem("videos/ch03_s200_ex07_orthocenter_altitude_products.mp4")
    A, B, C = _acute_tri(d)
    H, D, E, F = _orthic_and_H(d, A, B, C)
    d.invoke_tool("Circumcircle", A, B, C)
    # Reflect H across D, E, F -> Ha, Hb, Hc ALL lie on circumcircle (O)!
    Ha = r.reflect_point_across_point(d, H, D, label="Ha")
    Hb = r.reflect_point_across_point(d, H, E, label="Hb")
    Hc = r.reflect_point_across_point(d, H, F, label="Hc")
    d.construct_segment(A, Ha); d.style(color="red", pattern="solid", weight="thick")
    d.construct_segment(B, Hb); d.style(color="green", pattern="solid", weight="thick")
    d.construct_segment(C, Hc); d.style(color="purple", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s200_ex07.png")
    d.drag_vertex(A, [(1080, 310), (800, 370), (940, 320)], step_dur=0.55)
    d.finish_problem("sketches/ch03/s200_ex07_orthocenter_altitude_products.gsp")


# ============================================================================
# §205 (pp. 102–103, Exercises 1–5 — The Euler Line)
# ============================================================================

def build_s205_01(d: GSPDriver) -> None:
    """§205 Ex. 1: Construct triangle ABC given in position vertex A, centroid G, and circumcenter O."""
    d.begin_problem("videos/ch03_s205_ex01_given_A_G_O.mp4")
    # A' = midpoint of BC lies on ray AG with GA' = GA/2 -> perp to OA' at A' meets circle(O, A) at B, C!
    A, O, G = (920, 340), (1040, 740), (990, 780)
    d.add_point(A, "A"); d.add_point(O, "O"); d.add_point(G, "G")
    d.construct_circle(O, A); d.style(color="purple", pattern="solid", weight="medium")
    c_o = g.Circle(O, g.dist(O, A))

    d.construct_segment(A, G); d.style(color="green", pattern="solid", weight="medium")
    M = g.midpoint(A, G); d.construct_midpoint(M)
    Ap = r.reflect_point_across_point(d, M, G, label="A'")
    d.construct_segment(O, Ap); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_perp(Ap, g.midpoint(O, Ap)); d.style(color="sky", pattern="solid", weight="thin")
    l_bc = g.perp_line(Ap, g.Line(O, Ap))
    bc = g.line_circle_intersect(l_bc, c_o)
    B = bc[0] if bc[0][0] < bc[1][0] else bc[1]
    C = bc[1] if B == bc[0] else bc[0]
    d.construct_intersection(g.pick_safe_click_on_line(l_bc, [Ap, B, C], bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_o, [O, A, B, C], bounds=BOUNDS))
    d.label_point(B, "B"); d.label_point(C, "C")
    for U, V in [(A, B), (B, C), (C, A)]:
        d.construct_segment(U, V); d.style(color="blue", pattern="solid", weight="thick")
    # Also display Euler line OG -> H!
    d.invoke_tool("Orthocenter", A, B, C)
    H = g.orthocenter(A, B, C); d.label_point(H, "H")
    d.construct_segment(O, H); d.style(color="red", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s205_ex01.png")
    d.drag_vertex(G, [(1030, 760), (950, 810), (990, 780)], step_dur=0.55)
    d.finish_problem("sketches/ch03/s205_ex01_given_A_G_O.gsp")


def build_s205_02(d: GSPDriver) -> None:
    """§205 Ex. 2: Construct triangle ABC given in position vertices B, C and centroid G (or O, G, H) — Euler line & OH=3OG."""
    d.begin_problem("videos/ch03_s205_ex02_given_A_H_G.mp4")
    # Given A, G, H -> O satisfies OH = 3*OG (so O = reflect(G, mid(G, H))? No, OG = GH/2 => O = reflect(mid(G,H), G)!), then §205 Ex. 1!
    A, G, H = (920, 340), (990, 780), (900, 860)
    d.add_point(A, "A"); d.add_point(G, "G"); d.add_point(H, "H")
    d.construct_segment(G, H); d.style(color="red", pattern="solid", weight="medium")
    Mgh = g.midpoint(G, H); d.construct_midpoint(Mgh)
    O = r.reflect_point_across_point(d, Mgh, G, label="O")
    d.construct_segment(O, H); d.style(color="red", pattern="solid", weight="thick")
    d.construct_circle(O, A); d.style(color="purple", pattern="solid", weight="medium")
    c_o = g.Circle(O, g.dist(O, A))

    d.construct_segment(A, G); d.style(color="green", pattern="solid", weight="medium")
    Mag = g.midpoint(A, G); d.construct("midpoint")
    Ap = r.reflect_point_across_point(d, Mag, G, label="A'")
    d.construct_segment(O, Ap); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_perp(Ap, g.midpoint(O, Ap)); d.style(color="sky", pattern="solid", weight="thin")
    l_bc = g.perp_line(Ap, g.Line(O, Ap))
    bc = g.line_circle_intersect(l_bc, c_o)
    B = bc[0] if bc[0][0] < bc[1][0] else bc[1]
    C = bc[1] if B == bc[0] else bc[0]
    d.construct_intersection(g.pick_safe_click_on_line(l_bc, [Ap, B, C], bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_o, [O, A, B, C], bounds=BOUNDS))
    d.label_point(B, "B"); d.label_point(C, "C")
    for U, V in [(A, B), (B, C), (C, A)]:
        d.construct_segment(U, V); d.style(color="blue", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s205_ex02.png")
    d.drag_vertex(H, [(960, 840), (840, 890), (900, 860)], step_dur=0.55)
    d.finish_problem("sketches/ch03/s205_ex02_given_A_H_G.gsp")


def build_s205_03(d: GSPDriver) -> None:
    """§205 Ex. 3: Euler line OH parallel to BC iff OA' = (1/3) AD (equivalently tan B * tan C = 3!)."""
    d.begin_problem("videos/ch03_s205_ex03_euler_line_parallel_BC.mp4")
    # Build dynamically with OH || BC! Place circle (O, R=300), chord BC at y = O_y + d (d = 120),
    # then AH = 2*OA' = 240, so A must lie at height h_a = 3*OA' = 360 above BC (y = O_y + 120 - 360 = O_y - 240)!
    # Check: 240 < 300 => horizontal line y = O_y - 2*OA' intersects (O, R) at EXACT A where OH || BC!
    O = (1020, 760)
    R = 300.0
    Rpt = (O[0] + R, O[1])
    d.add_point(O, "O"); d.add_point(Rpt)
    d.construct_circle(O, Rpt); d.style(color="purple", pattern="solid", weight="medium")
    c_o = g.Circle(O, R)

    # Vertical diameter through O; place A' on lower radius at y = O_y + 115 (draggable along vertical!)
    d.construct_segment(O, Rpt); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_perp(O, g.midpoint(O, Rpt)); d.style(color="sky", pattern="solid", weight="thin")
    l_v = g.perp_line(O, g.Line(O, Rpt))
    Ap = (O[0], O[1] + 115.0)
    d.add_point(Ap, "A'")
    d.construct_perp(Ap, g.midpoint(O, Ap)); d.style(color="sky", pattern="solid", weight="thin")
    l_bc = g.perp_line(Ap, l_v)
    bc = g.line_circle_intersect(l_bc, c_o)
    B = bc[0] if bc[0][0] < bc[1][0] else bc[1]
    C = bc[1] if B == bc[0] else bc[0]
    d.construct_intersection(g.pick_safe_click_on_line(l_bc, [Ap, B, C], bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_o, [O, Rpt, B, C], bounds=BOUNDS))
    d.label_point(B, "B"); d.label_point(C, "C")

    # Point Q at height 2*OA' ABOVE O: P1 = reflect(Ap, O), Q = reflect(O, P1) -> horizontal line through Q hits (O, R) at A!
    P1 = r.reflect_point_across_point(d, Ap, O)
    Q = r.reflect_point_across_point(d, O, P1)
    d.construct_perp(Q, g.midpoint(P1, Q)); d.style(color="sky", pattern="solid", weight="thin")
    l_top = g.perp_line(Q, l_v)
    a_pts = g.line_circle_intersect(l_top, c_o)
    A = a_pts[0] if a_pts[0][0] < a_pts[1][0] else a_pts[1]
    d.construct_intersection(g.pick_safe_click_on_line(l_top, [Q, a_pts[0], a_pts[1]], bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_o, [O, Rpt, B, C, a_pts[0], a_pts[1]], bounds=BOUNDS))
    d.label_point(A, "A")
    for U, V in [(A, B), (B, C), (C, A)]:
        d.construct_segment(U, V); d.style(color="blue", pattern="solid", weight="thick")

    # Invoke Orthocenter(A, B, C) -> Euler line OH is EXACTLY horizontal (parallel to BC)!
    H, D, E, F = _orthic_and_H(d, A, B, C)
    d.construct_line(O, H); d.style(color="red", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s205_ex03.png")
    d.drag_vertex(Ap, [(1020, 840), (1020, 900), (1020, 875)], step_dur=0.55)
    d.finish_problem("sketches/ch03/s205_ex03_euler_line_parallel_BC.gsp")


def build_s205_04(d: GSPDriver) -> None:
    """§205 Ex. 4: Euler line passes through vertex A iff triangle is isosceles (AB=AC) or right-angled (A=90)."""
    d.begin_problem("videos/ch03_s205_ex04_euler_line_through_vertex.mp4")
    # Show BOTH cases side-by-side dynamically: Left = Isosceles (AB=AC), Right = Right-angled (angle A = 90)!
    # Left: Isosceles triangle A1 B1 C1 with A1 on perp bisector of B1C1!
    B1, C1 = (300, 1020), (860, 1020)
    d.add_point(B1, "B1"); d.add_point(C1, "C1")
    d.construct_segment(B1, C1); d.style(color="blue", pattern="solid", weight="thick")
    M1 = g.midpoint(B1, C1); d.construct_midpoint(M1)
    d.construct_perp(M1, g.lerp(B1, C1, 0.25)); d.style(color="sky", pattern="solid", weight="thin")
    A1 = (580, 380); d.add_point(A1, "A1")
    d.construct_segment(A1, B1); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_segment(A1, C1); d.style(color="blue", pattern="solid", weight="thick")
    d.invoke_tool("Circumcircle", A1, B1, C1); O1 = g.circumcircle(A1, B1, C1).center; d.label_point(O1, "O1")
    d.invoke_tool("Orthocenter", A1, B1, C1); H1 = g.orthocenter(A1, B1, C1); d.label_point(H1, "H1")
    d.construct_line(O1, H1); d.style(color="red", pattern="solid", weight="thick")  # passes through A1!

    # Right: Right triangle A2 B2 C2 on diameter B2 C2 (angle A2 = 90 -> H2 = A2, O2 = mid(B2, C2) -> Euler line = median A2O2)!
    B2, C2 = (1140, 1020), (1740, 1020)
    d.add_point(B2, "B2"); d.add_point(C2, "C2")
    d.construct_segment(B2, C2); d.style(color="blue", pattern="solid", weight="thick")
    O2 = g.midpoint(B2, C2); d.construct_midpoint(O2, "O2")
    d.construct_circle(O2, B2); d.style(color="purple", pattern="solid", weight="medium")
    c2 = g.Circle(O2, 300.0)
    A2 = c2.point_at_angle(-124.0); d.add_point(A2, "A2")
    d.construct_segment(A2, B2); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_segment(A2, C2); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_line(O2, A2); d.style(color="red", pattern="solid", weight="thick")  # Euler line O2-G2-H2(=A2)!

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s205_ex04.png")
    d.drag_vertex(A2, [c2.point_at_angle(-68.0), c2.point_at_angle(-146.0), A2], step_dur=0.6)
    d.finish_problem("sketches/ch03/s205_ex04_euler_line_through_vertex.gsp")


def build_s205_05(d: GSPDriver) -> None:
    """§205 Ex. 5: Line joining centroid G to P on circumcircle bisects segment P'H (antipode P' to orthocenter H)."""
    d.begin_problem("videos/ch03_s205_ex05_centroid_P_bisects_antipode_H.mp4")
    A, B, C = _acute_tri(d, A=(920, 380), B=(640, 1000), C=(1420, 960))
    H, D, E, F = _orthic_and_H(d, A, B, C)
    d.invoke_tool("Circumcircle", A, B, C)
    c_o = g.circumcircle(A, B, C)
    O = c_o.center; d.label_point(O, "O")

    # Centroid G via medians AA', BB'
    Ap, Bp = g.midpoint(B, C), g.midpoint(C, A)
    d.construct_midpoint(Ap); d.construct_midpoint(Bp)
    d.construct_segment(A, Ap); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_segment(B, Bp); d.style(color="sky", pattern="solid", weight="thin")
    G = g.centroid(A, B, C)
    d.construct_intersection(g.lerp(A, G, 0.5), g.lerp(B, G, 0.5), "G")

    # Movable P on circumcircle -> antipode P' = reflect(P, O) -> segment P'H + midpoint M -> line PG passes right through M!
    P = c_o.point_at_angle(-32.0)
    d.add_point(P, "P")
    Pp = r.reflect_point_across_point(d, P, O, label="P'")
    d.construct_segment(P, Pp); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_segment(Pp, H); d.style(color="green", pattern="solid", weight="thick")
    M = g.midpoint(Pp, H); d.construct_midpoint(M, "M")
    d.construct_line(P, G); d.style(color="red", pattern="solid", weight="thick")  # passes dead-center through M!

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s205_ex05.png")
    d.drag_vertex(P, [c_o.point_at_angle(15.0), c_o.point_at_angle(-75.0), P], step_dur=0.6)
    d.finish_problem("sketches/ch03/s205_ex05_centroid_P_bisects_antipode_H.gsp")


ALL_BUILDERS = {
    "s182_01": build_s182_01,
    "s182_02": build_s182_02,
    "s182_03": build_s182_03,
    "s182_04": build_s182_04,
    "s182_05": build_s182_05,
    "s182_06": build_s182_06,
    "s182_07": build_s182_07,
    "s182_08": build_s182_08,
    "s182_09": build_s182_09,
    "s182_10": build_s182_10,
    "s182_11": build_s182_11,
    "s182_12": build_s182_12,
    "s194_01": build_s194_01,
    "s194_02": build_s194_02,
    "s194_03": build_s194_03,
    "s194_04": build_s194_04,
    "s194_05": build_s194_05,
    "s194_06": build_s194_06,
    "s200_01": build_s200_01,
    "s200_02": build_s200_02,
    "s200_03": build_s200_03,
    "s200_04": build_s200_04,
    "s200_05": build_s200_05,
    "s200_06": build_s200_06,
    "s200_07": build_s200_07,
    "s205_01": build_s205_01,
    "s205_02": build_s205_02,
    "s205_03": build_s205_03,
    "s205_04": build_s205_04,
    "s205_05": build_s205_05,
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

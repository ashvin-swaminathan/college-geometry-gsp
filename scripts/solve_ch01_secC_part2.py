"""
Chapter I, Section C (Part 2) — §11 Ex. 4 & §14 Exercises 1, 2, 4-11
in Geometer's Sketchpad 5.11.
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


# §11 Ex. 4 (p. 17): Fixed base BC, constant AB+AC=k; DP || AB (D=mid BC) meets CP || t_A at P.
# Locus of P is circle (D, k/2)!
def build_s11_04(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_secC_s11_ex04_locus_constant_sum.mp4")
    B, C = (840, 860), (1160, 860)
    D = g.midpoint(B, C)
    Rk = (340, 860)  # k = 500 -> circle (B, 500) in [340..1340, 360..1360]
    d.add_point(B, "B"); d.add_point(C, "C"); d.add_point(Rk)
    d.construct_segment(B, C); d.style(color="black", pattern="solid", weight="thick")
    d.construct_midpoint(D, "D")
    d.construct_circle(B, Rk); d.style(color="sky", pattern="dashed", weight="thin")
    c_k = g.Circle(B, 500.0)

    # Movable point Q on circle (B, k) -> perp bisector of QC meets BQ at A so AB + AC = BQ = k!
    Q = c_k.point_at_angle(-55)
    d.add_point(Q, "Q")
    d.construct_segment(B, Q); d.style(color="sky", pattern="dashed", weight="thin")
    d.invoke_tool("Perp Bisector", Q, C)
    pb_qc = g.perp_bisector(Q, C)
    A = g.line_line_intersect(g.Line(B, Q), pb_qc)
    d.construct_intersection(g.lerp(B, A, 0.45), g.pick_safe_click_on_line(pb_qc, [A, B, C, D, Q], bounds=BOUNDS), "A")
    d.select_objects(g.pick_safe_click_on_line(pb_qc, [A, B, C, D, Q], bounds=BOUNDS)); d.hide_selected()

    r.draw_triangle(d, A, B, C, color="black", weight="medium")

    # Internal bisector of <BAC, parallel CP through C, parallel DP through D to AB -> P!
    d.construct_angle_bisector(B, A, C); d.style(color="green", pattern="dashed", weight="thin")
    # Direction of angle bisector at A
    ub = g.Line(A, B).direction(); uc = g.Line(A, C).direction()
    bis_dir = (ub[0] + uc[0], ub[1] + uc[1])
    bm = math.hypot(*bis_dir)
    bis_line = g.Line(A, (A[0] + bis_dir[0] / bm * 200, A[1] + bis_dir[1] / bm * 200))
    bis_click = g.pick_safe_click_on_line(bis_line, [A, B, C, D, Q], bounds=BOUNDS)

    d.construct_parallel(C, bis_click); d.style(color="green", pattern="dashed", weight="medium")
    d.construct_parallel(D, g.lerp(A, B, 0.5)); d.style(color="green", pattern="dashed", weight="medium")
    l_cp = g.parallel_line(C, bis_line)
    l_dp = g.parallel_line(D, g.Line(A, B))
    P = g.line_line_intersect(l_cp, l_dp)
    d.construct_intersection(g.pick_safe_click_on_line(l_cp, [A, B, C, D, Q, P], bounds=BOUNDS),
                             g.pick_safe_click_on_line(l_dp, [A, B, C, D, Q, P], bounds=BOUNDS), "P")
    d.style(color="red")
    d.display("trace")

    # Draw the theoretical locus circle (D, P) in blue dashed (radius = k/2 = 250)
    d.construct_circle(D, P); d.style(color="blue", pattern="dashed", weight="medium")

    d.deselect(); d.pause(0.25)
    d.drag_vertex(Q, [c_k.point_at_angle(-125), c_k.point_at_angle(-15), c_k.point_at_angle(-55)], step_dur=0.75)
    d.deselect(); d.pause(0.25)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/secC_s11_ex04.png")
    d.finish_problem("sketches/ch01/secC_s11_ex04_locus_constant_sum.gsp")


# §14 Ex. 1 (p. 20): Triangle ABC given a, b, A
def build_s14_01(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_secC_s14_ex01_tri_a_b_A.mp4")
    a1, a2, seg_a, la = r.add_given_segment(d, (220, 200), (600, 200))   # a = 380
    b1, b2, seg_b, lb = r.add_given_segment(d, (220, 265), (560, 265))   # b = 340
    vA, ap1, ap2 = r.add_given_angle(d, (880, 310), len_ray=140, deg1=0, deg2=-55, label="A0")

    B, X = (740, 1020), (1500, 1020)
    d.add_point(B, "B"); d.add_point(X)
    C = r.lay_off_on_ray(d, B, X, seg_a, la, label="C")
    d.construct_segment(B, C)

    _, c_loc7 = r.construct_locus7_circle(d, B, C, vA, ap1, ap2, above=True, seg_ab_exists=True, color="green")
    d.construct_circle_by_radius(C, seg_b); d.style(color="sky", pattern="dashed", weight="medium")
    c_b = g.Circle(C, lb)
    pts = g.circle_circle_intersect(c_loc7, c_b)
    A = pts[0] if pts[0][1] < pts[1][1] else pts[1]
    A_other = pts[1] if A == pts[0] else pts[0]
    avoid = [B, C, A, A_other]
    d.construct_intersection(g.pick_safe_click_on_circle(c_loc7, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_b, avoid, bounds=BOUNDS))
    d.label_point(A, "A")
    d.select_objects(A_other); d.hide_selected()

    r.draw_triangle(d, A, B, C, color="blue", weight="thick")
    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/secC_s14_ex01.png")
    d.drag_vertex(b2, [(620, 265), (500, 265), (560, 265)], step_dur=0.55)
    d.finish_problem("sketches/ch01/secC_s14_ex01_tri_a_b_A.gsp")


# §14 Ex. 2 (p. 20): Triangle ABC given a, c, h_b
def build_s14_02(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_secC_s14_ex02_tri_a_c_hb.mp4")
    a1, a2, seg_a, la = r.add_given_segment(d, (220, 200), (640, 200))   # a = 420
    c1, c2, seg_c, lc = r.add_given_segment(d, (220, 265), (580, 265))   # c = 360
    h1, h2, seg_h, lh = r.add_given_segment(d, (220, 330), (480, 330))   # hb = 260

    B, X = (740, 1040), (1540, 1040)
    d.add_point(B, "B"); d.add_point(X)
    C = r.lay_off_on_ray(d, B, X, seg_a, la, label="C")
    d.construct_segment(B, C)

    # Thales circle on diameter BC intersected with (B, hb) -> altitude foot Hb
    M = g.midpoint(B, C)
    d.construct_midpoint(M)
    d.construct_circle(M, B); d.style(color="green", pattern="dashed", weight="medium")
    thales = g.Circle(M, la / 2.0)
    d.construct_circle_by_radius(B, seg_h); d.style(color="sky", pattern="dashed", weight="thin")
    c_h = g.Circle(B, lh)
    hb_pts = g.circle_circle_intersect(thales, c_h)
    Hb = hb_pts[0] if hb_pts[0][1] < hb_pts[1][1] else hb_pts[1]
    Hb_other = hb_pts[1] if Hb == hb_pts[0] else hb_pts[0]
    avoid = [B, C, M, Hb, Hb_other]
    d.construct_intersection(g.pick_safe_click_on_circle(thales, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_h, avoid, bounds=BOUNDS))
    d.label_point(Hb, "Hb")
    d.select_objects(Hb_other, M); d.hide_selected()

    # Ray CHb meets circle (B, c) at vertex A!
    d.construct_ray(C, Hb); d.style(color="sky", pattern="dashed", weight="thin")
    d.construct_circle_by_radius(B, seg_c); d.style(color="green", pattern="dashed", weight="medium")
    c_c = g.Circle(B, lc)
    a_pts = g.line_circle_intersect(g.Line(C, Hb), c_c)
    A = a_pts[0] if a_pts[0][1] < a_pts[1][1] else a_pts[1]
    A_other = a_pts[1] if A == a_pts[0] else a_pts[0]
    ux, uy = g.Line(C, Hb).direction()
    ray_click = (C[0] + ux * (g.dist(C, A) + 90.0), C[1] + uy * (g.dist(C, A) + 90.0))
    avoid2 = [B, C, Hb, A, A_other]
    d.construct_intersection(g.pick_safe_click_on_circle(c_c, avoid2, bounds=BOUNDS), ray_click)
    d.label_point(A, "A")
    d.select_objects(A_other, ray_click); d.hide_selected()

    r.draw_triangle(d, A, B, C, color="blue", weight="thick")
    d.construct_segment(B, Hb); d.style(color="red", pattern="dashed", weight="medium")
    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/secC_s14_ex02.png")
    d.drag_vertex(h2, [(530, 330), (430, 330), (480, 330)], step_dur=0.55)
    d.finish_problem("sketches/ch01/secC_s14_ex02_tri_a_c_hb.gsp")


# §14 Ex. 4 (p. 20): Triangle ABC given a, h_a, b:c
def build_s14_04(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_secC_s14_ex04_tri_a_ha_ratio.mp4")
    a1, a2, seg_a, la = r.add_given_segment(d, (220, 200), (580, 200))   # a = 360
    h1, h2, seg_h, lh = r.add_given_segment(d, (220, 265), (410, 265))   # ha = 190
    q1, q2, seg_q, lq = r.add_given_segment(d, (720, 200), (830, 200))   # c-part = 110
    p1, p2, seg_p, lp = r.add_given_segment(d, (720, 265), (940, 265))   # b-part = 220

    B, X = (920, 1020), (1560, 1020)
    d.add_point(B, "B"); d.add_point(X)
    C = r.lay_off_on_ray(d, B, X, seg_a, la, label="C")
    d.construct_segment(B, C)

    # Apollonian circle {M : MB/MC = c/b = lq/lp} & parallel at height ha
    _, apoll = r.construct_apollonian_circle(d, B, C, seg_q, lq, seg_p, lp, color="green")
    _, par_h = r.construct_parallel_at_distance(d, B, C, seg_h, lh, above=True, line_exists=True, color="sky")

    pts = g.line_circle_intersect(par_h, apoll)
    A = pts[0] if pts[0][0] > pts[1][0] else pts[1]
    A_other = pts[1] if A == pts[0] else pts[0]
    avoid = [B, C, A, A_other]
    d.construct_intersection(g.pick_safe_click_on_line(par_h, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_circle(apoll, avoid, bounds=BOUNDS))
    d.label_point(A, "A")
    d.select_objects(A_other); d.hide_selected()

    r.draw_triangle(d, A, B, C, color="blue", weight="thick")
    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/secC_s14_ex04.png")
    d.drag_vertex(h2, [(440, 265), (360, 265), (410, 265)], step_dur=0.55)
    d.finish_problem("sketches/ch01/secC_s14_ex04_tri_a_ha_ratio.gsp")


# §14 Ex. 5 (p. 20): Triangle ABC given a, m_a, b:c
def build_s14_05(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_secC_s14_ex05_tri_a_ma_ratio.mp4")
    a1, a2, seg_a, la = r.add_given_segment(d, (220, 200), (580, 200))   # a = 360
    m1, m2, seg_m, lm = r.add_given_segment(d, (220, 265), (490, 265))   # ma = 270
    q1, q2, seg_q, lq = r.add_given_segment(d, (720, 200), (830, 200))   # c-part = 110
    p1, p2, seg_p, lp = r.add_given_segment(d, (720, 265), (940, 265))   # b-part = 220

    B, X = (920, 1020), (1560, 1020)
    d.add_point(B, "B"); d.add_point(X)
    C = r.lay_off_on_ray(d, B, X, seg_a, la, label="C")
    d.construct_segment(B, C)

    _, apoll = r.construct_apollonian_circle(d, B, C, seg_q, lq, seg_p, lp, color="green")
    Ma = g.midpoint(B, C)
    d.construct_midpoint(Ma, "Ma")
    d.construct_circle_by_radius(Ma, seg_m); d.style(color="sky", pattern="dashed", weight="medium")
    c_m = g.Circle(Ma, lm)

    pts = g.circle_circle_intersect(apoll, c_m)
    A = pts[0] if pts[0][1] < pts[1][1] else pts[1]
    A_other = pts[1] if A == pts[0] else pts[0]
    avoid = [B, C, Ma, A, A_other]
    d.construct_intersection(g.pick_safe_click_on_circle(apoll, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_m, avoid, bounds=BOUNDS))
    d.label_point(A, "A")
    d.select_objects(A_other); d.hide_selected()

    r.draw_triangle(d, A, B, C, color="blue", weight="thick")
    d.construct_segment(A, Ma); d.style(color="red", pattern="dashed", weight="medium")
    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/secC_s14_ex05.png")
    d.drag_vertex(m2, [(540, 265), (440, 265), (490, 265)], step_dur=0.55)
    d.finish_problem("sketches/ch01/secC_s14_ex05_tri_a_ma_ratio.gsp")


# §14 Ex. 6 (p. 20): Triangle ABC given a, t_a, b:c
def build_s14_06(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_secC_s14_ex06_tri_a_ta_ratio.mp4")
    a1, a2, seg_a, la = r.add_given_segment(d, (220, 200), (580, 200))   # a = 360
    t1, t2, seg_t, lt = r.add_given_segment(d, (220, 265), (470, 265))   # ta = 250
    q1, q2, seg_q, lq = r.add_given_segment(d, (720, 200), (830, 200))   # c-part = 110
    p1, p2, seg_p, lp = r.add_given_segment(d, (720, 265), (940, 265))   # b-part = 220

    B, X = (920, 1020), (1560, 1020)
    d.add_point(B, "B"); d.add_point(X)
    C = r.lay_off_on_ray(d, B, X, seg_a, la, label="C")
    d.construct_segment(B, C)

    # Apollonian circle passes through the internal division point D (foot of bisector t_a)!
    _, apoll = r.construct_apollonian_circle(d, B, C, seg_q, lq, seg_p, lp, color="green")
    # Intersect Apollonian circle with segment BC to recover D cleanly!
    D = g.lerp(B, C, lq / (lq + lp))
    d.construct_intersection(g.pick_safe_click_on_circle(apoll, [B, C, D], bounds=BOUNDS),
                             g.lerp(B, C, 0.75), "D")
    d.construct_circle_by_radius(D, seg_t); d.style(color="sky", pattern="dashed", weight="medium")
    c_t = g.Circle(D, lt)

    pts = g.circle_circle_intersect(apoll, c_t)
    A = pts[0] if pts[0][1] < pts[1][1] else pts[1]
    A_other = pts[1] if A == pts[0] else pts[0]
    avoid = [B, C, D, A, A_other]
    d.construct_intersection(g.pick_safe_click_on_circle(apoll, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_t, avoid, bounds=BOUNDS))
    d.label_point(A, "A")
    d.select_objects(A_other); d.hide_selected()

    r.draw_triangle(d, A, B, C, color="blue", weight="thick")
    d.construct_segment(A, D); d.style(color="red", pattern="dashed", weight="medium")
    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/secC_s14_ex06.png")
    d.drag_vertex(t2, [(520, 265), (410, 265), (470, 265)], step_dur=0.55)
    d.finish_problem("sketches/ch01/secC_s14_ex06_tri_a_ta_ratio.gsp")


# §14 Ex. 7 (p. 20): Parallelogram given altitude h_a and the two diagonals d1, d2
def build_s14_07(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_secC_s14_ex07_parallelogram_ha_d1_d2.mp4")
    h1, h2, seg_h, lh = r.add_given_segment(d, (220, 200), (460, 200))    # ha = 240
    d1a, d1b, seg_d1, ld1 = r.add_given_segment(d, (220, 265), (660, 265))  # d1 = 440
    d2a, d2b, seg_d2, ld2 = r.add_given_segment(d, (220, 330), (560, 330))  # d2 = 340

    # Construct half-segments h/2, d1/2, d2/2
    mh = g.midpoint(h1, h2); d.construct_midpoint(mh)
    d.construct_segment(h1, mh); half_h = g.midpoint(h1, mh)
    md1 = g.midpoint(d1a, d1b); d.construct_midpoint(md1)
    d.construct_segment(d1a, md1); half_d1 = g.midpoint(d1a, md1)
    md2 = g.midpoint(d2a, d2b); d.construct_midpoint(md2)
    d.construct_segment(d2a, md2); half_d2 = g.midpoint(d2a, md2)

    # Base line l, midline l_m at distance ha/2 above, center O on l_m
    L1, L2 = (580, 1060), (1440, 1060)
    d.add_point(L1); d.add_point(L2)
    d.construct_line(L1, L2); d.style(color="sky", pattern="dashed", weight="thin")
    l_base = g.Line(L1, L2)
    _, l_mid = r.construct_parallel_at_distance(d, L1, L2, half_h, lh / 2.0, above=True, line_exists=True, color="sky")

    O = (1000.0, 1060.0 - lh / 2.0)
    d.add_point(O, "O")  # snaps onto l_mid!
    d.construct_circle_by_radius(O, half_d1); d.style(color="green", pattern="dashed", weight="medium")
    d.construct_circle_by_radius(O, half_d2); d.style(color="green", pattern="dashed", weight="medium")
    c1, c2 = g.Circle(O, ld1 / 2.0), g.Circle(O, ld2 / 2.0)

    a_pts = g.line_circle_intersect(l_base, c1)
    A = a_pts[0] if a_pts[0][0] < a_pts[1][0] else a_pts[1]
    A_other = a_pts[1] if A == a_pts[0] else a_pts[0]
    b_pts = g.line_circle_intersect(l_base, c2)
    B = b_pts[0] if b_pts[0][0] > b_pts[1][0] else b_pts[1]
    B_other = b_pts[1] if B == b_pts[0] else b_pts[0]
    avoid = [L1, L2, O, A, A_other, B, B_other]
    base_click = g.pick_safe_click_on_line(l_base, avoid, bounds=BOUNDS)
    d.construct_intersection(g.pick_safe_click_on_circle(c1, avoid, bounds=BOUNDS), base_click)
    d.label_point(A, "A")
    d.construct_intersection(g.pick_safe_click_on_circle(c2, avoid, bounds=BOUNDS), base_click)
    d.label_point(B, "B")
    d.select_objects(A_other, B_other, L1, L2); d.hide_selected()

    C = r.reflect_point_across_point(d, A, O, label="C")
    D = r.reflect_point_across_point(d, B, O, label="D")

    for u, v in [(A, B), (B, C), (C, D), (D, A)]:
        d.construct_segment(u, v); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_segment(A, C); d.style(color="red", pattern="dashed", weight="thin")
    d.construct_segment(B, D); d.style(color="red", pattern="dashed", weight="thin")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/secC_s14_ex07.png")
    d.drag_vertex(d1b, [(710, 265), (600, 265), (660, 265)], step_dur=0.55)
    d.finish_problem("sketches/ch01/secC_s14_ex07_parallelogram_ha_d1_d2.gsp")


# §14 Ex. 8 (p. 20): Parallelogram given two altitudes h_a, h_b and an angle alpha
def build_s14_08(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_secC_s14_ex08_parallelogram_ha_hb_ang.mp4")
    ha1, ha2, seg_ha, lha = r.add_given_segment(d, (220, 200), (460, 200))  # ha = 240
    hb1, hb2, seg_hb, lhb = r.add_given_segment(d, (220, 265), (420, 265))  # hb = 200
    vA, ap1, ap2 = r.add_given_angle(d, (820, 300), len_ray=140, deg1=0, deg2=-62, label="a0")

    A, X = (660, 1080), (1460, 1080)
    d.add_point(A, "A"); d.add_point(X)
    d.construct_ray(A, X); d.style(color="sky", pattern="dashed", weight="thin")
    ray_ay = r.copy_angle_to_ray(d, vA, ap1, ap2, A, X, same_orientation=True, ray_dst_exists=True)
    d.style(color="sky", pattern="dashed", weight="thin")
    ux, uy = ray_ay.direction()
    Y = (A[0] + ux * 260.0, A[1] + uy * 260.0)

    _, par_cd = r.construct_parallel_at_distance(d, A, X, seg_ha, lha, above=True, line_exists=True, color="green")
    _, par_bc = r.construct_parallel_at_distance(d, A, Y, seg_hb, lhb, above=False, line_exists=True, color="green")

    l_ax = g.Line(A, X)
    D = g.line_line_intersect(ray_ay, par_cd)
    B = g.line_line_intersect(l_ax, par_bc)
    C = g.line_line_intersect(par_cd, par_bc)
    avoid = [A, X, B, C, D]
    d.construct_intersection((A[0] + ux * 110.0, A[1] + uy * 110.0),
                             g.pick_safe_click_on_line(par_cd, avoid, bounds=BOUNDS), "D")
    d.construct_intersection((A[0] + 450.0, A[1]),
                             g.pick_safe_click_on_line(par_bc, avoid, bounds=BOUNDS), "B")
    d.construct_intersection(g.pick_safe_click_on_line(par_cd, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_line(par_bc, avoid, bounds=BOUNDS), "C")
    d.select_objects(X); d.hide_selected()

    for u, v in [(A, B), (B, C), (C, D), (D, A)]:
        d.construct_segment(u, v); d.style(color="blue", pattern="solid", weight="thick")
    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/secC_s14_ex08.png")
    d.drag_vertex(ha2, [(520, 200), (410, 200), (460, 200)], step_dur=0.55)
    d.finish_problem("sketches/ch01/secC_s14_ex08_parallelogram_ha_hb_ang.gsp")


# §14 Ex. 9 (p. 20): Parallelogram given two altitudes h_a, h_b and a diagonal d
def build_s14_09(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_secC_s14_ex09_parallelogram_ha_hb_d.mp4")
    d1, d2, seg_d, ld = r.add_given_segment(d, (220, 200), (680, 200))     # d = 460
    ha1, ha2, seg_ha, lha = r.add_given_segment(d, (220, 265), (440, 265)) # ha = 220
    hb1, hb2, seg_hb, lhb = r.add_given_segment(d, (220, 330), (390, 330)) # hb = 170

    A, X = (740, 880), (1540, 880)
    d.add_point(A, "A"); d.add_point(X)
    C = r.lay_off_on_ray(d, A, X, seg_d, ld, label="C")
    d.construct_segment(A, C); d.style(color="red", pattern="dashed", weight="medium")

    M = g.midpoint(A, C)
    d.construct_midpoint(M)
    d.construct_circle(M, A); d.style(color="green", pattern="dashed", weight="medium")
    thales = g.Circle(M, ld / 2.0)

    d.construct_circle_by_radius(A, seg_ha); d.style(color="sky", pattern="dashed", weight="thin")
    c_ha = g.Circle(A, lha)
    h1_pts = g.circle_circle_intersect(thales, c_ha)
    H1 = h1_pts[0] if h1_pts[0][1] < h1_pts[1][1] else h1_pts[1]
    H1_other = h1_pts[1] if H1 == h1_pts[0] else h1_pts[0]
    avoid = [A, C, M, H1, H1_other]
    d.construct_intersection(g.pick_safe_click_on_circle(thales, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_ha, avoid, bounds=BOUNDS))
    d.label_point(H1, "H1")
    d.select_objects(H1_other); d.hide_selected()

    d.construct_circle_by_radius(A, seg_hb); d.style(color="sky", pattern="dashed", weight="thin")
    c_hb = g.Circle(A, lhb)
    h2_pts = g.circle_circle_intersect(thales, c_hb)
    H2 = h2_pts[0] if h2_pts[0][1] > h2_pts[1][1] else h2_pts[1]
    H2_other = h2_pts[1] if H2 == h2_pts[0] else h2_pts[0]
    avoid2 = [A, C, M, H1, H2, H2_other]
    d.construct_intersection(g.pick_safe_click_on_circle(thales, avoid2, bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_hb, avoid2, bounds=BOUNDS))
    d.label_point(H2, "H2")
    d.select_objects(H2_other, M); d.hide_selected()

    # Side lines CH1 (contains D) and CH2 (contains B), and parallels through A!
    d.construct_line(C, H1); d.style(color="sky", pattern="dashed", weight="thin")
    d.construct_line(C, H2); d.style(color="sky", pattern="dashed", weight="thin")
    l_cd, l_cb = g.Line(C, H1), g.Line(C, H2)
    l_cd_click = g.pick_safe_click_on_line(l_cd, [A, C, H1, H2], bounds=BOUNDS)
    l_cb_click = g.pick_safe_click_on_line(l_cb, [A, C, H1, H2], bounds=BOUNDS)
    d.construct_parallel(A, l_cd_click); d.style(color="sky", pattern="dashed", weight="thin")
    d.construct_parallel(A, l_cb_click); d.style(color="sky", pattern="dashed", weight="thin")
    l_ab, l_ad = g.parallel_line(A, l_cd), g.parallel_line(A, l_cb)

    D = g.line_line_intersect(l_cd, l_ad)
    B = g.line_line_intersect(l_cb, l_ab)
    avoid3 = [A, B, C, D, H1, H2]
    d.construct_intersection(g.pick_safe_click_on_line(l_cd, avoid3, bounds=BOUNDS),
                             g.pick_safe_click_on_line(l_ad, avoid3, bounds=BOUNDS), "D")
    d.construct_intersection(g.pick_safe_click_on_line(l_cb, avoid3, bounds=BOUNDS),
                             g.pick_safe_click_on_line(l_ab, avoid3, bounds=BOUNDS), "B")

    for u, v in [(A, B), (B, C), (C, D), (D, A)]:
        d.construct_segment(u, v); d.style(color="blue", pattern="solid", weight="thick")
    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/secC_s14_ex09.png")
    d.drag_vertex(ha2, [(480, 265), (400, 265), (440, 265)], step_dur=0.55)
    d.finish_problem("sketches/ch01/secC_s14_ex09_parallelogram_ha_hb_d.gsp")


# §14 Ex. 10 (p. 20): Parallelogram given a side a, an angle alpha, and a diagonal d
def build_s14_10(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_secC_s14_ex10_parallelogram_a_ang_d.mp4")
    a1, a2, seg_a, la = r.add_given_segment(d, (220, 200), (580, 200))   # a = 360
    d1, d2, seg_d, ld = r.add_given_segment(d, (220, 265), (540, 265))   # d = 320
    vA, ap1, ap2 = r.add_given_angle(d, (860, 300), len_ray=140, deg1=0, deg2=-52, label="a0")

    A, X = (680, 1040), (1500, 1040)
    d.add_point(A, "A"); d.add_point(X)
    B = r.lay_off_on_ray(d, A, X, seg_a, la, label="B")
    d.construct_segment(A, B)

    ray_ay = r.copy_angle_to_ray(d, vA, ap1, ap2, A, B, same_orientation=True, ray_dst_exists=True)
    d.style(color="sky", pattern="dashed", weight="thin")
    d.construct_circle_by_radius(B, seg_d); d.style(color="green", pattern="dashed", weight="medium")
    c_d = g.Circle(B, ld)
    d_pts = g.line_circle_intersect(ray_ay, c_d)
    D = d_pts[0] if d_pts[0][1] < d_pts[1][1] else d_pts[1]
    D_other = d_pts[1] if D == d_pts[0] else d_pts[0]
    ux, uy = ray_ay.direction()
    ray_click = (A[0] + ux * (g.dist(A, D) + 110.0), A[1] + uy * (g.dist(A, D) + 110.0))
    avoid = [A, B, D, D_other]
    d.construct_intersection(g.pick_safe_click_on_circle(c_d, avoid, bounds=BOUNDS), ray_click)
    d.label_point(D, "D")
    d.select_objects(D_other); d.hide_selected()

    d.construct_segment(A, D)
    d.construct_parallel(D, g.lerp(A, B, 0.5)); d.style(color="sky", pattern="dashed", weight="thin")
    d.construct_parallel(B, g.lerp(A, D, 0.5)); d.style(color="sky", pattern="dashed", weight="thin")
    C = (B[0] + (D[0] - A[0]), B[1] + (D[1] - A[1]))
    d.construct_intersection(g.midpoint(D, C), g.midpoint(B, C), "C")

    for u, v in [(A, B), (B, C), (C, D), (D, A)]:
        d.construct_segment(u, v); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_segment(B, D); d.style(color="red", pattern="dashed", weight="medium")
    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/secC_s14_ex10.png")
    d.drag_vertex(d2, [(590, 265), (515, 265), (540, 265)], step_dur=0.55)
    d.finish_problem("sketches/ch01/secC_s14_ex10_parallelogram_a_ang_d.gsp")


# §14 Ex. 11 (p. 20): Parallelogram given side a, altitude h_a, and angle omega between diagonals
def build_s14_11(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_secC_s14_ex11_parallelogram_a_ha_diagang.mp4")
    a1, a2, seg_a, la = r.add_given_segment(d, (220, 200), (580, 200))   # a = 360
    h1, h2, seg_h, lh = r.add_given_segment(d, (220, 265), (460, 265))   # ha = 240
    vW, wp1, wp2 = r.add_given_angle(d, (860, 300), len_ray=140, deg1=0, deg2=-65, label="w0")

    mh = g.midpoint(h1, h2); d.construct_midpoint(mh)
    d.construct_segment(h1, mh); half_h = g.midpoint(h1, mh)

    A, X = (760, 1080), (1500, 1080)
    d.add_point(A, "A"); d.add_point(X)
    B = r.lay_off_on_ray(d, A, X, seg_a, la, label="B")
    d.construct_segment(A, B)

    # Center O lies on Locus 7 circle on AB for angle omega AND on parallel to AB at distance ha/2!
    _, c_loc7 = r.construct_locus7_circle(d, A, B, vW, wp1, wp2, above=True, seg_ab_exists=True, color="green")
    _, par_m = r.construct_parallel_at_distance(d, A, B, half_h, lh / 2.0, above=True, line_exists=True, color="sky")

    pts = g.line_circle_intersect(par_m, c_loc7)
    O = pts[0] if pts[0][0] > pts[1][0] else pts[1]
    O_other = pts[1] if O == pts[0] else pts[0]
    avoid = [A, B, O, O_other]
    d.construct_intersection(g.pick_safe_click_on_line(par_m, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_loc7, avoid, bounds=BOUNDS))
    d.label_point(O, "O")
    d.select_objects(O_other); d.hide_selected()

    C = r.reflect_point_across_point(d, A, O, label="C")
    D = r.reflect_point_across_point(d, B, O, label="D")

    for u, v in [(A, B), (B, C), (C, D), (D, A)]:
        d.construct_segment(u, v); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_segment(A, C); d.style(color="red", pattern="dashed", weight="thin")
    d.construct_segment(B, D); d.style(color="red", pattern="dashed", weight="thin")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/secC_s14_ex11.png")
    d.drag_vertex(h2, [(520, 265), (400, 265), (460, 265)], step_dur=0.55)
    d.finish_problem("sketches/ch01/secC_s14_ex11_parallelogram_a_ha_diagang.gsp")


def main() -> None:
    which = sys.argv[1:] or ["s11_04", "s14_01", "s14_02", "s14_04", "s14_05", "s14_06",
                             "s14_07", "s14_08", "s14_09", "s14_10", "s14_11"]
    host, port, pw = discover_vnc_endpoint()
    vnc = VNCClient(host, port, pw)
    vnc.connect()
    d = GSPDriver(vnc, speed=1.20)
    jobs = {
        "s11_04": build_s11_04, "s14_01": build_s14_01, "s14_02": build_s14_02,
        "s14_04": build_s14_04, "s14_05": build_s14_05, "s14_06": build_s14_06,
        "s14_07": build_s14_07, "s14_08": build_s14_08, "s14_09": build_s14_09,
        "s14_10": build_s14_10, "s14_11": build_s14_11,
    }
    for key in which:
        print(f"=== Running {key} ===", flush=True)
        jobs[key](d)
    vnc.close()
    print("SEC C PART 2 COMPLETE!", flush=True)


if __name__ == "__main__":
    main()

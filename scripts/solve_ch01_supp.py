"""
Chapter I, Supplementary Exercises (pp. 28-29): Ex. 1-8, 10-16 (Ex. 9 already done!)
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


# Supp. 1: Through given point P draw a circle tangent to two given parallel lines l1, l2
def build_supp01(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_supp_ex01_circle_pt_two_parallels.mp4")
    L1a, L1b = (340, 560), (1680, 560)
    L2a = (340, 1000)  # distance = 440 -> r = 220
    P = (940, 680)
    d.add_point(L1a); d.add_point(L1b); d.add_point(L2a); d.add_point(P, "P")
    d.construct_line(L1a, L1b); d.style(color="black", pattern="solid", weight="thick")
    d.construct_parallel(L2a, (760, 560)); d.style(color="black", pattern="solid", weight="thick")

    # Perpendicular through L1a to l1 meets l2 at K; midpoint M gives radius r = L1a-M and midline!
    d.construct_perp(L1a, (760, 560)); d.style(color="sky", pattern="dashed", weight="thin")
    K = (340, 1000)
    d.construct_segment(L1a, L2a)
    M = g.midpoint(L1a, L2a)
    d.construct_midpoint(M, "M")
    d.construct_segment(L1a, M); seg_r = g.midpoint(L1a, M); lr = 220.0
    d.construct_parallel(M, (760, 560)); d.style(color="green", pattern="dashed", weight="medium")

    # Circle (P, r) meets midline at centers O1, O2!
    d.construct_circle_by_radius(P, seg_r); d.style(color="green", pattern="dashed", weight="medium")
    c_p = g.Circle(P, lr)
    l_mid = g.Line(M, (1680, 780))
    O1, O2 = g.line_circle_intersect(l_mid, c_p)
    avoid = [L1a, L1b, L2a, M, P, O1, O2]
    d.construct_intersection(g.pick_safe_click_on_circle(c_p, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_line(l_mid, avoid, bounds=BOUNDS))
    d.label_point(O1, "O1"); d.label_point(O2, "O2")

    d.construct_circle(O1, P); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_circle(O2, P); d.style(color="blue", pattern="solid", weight="thick")
    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch01_supp_ex01.png")
    d.drag_vertex(P, [(1020, 720), (880, 640), (940, 680)], step_dur=0.55)
    d.finish_problem("sketches/ch01/supp_ex01_circle_pt_two_parallels.gsp")


# Supp. 2: Through P draw a line passing through the inaccessible intersection of two lines l1, l2
# (Orthocenter method: P is orthocenter of tri OAB where PB perp l1 and PA perp l2 -> perp from P to AB passes through O!)
def build_supp02(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_supp_ex02_inaccessible_orthocenter.mp4")
    # Two nearly-parallel lines converging off-screen to the right around (2800, 780)
    A1, A2 = (380, 520), (1680, 650)
    B1, B2 = (380, 1080), (1680, 950)
    P = (940, 810)
    d.add_point(A1); d.add_point(A2); d.add_point(B1); d.add_point(B2); d.add_point(P, "P")
    d.construct_line(A1, A2); d.style(color="black", pattern="solid", weight="thick")
    d.construct_line(B1, B2); d.style(color="black", pattern="solid", weight="thick")
    l1, l2 = g.Line(A1, A2), g.Line(B1, B2)

    # Perp from P to l1 meets l2 at B; perp from P to l2 meets l1 at A!
    d.construct_perp(P, g.midpoint(A1, A2)); d.style(color="green", pattern="dashed", weight="medium")
    d.construct_perp(P, g.midpoint(B1, B2)); d.style(color="green", pattern="dashed", weight="medium")
    p1 = g.perp_line(P, l1); p2 = g.perp_line(P, l2)
    B = g.line_line_intersect(p1, l2)
    A = g.line_line_intersect(p2, l1)
    avoid = [A1, A2, B1, B2, P, A, B]
    d.construct_intersection(g.pick_safe_click_on_line(p1, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_line(l2, avoid, bounds=BOUNDS), "B")
    d.construct_intersection(g.pick_safe_click_on_line(p2, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_line(l1, avoid, bounds=BOUNDS), "A")

    d.construct_segment(A, B); d.style(color="sky", pattern="dashed", weight="medium")
    d.construct_perp(P, g.midpoint(A, B)); d.style(color="red", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch01_supp_ex02.png")
    d.drag_vertex(P, [(980, 740), (900, 880), (940, 810)], step_dur=0.55)
    d.finish_problem("sketches/ch01/supp_ex02_inaccessible_orthocenter.gsp")


# Supp. 3: Line of given direction d meeting AB, AC of tri ABC in B', C' with BB' = CC'
def build_supp03(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_supp_ex03_dir_line_BBp_eq_CCp.mp4")
    D1, D2 = (260, 260), (540, 340)  # given direction d
    d.add_point(D1); d.add_point(D2)
    d.construct_line(D1, D2); d.style(color="red", pattern="solid", weight="medium")
    l_dir = g.Line(D1, D2)

    A, B, C = (940, 440), (580, 1140), (1440, 1140)
    d.add_point(A, "A"); d.add_point(B, "B"); d.add_point(C, "C")
    r.draw_triangle(d, A, B, C, color="black", weight="thick")

    # Arbitrary point P on AB -> parallel through P to AC -> circle (P, B) meets it at Q (so BP = PQ)!
    P = g.lerp(B, A, 0.35)
    d.add_point(P, "P")
    d.construct_parallel(P, g.midpoint(A, C)); d.style(color="sky", pattern="dashed", weight="thin")
    par_p = g.parallel_line(P, g.Line(A, C))
    d.construct_circle(P, B); d.style(color="sky", pattern="dashed", weight="thin")
    c_pb = g.Circle(P, g.dist(P, B))
    q_pts = g.line_circle_intersect(par_p, c_pb)
    # Pick Q toward C (larger x / downward-right along AC direction)
    Q = q_pts[0] if q_pts[0][0] > q_pts[1][0] else q_pts[1]
    Q_other = q_pts[1] if Q == q_pts[0] else q_pts[0]
    avoid = [A, B, C, P, Q, Q_other]
    cp_pt = g.pick_safe_click_on_circle(c_pb, avoid, bounds=BOUNDS)
    d.construct_intersection(cp_pt, g.pick_safe_click_on_line(par_p, avoid, bounds=BOUNDS))
    d.label_point(Q, "Q")
    d.select_objects(cp_pt, Q_other); d.hide_selected()

    # Line BQ meets parallel through C to direction d at D!
    d.construct_line(B, Q); d.style(color="green", pattern="dashed", weight="medium")
    d.construct_parallel(C, g.midpoint(D1, D2)); d.style(color="green", pattern="dashed", weight="medium")
    l_bq = g.Line(B, Q); par_c = g.parallel_line(C, l_dir)
    D = g.line_line_intersect(l_bq, par_c)
    avoid2 = [A, B, C, P, Q, D]
    d.construct_intersection(g.pick_safe_click_on_line(l_bq, avoid2, bounds=BOUNDS),
                             g.pick_safe_click_on_line(par_c, avoid2, bounds=BOUNDS), "D")

    # Parallel through D to AC meets AB at B'; parallel through B' to d meets AC at C'!
    d.construct_parallel(D, g.midpoint(A, C)); d.style(color="sky", pattern="dashed", weight="thin")
    par_d = g.parallel_line(D, g.Line(A, C))
    Bp = g.line_line_intersect(par_d, g.Line(A, B))
    d.construct_intersection(g.pick_safe_click_on_line(par_d, avoid2 + [Bp], bounds=BOUNDS),
                             g.lerp(A, B, 0.20), "B'")
    d.construct_parallel(Bp, g.midpoint(D1, D2)); d.style(color="blue", pattern="solid", weight="thick")
    par_bp = g.parallel_line(Bp, l_dir)
    Cp = g.line_line_intersect(par_bp, g.Line(A, C))
    d.construct_intersection(g.midpoint(Bp, Cp), g.lerp(A, C, 0.20), "C'")

    d.construct_segment(B, Bp); d.style(color="red", pattern="solid", weight="thick")
    d.construct_segment(C, Cp); d.style(color="red", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch01_supp_ex03.png")
    d.drag_vertex(D2, [(540, 220), (540, 400), (540, 340)], step_dur=0.55)
    d.finish_problem("sketches/ch01/supp_ex03_dir_line_BBp_eq_CCp.gsp")


# Supp. 4: Through P draw a line so sum (same side) of distances from A, B equals given s (tangents to (mid AB, s/2)!)
def build_supp04(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_supp_ex04_line_sum_distances.mp4")
    s1, s2, seg_s, ls = r.add_given_segment(d, (220, 200), (620, 200))  # s = 400 -> s/2 = 200
    ms = g.midpoint(s1, s2); d.construct_midpoint(ms)
    d.construct_segment(s1, ms); half_s = g.midpoint(s1, ms)

    A, B, P = (740, 740), (1240, 920), (640, 1140)
    d.add_point(A, "A"); d.add_point(B, "B"); d.add_point(P, "P")
    d.construct_segment(A, B); d.style(color="sky", pattern="dashed", weight="thin")
    M = g.midpoint(A, B)
    d.construct_midpoint(M, "M")

    # Circle (M, s/2) and a point R on it -> Tangents (Pt to Circle) from P!
    d.construct_circle_by_radius(M, half_s); d.style(color="green", pattern="dashed", weight="medium")
    c_m = g.Circle(M, ls / 2.0)
    d.construct_line(M, P); d.style(color="sky", pattern="dashed", weight="thin")
    l_mp = g.Line(M, P)
    r_pts = g.line_circle_intersect(l_mp, c_m)
    R = r_pts[0] if g.dist(r_pts[0], P) < g.dist(r_pts[1], P) else r_pts[1]
    R_other = r_pts[1] if R == r_pts[0] else r_pts[0]
    avoid = [A, B, P, M, R, R_other]
    d.construct_intersection(g.pick_safe_click_on_circle(c_m, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_line(l_mp, avoid, bounds=BOUNDS))
    d.select_objects(R_other); d.hide_selected()

    d.invoke_tool("Tangents (Pt to Circle)", M, R, P)

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch01_supp_ex04.png")
    d.drag_vertex(s2, [(680, 200), (540, 200), (620, 200)], step_dur=0.55)
    d.finish_problem("sketches/ch01/supp_ex04_line_sum_distances.gsp")


# Supp. 5: In given equilateral tri ABC inscribe equilateral tri DEF given D on BC
def build_supp05(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_supp_ex05_inscribed_equilateral_tri.mp4")
    B, C = (640, 1140), (1320, 1140)  # side = 680 -> height = 588.9 -> A=(980, 551)
    # Wait: circles (B, 680) would exceed y=1460! Use side = 460: B=(750, 980), C=(1210, 980)!
    B, C = (750, 980), (1210, 980)
    d.add_point(B, "B"); d.add_point(C, "C")
    d.construct_circle(B, C); d.construct_circle(C, B)
    cb, cc = g.Circle(B, 460.0), g.Circle(C, 460.0)
    a_pts = g.circle_circle_intersect(cb, cc)
    A = a_pts[0] if a_pts[0][1] < a_pts[1][1] else a_pts[1]
    A_low = a_pts[1] if A == a_pts[0] else a_pts[0]
    avoid = [B, C, A, A_low]
    cb_pt = g.pick_safe_click_on_circle(cb, avoid, bounds=BOUNDS)
    cc_pt = g.pick_safe_click_on_circle(cc, avoid, bounds=BOUNDS)
    d.construct_intersection(cb_pt, cc_pt)
    d.label_point(A, "A")
    d.select_objects(cb_pt, cc_pt, A_low); d.hide_selected()
    r.draw_triangle(d, A, B, C, color="black", weight="thick")

    D = g.lerp(B, C, 0.30)
    d.add_point(D, "D")
    d.construct_segment(B, D); seg_bd = g.midpoint(B, D); lbd = g.dist(B, D)

    # E on CA with CE = BD; F on AB with AF = BD!
    E = r.lay_off_on_ray(d, C, A, seg_bd, lbd, label="E", hide_ray=True, hide_dir_pt=False, ray_already_exists=False)
    F = r.lay_off_on_ray(d, A, B, seg_bd, lbd, label="F", hide_ray=True, hide_dir_pt=False, ray_already_exists=False)
    r.draw_triangle(d, D, E, F, color="blue", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch01_supp_ex05.png")
    d.drag_vertex(D, [g.lerp(B, C, 0.15), g.lerp(B, C, 0.72), g.lerp(B, C, 0.30)], step_dur=0.65)
    d.finish_problem("sketches/ch01/supp_ex05_inscribed_equilateral_tri.gsp")


# Supp. 6: In given square ABCD inscribe another square EFGH given E on AB
def build_supp06(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_supp_ex06_inscribed_square.mp4")
    A, B = (760, 1020), (1200, 1020)  # side = 440 -> C=(1200, 580), D=(760, 580)
    d.add_point(A, "A"); d.add_point(B, "B")
    d.construct_segment(A, B); d.style(color="black", pattern="solid", weight="thick")
    d.construct_perp(A, g.midpoint(A, B))
    d.construct_circle(A, B); c_a = g.Circle(A, 440.0)
    D = (760, 580); D_low = (760, 1460)
    ca_pt = g.pick_safe_click_on_circle(c_a, [A, B, D, D_low], bounds=BOUNDS)
    d.construct_intersection(ca_pt, (760, 440))
    d.label_point(D, "D"); d.select_objects(ca_pt, (760, 440)); d.hide_selected()
    d.construct_parallel(D, g.midpoint(A, B))
    d.construct_perp(B, g.midpoint(A, B))
    C = (1200, 580)
    d.construct_intersection((980, 580), (1200, 800), "C")
    d.select_objects((1400, 580), (1200, 440)); d.hide_selected()
    for u, v in [(B, C), (C, D), (D, A)]:
        d.construct_segment(u, v); d.style(color="black", pattern="solid", weight="thick")

    E = g.lerp(A, B, 0.28)
    d.add_point(E, "E")
    d.construct_segment(A, E); seg_ae = g.midpoint(A, E); lae = g.dist(A, E)
    F = r.lay_off_on_ray(d, B, C, seg_ae, lae, label="F", hide_ray=True, hide_dir_pt=False, ray_already_exists=False)
    G = r.lay_off_on_ray(d, C, D, seg_ae, lae, label="G", hide_ray=True, hide_dir_pt=False, ray_already_exists=False)
    H = r.lay_off_on_ray(d, D, A, seg_ae, lae, label="H", hide_ray=True, hide_dir_pt=False, ray_already_exists=False)
    for u, v in [(E, F), (F, G), (G, H), (H, E)]:
        d.construct_segment(u, v); d.style(color="blue", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch01_supp_ex06.png")
    d.drag_vertex(E, [g.lerp(A, B, 0.14), g.lerp(A, B, 0.72), g.lerp(A, B, 0.28)], step_dur=0.65)
    d.finish_problem("sketches/ch01/supp_ex06_inscribed_square.gsp")


# Supp. 7: On side CD of parallelogram ABCD find P so <BPA = <BPC (AP = AB!)
def build_supp07(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_supp_ex07_parallelogram_equal_angles.mp4")
    A, B, D = (680, 1020), (1080, 1020), (840, 680)  # AB = 400, AD = 376 < 400 -> circle (A, B) hits segment CD!
    d.add_point(A, "A"); d.add_point(B, "B"); d.add_point(D, "D")
    d.construct_segment(A, B); d.construct_segment(A, D)
    d.construct_parallel(D, g.midpoint(A, B)); d.construct_parallel(B, g.midpoint(A, D))
    C = (1240, 680)
    d.construct_intersection(g.midpoint(D, C), g.midpoint(B, C), "C")
    d.select_objects((1460, 680), (1320, 510)); d.hide_selected()
    for u, v in [(A, B), (B, C), (C, D), (D, A)]:
        d.construct_segment(u, v); d.style(color="black", pattern="solid", weight="thick")

    d.construct_circle(A, B); d.style(color="green", pattern="dashed", weight="medium")
    c_a = g.Circle(A, 400.0)
    p_pts = g.line_circle_intersect(g.Line(D, C), c_a)
    P = p_pts[0] if p_pts[0][0] > p_pts[1][0] else p_pts[1]
    avoid = [A, B, C, D, P]
    d.construct_intersection(g.pick_safe_click_on_circle(c_a, avoid, bounds=BOUNDS), g.lerp(D, C, 0.75), "P")

    d.construct_segment(P, A); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_segment(P, B); d.style(color="red", pattern="solid", weight="thick")
    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch01_supp_ex07.png")
    d.drag_vertex(D, [(900, 720), (780, 660), (840, 680)], step_dur=0.55)
    d.finish_problem("sketches/ch01/supp_ex07_parallelogram_equal_angles.gsp")


# Supp. 8: Parallelogram with opposite vertices A, C and other pair B, D on given circle (O)
def build_supp08(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_supp_ex08_parallelogram_diag_circle.mp4")
    O, Rpt = (980, 820), (1260, 820)  # R = 280
    A, C = (620, 680), (1220, 1040)   # midpoint M = (920, 860) cleanly inside (O)!
    d.add_point(O, "O"); d.add_point(Rpt); d.add_point(A, "A"); d.add_point(C, "C")
    d.construct_circle(O, Rpt); d.style(color="black", pattern="solid", weight="thick")
    c_o = g.Circle(O, 280.0)

    d.construct_segment(A, C); d.style(color="red", pattern="dashed", weight="medium")
    M = g.midpoint(A, C)
    d.construct_midpoint(M, "M")
    d.construct_line(O, M); d.style(color="sky", pattern="dashed", weight="thin")
    d.construct_perp(M, g.lerp(O, M, 0.5)); d.style(color="green", pattern="dashed", weight="medium")
    perp_m = g.perp_line(M, g.Line(O, M))
    B, D = g.line_circle_intersect(perp_m, c_o)
    avoid = [O, Rpt, A, C, M, B, D]
    d.construct_intersection(g.pick_safe_click_on_line(perp_m, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_o, avoid, bounds=BOUNDS))
    d.label_point(B, "B"); d.label_point(D, "D")

    for u, v in [(A, B), (B, C), (C, D), (D, A)]:
        d.construct_segment(u, v); d.style(color="blue", pattern="solid", weight="thick")
    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch01_supp_ex08.png")
    d.drag_vertex(A, [(680, 620), (580, 760), (620, 680)], step_dur=0.55)
    d.finish_problem("sketches/ch01/supp_ex08_parallelogram_diag_circle.gsp")


# Supp. 10: Through intersection A of two circles draw line whose intercepted chords sum to given s
def build_supp10(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_supp_ex10_sum_two_chords.mp4")
    s1, s2, seg_s, ls = r.add_given_segment(d, (220, 200), (800, 200))  # s = 580 -> s/2 = 290
    ms = g.midpoint(s1, s2); d.construct_midpoint(ms)
    d.construct_segment(s1, ms); half_s = g.midpoint(s1, ms)

    O1, R1 = (760, 860), (980, 860)   # r1 = 220
    O2, R2 = (1120, 860), (1380, 860) # r2 = 260, O1 O2 = 360 > s/2 = 290!
    d.add_point(O1, "O1"); d.add_point(R1); d.add_point(O2, "O2"); d.add_point(R2)
    c1, c2 = g.Circle(O1, 220.0), g.Circle(O2, 260.0)
    d.construct_circle(O1, R1); d.style(color="black", pattern="solid", weight="thick")
    d.construct_circle(O2, R2); d.style(color="black", pattern="solid", weight="thick")

    pts = g.circle_circle_intersect(c1, c2)
    A = pts[0] if pts[0][1] < pts[1][1] else pts[1]
    A_low = pts[1] if A == pts[0] else pts[0]
    avoid = [O1, R1, O2, R2, A, A_low]
    d.construct_intersection(g.pick_safe_click_on_circle(c1, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c2, avoid, bounds=BOUNDS))
    d.label_point(A, "A")

    # Right tri O1 K O2 on diameter O1 O2 with O1 K = s/2 -> line through A parallel to O1 K!
    d.construct_segment(O1, O2); d.style(color="sky", pattern="dashed", weight="thin")
    M = g.midpoint(O1, O2); d.construct_midpoint(M)
    d.construct_circle(M, O1); d.style(color="sky", pattern="dashed", weight="thin")
    thales = g.Circle(M, 180.0)
    d.construct_circle_by_radius(O1, half_s); d.style(color="green", pattern="dashed", weight="medium")
    c_h = g.Circle(O1, ls / 2.0)
    k_pts = g.circle_circle_intersect(thales, c_h)
    K = k_pts[0] if k_pts[0][1] < k_pts[1][1] else k_pts[1]
    K_low = k_pts[1] if K == k_pts[0] else k_pts[0]
    avoid2 = avoid + [M, K, K_low]
    d.construct_intersection(g.pick_safe_click_on_circle(thales, avoid2, bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_h, avoid2, bounds=BOUNDS))
    d.label_point(K, "K"); d.select_objects(K_low, M); d.hide_selected()

    d.construct_segment(O1, K); d.style(color="green", pattern="solid", weight="medium")
    d.construct_parallel(A, g.midpoint(O1, K)); d.style(color="blue", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch01_supp_ex10.png")
    d.drag_vertex(s2, [(860, 200), (720, 200), (800, 200)], step_dur=0.55)
    d.finish_problem("sketches/ch01/supp_ex10_sum_two_chords.gsp")


# Supp. 11: Through intersection A of two circles draw line whose chords subtend equal central angles
# (External angle bisector of <O1 A O2!)
def build_supp11(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_supp_ex11_equal_central_angles.mp4")
    O1, R1 = (780, 880), (1000, 880)   # r1 = 220
    O2, R2 = (1160, 880), (1440, 880)  # r2 = 280
    d.add_point(O1, "O1"); d.add_point(R1); d.add_point(O2, "O2"); d.add_point(R2)
    c1, c2 = g.Circle(O1, 220.0), g.Circle(O2, 280.0)
    d.construct_circle(O1, R1); d.style(color="black", pattern="solid", weight="thick")
    d.construct_circle(O2, R2); d.style(color="black", pattern="solid", weight="thick")

    pts = g.circle_circle_intersect(c1, c2)
    A = pts[0] if pts[0][1] < pts[1][1] else pts[1]
    avoid = [O1, R1, O2, R2, pts[0], pts[1]]
    d.construct_intersection(g.pick_safe_click_on_circle(c1, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c2, avoid, bounds=BOUNDS))
    d.label_point(A, "A")

    d.construct_segment(A, O1); d.style(color="sky", pattern="dashed", weight="thin")
    d.construct_segment(A, O2); d.style(color="sky", pattern="dashed", weight="thin")
    d.construct_angle_bisector(O1, A, O2); d.style(color="green", pattern="dashed", weight="medium")
    bis = g.angle_bisector(O1, A, O2)
    # External bisector = perpendicular at A to internal bisector!
    d.construct_perp(A, g.pick_safe_click_on_line(bis, avoid, bounds=BOUNDS))
    d.style(color="blue", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch01_supp_ex11.png")
    d.drag_vertex(R2, [(1480, 880), (1380, 880), (1440, 880)], step_dur=0.55)
    d.finish_problem("sketches/ch01/supp_ex11_equal_central_angles.gsp")


# Supp. 12: Given angle XOY and A on OX, find P on OX equidistant from A and side OY (homothecy from O!)
def build_supp12(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_supp_ex12_point_equidistant_pt_side.mp4")
    O, X, Y = (480, 920), (1560, 920), (1340, 420)
    A = (780, 920)
    d.add_point(O, "O"); d.add_point(X); d.add_point(Y)
    d.construct_ray(O, X); d.style(color="black", pattern="solid", weight="thick")
    d.construct_ray(O, Y); d.style(color="black", pattern="solid", weight="thick")
    d.add_point(A, "A")

    # Trial center P' on OX -> circle (P', perp foot H' on OY) meets OX at A1', A2'!
    Pp = (1060, 920)
    d.add_point(Pp, "P'")
    l_oy = g.Line(O, Y)
    d.construct_perp(Pp, g.lerp(O, Y, 0.5)); d.style(color="sky", pattern="dashed", weight="thin")
    Hp = g.foot_of_perp(Pp, l_oy)
    d.construct_intersection(g.midpoint(Pp, Hp), g.lerp(O, Y, 0.35), "H'")
    d.construct_circle(Pp, Hp); d.style(color="sky", pattern="dashed", weight="thin")
    c_p = g.Circle(Pp, g.dist(Pp, Hp))
    a_pts = g.line_circle_intersect(g.Line(O, X), c_p)
    A1p = a_pts[0] if a_pts[0][0] < a_pts[1][0] else a_pts[1]
    A2p = a_pts[1] if A1p == a_pts[0] else a_pts[0]
    avoid = [O, X, Y, A, Pp, Hp, A1p, A2p]
    d.construct_intersection(g.pick_safe_click_on_circle(c_p, avoid, bounds=BOUNDS), (1480, 920))

    # Solution 1 (P1 > A): parallel through A to A1' H' meets OY at H1 -> perp at H1 meets OX at P1!
    d.construct_segment(A1p, Hp); d.style(color="green", pattern="dashed", weight="thin")
    d.construct_parallel(A, g.midpoint(A1p, Hp)); d.style(color="green", pattern="dashed", weight="medium")
    par1 = g.parallel_line(A, g.Line(A1p, Hp))
    H1 = g.line_line_intersect(par1, l_oy)
    d.construct_intersection(g.midpoint(A, H1), g.lerp(O, Y, 0.85), "H1")
    d.construct_perp(H1, g.lerp(O, Y, 0.25)); d.style(color="green", pattern="dashed", weight="medium")
    p1_line = g.perp_line(H1, l_oy)
    P1 = g.line_line_intersect(p1_line, g.Line(O, X))
    d.construct_intersection(g.midpoint(H1, P1), (1500, 920), "P1")
    d.construct_circle(P1, A); d.style(color="blue", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch01_supp_ex12.png")
    d.drag_vertex(A, [(840, 920), (720, 920), (780, 920)], step_dur=0.55)
    d.finish_problem("sketches/ch01/supp_ex12_point_equidistant_pt_side.gsp")


# Supp. 13: Circle of radius r centered on OX of <XOY intercepting chord of length c on OY
def build_supp13(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_supp_ex13_circle_on_side_chord.mp4")
    r1, r2, seg_r, lr = r.add_given_segment(d, (220, 200), (440, 200))  # r = 220
    c1, c2, seg_c, lc = r.add_given_segment(d, (220, 265), (480, 265))  # c = 260 -> c/2 = 130 -> d = sqrt(220^2-130^2)=177.5
    mc = g.midpoint(c1, c2); d.construct_midpoint(mc)
    d.construct_segment(c1, mc); half_c = g.midpoint(c1, mc)

    # Right triangle with leg c/2 and hypotenuse r -> leg d = distance from center to OY!
    T0 = (700, 420)
    d.add_point(T0)
    T1 = r.lay_off_on_ray(d, T0, (1040, 420), half_c, lc / 2.0)
    d.construct_segment(T0, T1); d.style(color="sky", pattern="dashed", weight="thin")
    d.construct_perp(T0, g.midpoint(T0, T1)); d.style(color="sky", pattern="dashed", weight="thin")
    d.construct_circle_by_radius(T1, seg_r)
    c_r = g.Circle(T1, lr)
    ld = math.sqrt(lr * lr - (lc / 2.0) ** 2)
    T2 = (T0[0], T0[1] + ld)
    T2_up = (T0[0], T0[1] - ld)
    cr_pt = g.pick_safe_click_on_circle(c_r, [T0, T1, T2, T2_up], bounds=BOUNDS)
    d.construct_intersection(cr_pt, (T0[0], T2[1] + 90))
    d.select_objects(cr_pt, T2_up); d.hide_selected()
    d.construct_segment(T0, T2); d.style(color="red", pattern="dashed", weight="medium")
    seg_d = g.midpoint(T0, T2)

    O, X, Y = (540, 1040), (1560, 1040), (1440, 560)
    d.add_point(O, "O"); d.add_point(X); d.add_point(Y)
    d.construct_ray(O, X); d.style(color="black", pattern="solid", weight="thick")
    d.construct_ray(O, Y); d.style(color="black", pattern="solid", weight="thick")

    _, par_d = r.construct_parallel_at_distance(d, O, Y, seg_d, ld, above=False, line_exists=True, color="green")
    P = g.line_line_intersect(par_d, g.Line(O, X))
    d.construct_intersection(g.pick_safe_click_on_line(par_d, [O, X, Y, P], bounds=BOUNDS), (1440, 1040), "P")
    d.construct_circle_by_radius(P, seg_r); d.style(color="blue", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch01_supp_ex13.png")
    d.drag_vertex(c2, [(540, 265), (420, 265), (480, 265)], step_dur=0.55)
    d.finish_problem("sketches/ch01/supp_ex13_circle_on_side_chord.gsp")


# Supp. 14: Circle with center O intercepting two chords on parallels l1, l2 whose sum equals 2s!
# (H1, H2 feet of O on l1, l2; P2 = H2 + s along l2; K = PB(H1, P2) n (line through O || l1) -> R = K H1!)
def build_supp14(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_supp_ex14_circle_center_sum_chords.mp4")
    s1, s2, seg_s, l2s = r.add_given_segment(d, (220, 200), (820, 200))  # 2s = 600 -> s = 300
    ms = g.midpoint(s1, s2); d.construct_midpoint(ms)
    d.construct_segment(s1, ms); half_s = g.midpoint(s1, ms); ls = l2s / 2.0

    O = (900, 740)
    L1a, L1b = (360, 840), (1640, 840)  # d1 = 100
    L2a = (360, 960)                    # d2 = 220
    d.add_point(O, "O"); d.add_point(L1a); d.add_point(L1b); d.add_point(L2a)
    d.construct_line(L1a, L1b); d.style(color="black", pattern="solid", weight="thick")
    d.construct_parallel(L2a, (600, 840)); d.style(color="black", pattern="solid", weight="thick")

    # Perpendicular through O to l1 -> feet H1 on l1, H2 on l2!
    d.construct_perp(O, (600, 840)); d.style(color="sky", pattern="dashed", weight="thin")
    H1, H2 = (900, 840), (900, 960)
    d.construct_intersection((900, 620), (600, 840), "H1")
    d.construct_intersection((900, 620), (600, 960), "H2")

    # Lay off P2 = H2 + s along l2 to the right!
    P2 = r.lay_off_on_ray(d, H2, (1640, 960), half_s, ls, label="P2", hide_ray=True, hide_dir_pt=True)
    # Parallel through O to l1 meets Perp Bisector(H1, P2) at K -> radius R = K H1 = K P2!
    d.construct_parallel(O, (600, 840)); d.style(color="sky", pattern="dashed", weight="thin")
    d.invoke_tool("Perp Bisector", H1, P2)
    pb = g.perp_bisector(H1, P2)
    l_o = g.Line(O, (1640, 740))
    K = g.line_line_intersect(pb, l_o)
    d.construct_intersection(g.pick_safe_click_on_line(pb, [O, H1, H2, P2, K], bounds=BOUNDS),
                             (1480, 740), "K")
    d.construct_segment(K, H1); d.style(color="green", pattern="solid", weight="medium")

    # Circle (O, radius K H1) intercepts chords on l1, l2 summing to 2s!
    d.construct_circle_by_radius(O, g.midpoint(K, H1)); d.style(color="blue", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch01_supp_ex14.png")
    d.drag_vertex(s2, [(880, 200), (740, 200), (820, 200)], step_dur=0.55)
    d.finish_problem("sketches/ch01/supp_ex14_circle_center_sum_chords.gsp")


# Supp. 15: Parallel B'C' to base BC of tri ABC so trapezoid BB'C'C has given perimeter p!
# (AB'/AB = (a+b+c - p) / (b+c - a) via fourth proportional!)
def build_supp15(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_supp_ex15_trapezoid_perimeter.mp4")
    # Given perimeter p = 820 (Note: tri ABC below has a=360, b=340, c=320 -> a+b+c = 1020!
    # Wait: keep segment p compact? No: lay off p/2 or build p directly on a top ray, since we only need
    # segments U = b+c-a = 300 and V = (a+b+c)-p = 200! Wait: let's keep p <= 440? No: if a=240, b=230, c=210,
    # then a+b+c = 680, b+c-a = 200, p = 560 -> wait laying off 560 uses r=560 circle!
    # Even better: give half-perimeter s_trap = p/2 = 280! No, give p with a compact triangle AND lay off in two halves?
    # Or make a=260, b=240, c=220 (perim = 720, b+c-a = 200), p = 600 -> instead of laying off p from a point,
    # lay off (a, b, c) sequentially along a top line to get total perimeter segment P0-P3 of length 720,
    # and give segment p ALREADY as P0-Q of length 600 on that same line? No, p should be draggable independently!
    # Even cleaner: circle (center, r=360) stays 100% inside bounds if y=600, x=600! Let a=220, b=210, c=190 -> perim=620,
    # p=520! Wait: radius 520 still fits if center=(760, 760): x:[240..1280], y:[240..1280]!!
    # Check! Center=(760, 760), r=520 -> x in [240, 1280], y in [240, 1280] — 100% INSIDE [145..1955, 135..1445]!!
    p1, p2, seg_p, lp = r.add_given_segment(d, (220, 200), (740, 200))  # p = 520

    B, C, A = (1180, 1080), (1440, 1080), (1280, 820)  # a=260, c=278.6, b=305.3 -> b+c=583.9, perim=843.9, b+c-a=323.9
    # Wait: make triangle slightly smaller so a+b+c ~ 640 and p = 520 fits!
    B, C, A = (1220, 1080), (1440, 1080), (1310, 890)  # a=220, c=210.2, b=230.2 -> b+c=440.4, perim=660.4, b+c-a=220.4!
    d.add_point(A, "A"); d.add_point(B, "B"); d.add_point(C, "C")
    r.draw_triangle(d, A, B, C, color="black", weight="thick")
    la, lb, lc = g.dist(B, C), g.dist(C, A), g.dist(A, B)

    # On horizontal line y=760 from Q0=(760, 760): lay off b, then c, then a -> Q3 has Q0 Q3 = a+b+c = 660.4!
    # Wait: Q0=(760,760), Q1=(760+230,760), Q2=(760+440,760), Q3=(760+660,760)=(1420,760)!
    # Subtract a from Q2 back toward Q0 -> W has Q0 W = b + c - a = 220.4!
    # Subtract p from Q0 toward Q3 -> Qp has Qp Q3 = (a+b+c) - p = 140.4!
    Q0, Xr = (760, 720), (1680, 720)
    d.add_point(Q0); d.add_point(Xr)
    Q1 = r.lay_off_on_ray(d, Q0, Xr, g.midpoint(C, A), lb, hide_ray=True, hide_dir_pt=False)
    Q2 = r.lay_off_on_ray(d, Q1, Xr, g.midpoint(A, B), lc, hide_ray=True, hide_dir_pt=False, ray_already_exists=False)
    Q3 = r.lay_off_on_ray(d, Q2, Xr, g.midpoint(B, C), la, hide_ray=True, hide_dir_pt=False, ray_already_exists=False)
    Qp = r.lay_off_on_ray(d, Q0, Xr, seg_p, lp, hide_ray=True, hide_dir_pt=True, ray_already_exists=False)
    W = r.lay_off_on_ray(d, Q2, Q0, g.midpoint(B, C), la, hide_ray=True, hide_dir_pt=False, ray_already_exists=False)
    d.construct_segment(Q0, W); seg_u = g.midpoint(Q0, W); lu = lb + lc - la
    d.construct_segment(Qp, Q3); seg_v = g.midpoint(Qp, Q3); lv = la + lb + lc - lp

    # Fourth proportional directly on ray A->B: aux ray from A, lay off AU = lu and AV = lv, join UB, parallel from V!
    Z = (1020, 890)
    d.add_point(Z)
    d.construct_ray(A, Z); d.style(color="sky", pattern="dashed", weight="thin")
    U = r.lay_off_on_ray(d, A, Z, seg_u, lu, hide_ray=False, hide_dir_pt=False, ray_already_exists=True)
    V = r.lay_off_on_ray(d, A, Z, seg_v, lv, hide_ray=False, hide_dir_pt=True, ray_already_exists=True)
    d.construct_segment(U, B); d.style(color="green", pattern="dashed", weight="thin")
    d.construct_parallel(V, g.midpoint(U, B)); d.style(color="green", pattern="dashed", weight="medium")
    par_v = g.parallel_line(V, g.Line(U, B))
    Bp = g.line_line_intersect(par_v, g.Line(A, B))
    d.construct_intersection(g.midpoint(V, Bp), g.lerp(A, B, 0.25), "B'")

    d.construct_parallel(Bp, g.midpoint(B, C)); d.style(color="blue", pattern="solid", weight="thick")
    par_bp = g.parallel_line(Bp, g.Line(B, C))
    Cp = g.line_line_intersect(par_bp, g.Line(A, C))
    d.construct_intersection(g.midpoint(Bp, Cp), g.lerp(A, C, 0.25), "C'")

    for u, v in [(B, Bp), (Bp, Cp), (Cp, C), (C, B)]:
        d.construct_segment(u, v); d.style(color="blue", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch01_supp_ex15.png")
    d.drag_vertex(p2, [(790, 200), (690, 200), (740, 200)], step_dur=0.55)
    d.finish_problem("sketches/ch01/supp_ex15_trapezoid_perimeter.gsp")


# Supp. 16: Triangle ABC whose sides pass through P, Q, R and are internally divided in given ratios (2:1, 2:1, 2:1)!
# (False position: map T = H(R,-1/2) o H(Q,-1/2) o H(P,-1/2) is a homothecy of ratio -1/8 centered at true vertex B!)
def build_supp16(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_supp_ex16_triangle_divided_sides.mp4")
    P, Q, R = (980, 1020), (1140, 740), (780, 760)
    d.add_point(P, "P"); d.add_point(Q, "Q"); d.add_point(R, "R")

    def half_neg(pt: g.Pt, center: g.Pt) -> g.Pt:
        """Construct center - 0.5*(pt - center) = midpoint(center, reflect(pt, center))."""
        ref = r.reflect_point_across_point(d, pt, center)
        d.construct_segment(center, ref)
        mid = g.midpoint(center, ref)
        d.construct_midpoint(mid)
        d.select_objects(ref, g.lerp(center, ref, 0.25)); d.hide_selected()
        return mid

    # Trial 1: B1 -> C1 -> A1 -> B1'
    B1 = (640, 1080)
    d.add_point(B1, "B1")
    C1 = half_neg(B1, P)
    A1 = half_neg(C1, Q)
    B1p = half_neg(A1, R)
    d.construct_line(B1, B1p); d.style(color="green", pattern="dashed", weight="medium")

    # Trial 2: B2 -> C2 -> A2 -> B2'
    B2 = (820, 1180)
    d.add_point(B2, "B2")
    C2 = half_neg(B2, P)
    A2 = half_neg(C2, Q)
    B2p = half_neg(A2, R)
    d.construct_line(B2, B2p); d.style(color="green", pattern="dashed", weight="medium")

    # True vertex B = (B1 B1') n (B2 B2')!
    l1, l2 = g.Line(B1, B1p), g.Line(B2, B2p)
    B = g.line_line_intersect(l1, l2)
    avoid = [P, Q, R, B1, B1p, B2, B2p, B]
    d.construct_intersection(g.pick_safe_click_on_line(l1, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_line(l2, avoid, bounds=BOUNDS), "B")
    C = half_neg(B, P); d.label_point(C, "C")
    A = half_neg(C, Q); d.label_point(A, "A")
    # Hide trial points C1, A1, C2, A2
    d.select_objects(C1, A1, C2, A2); d.hide_selected()

    r.draw_triangle(d, A, B, C, color="blue", weight="thick")
    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch01_supp_ex16.png")
    d.drag_vertex(Q, [(1200, 700), (1080, 780), (1140, 740)], step_dur=0.55)
    d.finish_problem("sketches/ch01/supp_ex16_triangle_divided_sides.gsp")


def main() -> None:
    which = sys.argv[1:] or [
        "supp01", "supp02", "supp03", "supp04", "supp05", "supp06", "supp07", "supp08",
        "supp10", "supp11", "supp12", "supp13", "supp14", "supp15", "supp16",
    ]
    host, port, pw = discover_vnc_endpoint()
    vnc = VNCClient(host, port, pw)
    vnc.connect()
    d = GSPDriver(vnc, speed=1.20)
    jobs = {
        "supp01": build_supp01, "supp02": build_supp02, "supp03": build_supp03, "supp04": build_supp04,
        "supp05": build_supp05, "supp06": build_supp06, "supp07": build_supp07, "supp08": build_supp08,
        "supp10": build_supp10, "supp11": build_supp11, "supp12": build_supp12, "supp13": build_supp13,
        "supp14": build_supp14, "supp15": build_supp15, "supp16": build_supp16,
    }
    for key in which:
        print(f"=== Running {key} ===", flush=True)
        jobs[key](d)
    vnc.close()
    print("ALL SUPPLEMENTARY EXERCISES COMPLETE!", flush=True)


if __name__ == "__main__":
    main()

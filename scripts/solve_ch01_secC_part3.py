"""
Chapter I, Section C (Part 3) — §14 Exercises 12-18, 20-23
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


# §14 Ex. 12 (p. 20): Quad ABCD given diagonal AC and angles ABC, ADC, BAC, DAC
def build_s14_12(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_secC_s14_ex12_quad_AC_4angles.mp4")
    ac1, ac2, seg_ac, lac = r.add_given_segment(d, (220, 200), (620, 200))  # AC = 400
    v1, a1p, a1q = r.add_given_angle(d, (760, 280), len_ray=110, deg1=0, deg2=-68, label="B0")
    v2, a2p, a2q = r.add_given_angle(d, (1010, 280), len_ray=110, deg1=0, deg2=-76, label="D0")
    v3, a3p, a3q = r.add_given_angle(d, (1260, 280), len_ray=110, deg1=0, deg2=-42, label="BA")
    v4, a4p, a4q = r.add_given_angle(d, (1510, 280), len_ray=110, deg1=0, deg2=-36, label="DA")

    A, X = (760, 860), (1500, 860)
    d.add_point(A, "A"); d.add_point(X)
    C = r.lay_off_on_ray(d, A, X, seg_ac, lac, label="C")
    d.construct_segment(A, C); d.style(color="red", pattern="dashed", weight="medium")

    # Above AC: Locus 7 for <ABC meets ray at <BAC -> B
    _, c_top = r.construct_locus7_circle(d, A, C, v1, a1p, a1q, above=True, seg_ab_exists=True, color="green")
    ray_ab = r.copy_angle_to_ray(d, v3, a3p, a3q, A, C, same_orientation=True, ray_dst_exists=True)
    d.style(color="sky", pattern="dashed", weight="thin")
    b_pts = g.line_circle_intersect(ray_ab, c_top)
    B = b_pts[0] if g.dist(b_pts[0], A) > g.dist(b_pts[1], A) else b_pts[1]
    ux, uy = ray_ab.direction()
    d.construct_intersection(g.pick_safe_click_on_circle(c_top, [A, C, B], bounds=BOUNDS),
                             (A[0] + ux * (g.dist(A, B) + 90.0), A[1] + uy * (g.dist(A, B) + 90.0)), "B")

    # Below AC: Locus 7 for <ADC meets ray at <DAC -> D
    _, c_bot = r.construct_locus7_circle(d, A, C, v2, a2p, a2q, above=False, seg_ab_exists=True, color="green")
    ray_ad = r.copy_angle_to_ray(d, v4, a4p, a4q, A, C, same_orientation=False, ray_dst_exists=True)
    d.style(color="sky", pattern="dashed", weight="thin")
    d_pts = g.line_circle_intersect(ray_ad, c_bot)
    D = d_pts[0] if g.dist(d_pts[0], A) > g.dist(d_pts[1], A) else d_pts[1]
    dx, dy = ray_ad.direction()
    d.construct_intersection(g.pick_safe_click_on_circle(c_bot, [A, B, C, D], bounds=BOUNDS),
                             (A[0] + dx * (g.dist(A, D) + 90.0), A[1] + dy * (g.dist(A, D) + 90.0)), "D")

    for u, v in [(A, B), (B, C), (C, D), (D, A)]:
        d.construct_segment(u, v); d.style(color="blue", pattern="solid", weight="thick")
    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/secC_s14_ex12.png")
    d.drag_vertex(ac2, [(670, 200), (570, 200), (620, 200)], step_dur=0.55)
    d.finish_problem("sketches/ch01/secC_s14_ex12_quad_AC_4angles.gsp")


# §14 Ex. 13 (p. 20): Quad ABCD given AB, BC, CA and angles ADB, BDC
def build_s14_13(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_secC_s14_ex13_quad_3lens_2angles.mp4")
    ab1, ab2, seg_ab, lab = r.add_given_segment(d, (220, 200), (520, 200))  # AB = 300
    bc1, bc2, seg_bc, lbc = r.add_given_segment(d, (220, 260), (500, 260))  # BC = 280
    ca1, ca2, seg_ca, lca = r.add_given_segment(d, (220, 320), (580, 320))  # CA = 360
    v1, a1p, a1q = r.add_given_angle(d, (860, 290), len_ray=120, deg1=0, deg2=-55, label="a1")
    v2, a2p, a2q = r.add_given_angle(d, (1160, 290), len_ray=120, deg1=0, deg2=-50, label="a2")

    A, X = (740, 860), (1500, 860)
    d.add_point(A, "A"); d.add_point(X)
    C = r.lay_off_on_ray(d, A, X, seg_ca, lca, label="C")
    d.construct_segment(A, C); d.style(color="red", pattern="dashed", weight="medium")

    # SSS for B above AC
    d.construct_circle_by_radius(A, seg_ab); c_a = g.Circle(A, lab)
    d.construct_circle_by_radius(C, seg_bc); c_c = g.Circle(C, lbc)
    b_pts = g.circle_circle_intersect(c_a, c_c)
    B = b_pts[0] if b_pts[0][1] < b_pts[1][1] else b_pts[1]
    B_other = b_pts[1] if B == b_pts[0] else b_pts[0]
    avoid = [A, C, B, B_other]
    ca_pt = g.pick_safe_click_on_circle(c_a, avoid, bounds=BOUNDS)
    cc_pt = g.pick_safe_click_on_circle(c_c, avoid, bounds=BOUNDS)
    d.construct_intersection(ca_pt, cc_pt)
    d.label_point(B, "B")
    d.select_objects(ca_pt, cc_pt, B_other); d.hide_selected()
    d.construct_segment(A, B); d.construct_segment(B, C)

    # D is intersection of Locus 7 circle on AB (angle a1, right side) and on BC (angle a2, right side)!
    _, c_ab = r.construct_locus7_circle(d, A, B, v1, a1p, a1q, above=False, seg_ab_exists=True, color="green")
    _, c_bc = r.construct_locus7_circle(d, B, C, v2, a2p, a2q, above=False, seg_ab_exists=True, color="sky")
    d_pts = g.circle_circle_intersect(c_ab, c_bc)
    D = d_pts[0] if g.dist(d_pts[0], B) > g.dist(d_pts[1], B) else d_pts[1]
    avoid2 = [A, B, C, D]
    d.construct_intersection(g.pick_safe_click_on_circle(c_ab, avoid2, bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_bc, avoid2, bounds=BOUNDS), "D")

    for u, v in [(A, B), (B, C), (C, D), (D, A)]:
        d.construct_segment(u, v); d.style(color="blue", pattern="solid", weight="thick")
    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/secC_s14_ex13.png")
    d.drag_vertex(ca2, [(630, 320), (540, 320), (580, 320)], step_dur=0.55)
    d.finish_problem("sketches/ch01/secC_s14_ex13_quad_3lens_2angles.gsp")


# §14 Ex. 14 (p. 20): Tangential quad ABCD given AB, AD, <DAB, and inradius r
def build_s14_14(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_secC_s14_ex14_tangential_quad.mp4")
    ab1, ab2, seg_ab, lab = r.add_given_segment(d, (220, 200), (560, 200))  # AB = 340
    ad1, ad2, seg_ad, lad = r.add_given_segment(d, (220, 260), (520, 260))  # AD = 300
    r1, r2, seg_r, lr = r.add_given_segment(d, (220, 320), (335, 320))      # r = 115
    vA, ap1, ap2 = r.add_given_angle(d, (880, 310), len_ray=130, deg1=0, deg2=-72, label="A0")

    A, X = (680, 1080), (1460, 1080)
    d.add_point(A, "A"); d.add_point(X)
    B = r.lay_off_on_ray(d, A, X, seg_ab, lab, label="B")
    d.construct_segment(A, B)

    ray_ad = r.copy_angle_to_ray(d, vA, ap1, ap2, A, B, same_orientation=True, ray_dst_exists=True)
    ux, uy = ray_ad.direction()
    D = r.lay_off_on_ray(d, A, (A[0] + ux * 200, A[1] + uy * 200), seg_ad, lad, label="D",
                         hide_ray=True, hide_dir_pt=False, ray_already_exists=True)
    d.construct_segment(A, D)

    # Incenter I = intersection of parallels to AB (above) and AD (right) at distance r!
    _, p_ab = r.construct_parallel_at_distance(d, A, B, seg_r, lr, above=True, line_exists=True, color="sky")
    _, p_ad = r.construct_parallel_at_distance(d, A, D, seg_r, lr, above=False, line_exists=True, color="sky")
    I = g.line_line_intersect(p_ab, p_ad)
    avoid = [A, B, D, I]
    d.construct_intersection(g.pick_safe_click_on_line(p_ab, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_line(p_ad, avoid, bounds=BOUNDS), "I")

    # Incircle (I, r) -> point R_i on circle to invoke Tangents custom tool!
    d.construct_circle_by_radius(I, seg_r); d.style(color="green", pattern="solid", weight="medium")
    c_i = g.Circle(I, lr)
    # Foot of I on AB is tangency point T1 = (I[0], A[1]) on the incircle!
    d.construct_perp(I, g.lerp(A, B, 0.25))
    T1 = (I[0], A[1])
    d.construct_intersection(g.lerp(I, T1, 0.5), g.lerp(A, B, 0.85))
    d.select_objects(g.lerp(I, T1, 0.5)); d.hide_selected()

    # Invoke Tangents (Pt to Circle) from B and D to (I, T1)!
    d.invoke_tool("Tangents (Pt to Circle)", I, T1, B)
    d.invoke_tool("Tangents (Pt to Circle)", I, T1, D)

    # Compute the second tangent from B and second tangent from D analytically to intersect them at C!
    t_b = g.tangent_points_from_point(B, c_i)
    T_bc = t_b[0] if g.dist(t_b[0], T1) > g.dist(t_b[1], T1) else t_b[1]
    l_bc = g.Line(B, T_bc)

    t_d = g.tangent_points_from_point(D, c_i)
    T_ad = g.foot_of_perp(I, g.Line(A, D))
    T_dc = t_d[0] if g.dist(t_d[0], T_ad) > g.dist(t_d[1], T_ad) else t_d[1]
    l_dc = g.Line(D, T_dc)

    C = g.line_line_intersect(l_bc, l_dc)
    avoid2 = [A, B, C, D, I, T1, T_bc, T_dc]
    d.construct_intersection(g.pick_safe_click_on_line(l_bc, avoid2, bounds=BOUNDS),
                             g.pick_safe_click_on_line(l_dc, avoid2, bounds=BOUNDS), "C")

    for u, v in [(A, B), (B, C), (C, D), (D, A)]:
        d.construct_segment(u, v); d.style(color="blue", pattern="solid", weight="thick")
    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/secC_s14_ex14.png")
    d.drag_vertex(r2, [(355, 320), (315, 320), (335, 320)], step_dur=0.55)
    d.finish_problem("sketches/ch01/secC_s14_ex14_tangential_quad.gsp")


# §14 Ex. 15 (p. 20): Cyclic quad ABCD given three sides a, b, c and circumradius R
def build_s14_15(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_secC_s14_ex15_cyclic_quad_a_b_c_R.mp4")
    a1, a2, seg_a, la = r.add_given_segment(d, (220, 200), (460, 200))  # a = 240
    b1, b2, seg_b, lb = r.add_given_segment(d, (220, 260), (500, 260))  # b = 280
    c1, c2, seg_c, lc = r.add_given_segment(d, (220, 320), (480, 320))  # c = 260
    r1, r2, seg_r, lr = r.add_given_segment(d, (660, 200), (900, 200))  # R = 240

    O = (980, 880)
    d.add_point(O, "O")
    d.construct_circle_by_radius(O, seg_r); d.style(color="green", pattern="dashed", weight="medium")
    c_o = g.Circle(O, lr)

    A = c_o.point_at_angle(145)
    d.add_point(A, "A")

    # Step around circle: B on (A, a) n (O), C on (B, b) n (O), D on (C, c) n (O)
    d.construct_circle_by_radius(A, seg_a); ca = g.Circle(A, la)
    b_pts = g.circle_circle_intersect(c_o, ca)
    B = b_pts[0] if b_pts[0][1] < b_pts[1][1] else b_pts[1]
    B_other = b_pts[1] if B == b_pts[0] else b_pts[0]
    avoid = [O, A, B, B_other]
    ca_pt = g.pick_safe_click_on_circle(ca, avoid, bounds=BOUNDS)
    d.construct_intersection(g.pick_safe_click_on_circle(c_o, avoid, bounds=BOUNDS), ca_pt)
    d.label_point(B, "B"); d.select_objects(ca_pt, B_other); d.hide_selected()

    d.construct_circle_by_radius(B, seg_b); cb = g.Circle(B, lb)
    c_pts = g.circle_circle_intersect(c_o, cb)
    C = c_pts[0] if c_pts[0][0] > c_pts[1][0] else c_pts[1]
    C_other = c_pts[1] if C == c_pts[0] else c_pts[0]
    avoid2 = [O, A, B, C, C_other]
    cb_pt = g.pick_safe_click_on_circle(cb, avoid2, bounds=BOUNDS)
    d.construct_intersection(g.pick_safe_click_on_circle(c_o, avoid2, bounds=BOUNDS), cb_pt)
    d.label_point(C, "C"); d.select_objects(cb_pt, C_other); d.hide_selected()

    d.construct_circle_by_radius(C, seg_c); cc = g.Circle(C, lc)
    d_pts = g.circle_circle_intersect(c_o, cc)
    D = d_pts[0] if d_pts[0][1] > d_pts[1][1] else d_pts[1]
    D_other = d_pts[1] if D == d_pts[0] else d_pts[0]
    avoid3 = [O, A, B, C, D, D_other]
    cc_pt = g.pick_safe_click_on_circle(cc, avoid3, bounds=BOUNDS)
    d.construct_intersection(g.pick_safe_click_on_circle(c_o, avoid3, bounds=BOUNDS), cc_pt)
    d.label_point(D, "D"); d.select_objects(cc_pt, D_other); d.hide_selected()

    for u, v in [(A, B), (B, C), (C, D), (D, A)]:
        d.construct_segment(u, v); d.style(color="blue", pattern="solid", weight="thick")
    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/secC_s14_ex15.png")
    d.drag_vertex(b2, [(550, 260), (440, 260), (500, 260)], step_dur=0.55)
    d.finish_problem("sketches/ch01/secC_s14_ex15_cyclic_quad_a_b_c_R.gsp")


# §14 Ex. 16 (p. 20): Find P such that PA : PB : PC = p : q : r (two Apollonian circles!)
def build_s14_16(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_secC_s14_ex16_apollonian_3pts.mp4")
    p1, p2, seg_p, lp = r.add_given_segment(d, (220, 200), (460, 200))  # p = 240
    q1, q2, seg_q, lq = r.add_given_segment(d, (220, 260), (380, 260))  # q = 160
    r1, r2, seg_r, lr = r.add_given_segment(d, (220, 320), (300, 320))  # r = 80

    A, B, C = (640, 960), (940, 960), (1180, 780)
    d.add_point(A, "A"); d.add_point(B, "B"); d.add_point(C, "C")
    d.construct_segment(A, B); d.style(color="black", pattern="solid", weight="medium")
    d.construct_segment(B, C); d.style(color="black", pattern="solid", weight="medium")

    _, ap1 = r.construct_apollonian_circle(d, A, B, seg_p, lp, seg_q, lq, color="green")
    _, ap2 = r.construct_apollonian_circle(d, B, C, seg_q, lq, seg_r, lr, color="sky")

    pts = g.circle_circle_intersect(ap1, ap2)
    P = pts[0] if pts[0][1] < pts[1][1] else pts[1]
    P_other = pts[1] if P == pts[0] else pts[0]
    avoid = [A, B, C, P, P_other]
    d.construct_intersection(g.pick_safe_click_on_circle(ap1, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_circle(ap2, avoid, bounds=BOUNDS))
    d.label_point(P, "P"); d.style(color="red")
    d.select_objects(P_other); d.hide_selected()

    for u in [A, B, C]:
        d.construct_segment(P, u); d.style(color="blue", pattern="solid", weight="thick")
    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/secC_s14_ex16.png")
    d.drag_vertex(C, [(1210, 740), (1150, 810), (1180, 780)], step_dur=0.55)
    d.finish_problem("sketches/ch01/secC_s14_ex16_apollonian_3pts.gsp")


# §14 Ex. 17 (p. 20): Circle of radius r tangent to (O, R) with center on line l
def build_s14_17(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_secC_s14_ex17_circle_tangent_center_on_line.mp4")
    r1, r2, seg_r, lr = r.add_given_segment(d, (220, 200), (330, 200))  # r = 110
    O, Rpt = (920, 920), (1100, 920)  # R = 180
    L1, L2 = (560, 680), (1440, 680)
    d.add_point(O, "O"); d.add_point(Rpt); d.add_point(L1); d.add_point(L2)
    d.construct_circle(O, Rpt); d.style(color="black", pattern="solid", weight="thick")
    d.construct_line(L1, L2); d.style(color="black", pattern="solid", weight="medium")

    # Lay off R + r along ray O -> Rpt to get circle (O, R + r)
    S = r.lay_off_on_ray(d, Rpt, (1300, 920), seg_r, lr, hide_ray=True, hide_dir_pt=True)
    d.construct_circle(O, S); d.style(color="green", pattern="dashed", weight="medium")
    c_sum = g.Circle(O, 180.0 + lr)
    l_line = g.Line(L1, L2)

    pts = g.line_circle_intersect(l_line, c_sum)
    X1, X2 = pts[0], pts[1]
    avoid = [O, Rpt, L1, L2, S, X1, X2]
    d.construct_intersection(g.pick_safe_click_on_circle(c_sum, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_line(l_line, avoid, bounds=BOUNDS))
    d.label_point(X1, "X1"); d.label_point(X2, "X2")

    d.construct_circle_by_radius(X1, seg_r); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_circle_by_radius(X2, seg_r); d.style(color="blue", pattern="solid", weight="thick")
    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/secC_s14_ex17.png")
    d.drag_vertex(r2, [(360, 200), (300, 200), (330, 200)], step_dur=0.55)
    d.finish_problem("sketches/ch01/secC_s14_ex17_circle_tangent_center_on_line.gsp")


# §14 Ex. 18 (p. 21): Circle of radius r through A with tangent length t from B
def build_s14_18(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_secC_s14_ex18_circle_radius_pt_tangent_len.mp4")
    r1, r2, seg_r, lr = r.add_given_segment(d, (220, 200), (350, 200))  # r = 130
    t1, t2, seg_t, lt = r.add_given_segment(d, (220, 260), (460, 260))  # t = 240

    # Right triangle with legs r, t -> hypotenuse d = sqrt(r^2 + t^2) = 272.95
    P0 = (700, 440)
    d.add_point(P0)
    P1 = r.lay_off_on_ray(d, P0, (1000, 440), seg_t, lt)
    d.construct_segment(P0, P1); d.style(color="sky", pattern="dashed", weight="thin")
    d.construct_perp(P0, g.midpoint(P0, P1))
    P2 = r.lay_off_on_ray(d, P0, (700, 260), seg_r, lr, hide_ray=True, hide_dir_pt=True, ray_already_exists=True)
    d.construct_segment(P1, P2); d.style(color="red", pattern="dashed", weight="medium")
    seg_hyp = g.midpoint(P1, P2)
    ld = math.hypot(lr, lt)

    A, B = (780, 920), (1120, 920)
    d.add_point(A, "A"); d.add_point(B, "B")
    d.construct_circle_by_radius(A, seg_r); d.style(color="green", pattern="dashed", weight="medium")
    d.construct_circle_by_radius(B, seg_hyp); d.style(color="green", pattern="dashed", weight="medium")
    c_a, c_b = g.Circle(A, lr), g.Circle(B, ld)

    pts = g.circle_circle_intersect(c_a, c_b)
    X = pts[0] if pts[0][1] < pts[1][1] else pts[1]
    X_other = pts[1] if X == pts[0] else pts[0]
    avoid = [A, B, X, X_other]
    d.construct_intersection(g.pick_safe_click_on_circle(c_a, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_b, avoid, bounds=BOUNDS))
    d.label_point(X, "X")
    d.select_objects(X_other); d.hide_selected()

    d.construct_circle(X, A); d.style(color="blue", pattern="solid", weight="thick")
    d.invoke_tool("Tangents (Pt to Circle)", X, A, B)
    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/secC_s14_ex18.png")
    d.drag_vertex(t2, [(500, 260), (420, 260), (460, 260)], step_dur=0.55)
    d.finish_problem("sketches/ch01/secC_s14_ex18_circle_radius_pt_tangent_len.gsp")


# §14 Ex. 20 (p. 21): Triangle ABC given base BC, angle A, and bisector foot D on BC
def build_s14_20(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_secC_s14_ex20_tri_BC_A_bisector_foot.mp4")
    vA, ap1, ap2 = r.add_given_angle(d, (260, 300), len_ray=140, deg1=0, deg2=-58, label="A0")
    B, C = (760, 960), (1140, 960)
    D = (900, 960)
    d.add_point(B, "B"); d.add_point(C, "C")
    d.construct_segment(B, C)
    d.add_point(D, "D")  # snaps onto segment BC!

    _, c_loc7 = r.construct_locus7_circle(d, B, C, vA, ap1, ap2, above=True, seg_ab_exists=True, color="green")
    d.invoke_tool("Perp Bisector", B, C)
    pb_bc = g.perp_bisector(B, C)
    m_pts = g.line_circle_intersect(pb_bc, c_loc7)
    M = m_pts[0] if m_pts[0][1] > m_pts[1][1] else m_pts[1]
    M_top = m_pts[1] if M == m_pts[0] else m_pts[0]
    avoid = [B, C, D, M, M_top]
    pb_pt = g.pick_safe_click_on_line(pb_bc, avoid, bounds=BOUNDS)
    d.construct_intersection(pb_pt, g.pick_safe_click_on_circle(c_loc7, avoid, bounds=BOUNDS))
    d.label_point(M, "M")
    d.select_objects(M_top, pb_pt); d.hide_selected()

    # Line MD meets upper arc of c_loc7 at A!
    d.construct_line(M, D); d.style(color="sky", pattern="dashed", weight="thin")
    l_md = g.Line(M, D)
    a_pts = g.line_circle_intersect(l_md, c_loc7)
    A = a_pts[0] if g.dist(a_pts[0], M) > g.dist(a_pts[1], M) else a_pts[1]
    avoid2 = [B, C, D, M, A]
    d.construct_intersection(g.pick_safe_click_on_line(l_md, avoid2, bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_loc7, avoid2, bounds=BOUNDS), "A")

    r.draw_triangle(d, A, B, C, color="blue", weight="thick")
    d.construct_segment(A, D); d.style(color="red", pattern="dashed", weight="medium")
    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/secC_s14_ex20.png")
    d.drag_vertex(D, [(850, 960), (1030, 960), (900, 960)], step_dur=0.55)
    d.finish_problem("sketches/ch01/secC_s14_ex20_tri_BC_A_bisector_foot.gsp")


# §14 Ex. 21 (p. 21): Triangle ABC given base BC and angles alpha, beta of median AM_a with AB, AC
def build_s14_21(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_secC_s14_ex21_tri_BC_median_angles.mp4")
    # Adjacent given angles alpha = 32 deg, beta = 26 deg -> sum A = 58 deg!
    vA = (260, 320)
    p0 = (400, 320)
    p1 = (260 + 140 * math.cos(math.radians(-32)), 320 + 140 * math.sin(math.radians(-32)))
    p2 = (260 + 140 * math.cos(math.radians(-58)), 320 + 140 * math.sin(math.radians(-58)))
    d.add_point(vA, "A0"); d.add_point(p0); d.add_point(p1); d.add_point(p2)
    for pt in [p0, p1, p2]:
        d.construct_segment(vA, pt); d.style(color="red", pattern="solid", weight="medium")

    B, C = (760, 920), (1140, 920)
    d.add_point(B, "B"); d.add_point(C, "C")
    d.construct_segment(B, C)
    Ma = g.midpoint(B, C)
    d.construct_midpoint(Ma, "Ma")

    # Locus 7 circle on BC for angle A = alpha + beta = <p0-vA-p2
    _, c_loc7 = r.construct_locus7_circle(d, B, C, vA, p0, p2, above=True, seg_ab_exists=True, color="green")

    # On lower side of BC: ray BK at angle beta (<p1-vA-p2) below BC meets lower arc of c_loc7 at K!
    ray_bk = r.copy_angle_to_ray(d, vA, p1, p2, B, C, same_orientation=False, ray_dst_exists=True)
    d.style(color="sky", pattern="dashed", weight="thin")
    k_pts = g.line_circle_intersect(ray_bk, c_loc7)
    K = k_pts[0] if g.dist(k_pts[0], B) > g.dist(k_pts[1], B) else k_pts[1]
    ux, uy = ray_bk.direction()
    d.construct_intersection((B[0] + ux * (g.dist(B, K) + 90.0), B[1] + uy * (g.dist(B, K) + 90.0)),
                             g.pick_safe_click_on_circle(c_loc7, [B, C, Ma, K], bounds=BOUNDS), "K")

    # Line K Ma meets upper arc of c_loc7 at A!
    d.construct_line(K, Ma); d.style(color="sky", pattern="dashed", weight="thin")
    l_km = g.Line(K, Ma)
    a_pts = g.line_circle_intersect(l_km, c_loc7)
    A = a_pts[0] if g.dist(a_pts[0], K) > g.dist(a_pts[1], K) else a_pts[1]
    avoid = [B, C, Ma, K, A]
    d.construct_intersection(g.pick_safe_click_on_line(l_km, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_loc7, avoid, bounds=BOUNDS), "A")

    r.draw_triangle(d, A, B, C, color="blue", weight="thick")
    d.construct_segment(A, Ma); d.style(color="red", pattern="dashed", weight="medium")
    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/secC_s14_ex21.png")
    d.drag_vertex(p1, [(260 + 140 * math.cos(math.radians(-22)), 320 + 140 * math.sin(math.radians(-22))),
                       (260 + 140 * math.cos(math.radians(-40)), 320 + 140 * math.sin(math.radians(-40))), p1], step_dur=0.55)
    d.finish_problem("sketches/ch01/secC_s14_ex21_tri_BC_median_angles.gsp")


# §14 Ex. 22 (p. 21): Circumscribe tri ABC about given circle (I, r) given a=BC, <B, with B on line l
def build_s14_22(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_secC_s14_ex22_circumscribed_tri_a_B_line.mp4")
    a1, a2, seg_a, la = r.add_given_segment(d, (220, 200), (560, 200))  # a = 340
    vB, bp1, bp2 = r.add_given_angle(d, (260, 380), len_ray=150, deg1=0, deg2=-64, label="B0")

    I, Rpt = (960, 860), (1065, 860)  # r = 105
    L1, L2 = (560, 1020), (1440, 1020)
    d.add_point(I, "I"); d.add_point(Rpt); d.add_point(L1); d.add_point(L2)
    d.construct_circle(I, Rpt); d.style(color="green", pattern="solid", weight="medium")
    d.construct_segment(I, Rpt); seg_r = g.midpoint(I, Rpt); lr = 105.0
    d.construct_line(L1, L2); d.style(color="black", pattern="solid", weight="medium")
    c_i = g.Circle(I, lr)

    # Construct distance d = r / sin(B/2) via angle bisector of <B0 and parallel at distance r!
    d.construct_angle_bisector(bp1, vB, bp2); d.style(color="sky", pattern="dashed", weight="thin")
    bis_b = g.Line(vB, (vB[0] + 200 * math.cos(math.radians(-32)), vB[1] + 200 * math.sin(math.radians(-32))))
    _, par_r = r.construct_parallel_at_distance(d, vB, bp1, seg_r, lr, above=True, line_exists=True, color="sky")
    K = g.line_line_intersect(bis_b, par_r)
    d.construct_intersection((vB[0] + 260 * math.cos(math.radians(-32)), vB[1] + 260 * math.sin(math.radians(-32))),
                             g.pick_safe_click_on_line(par_r, [vB, bp1, bp2, K], bounds=BOUNDS))
    d.construct_segment(vB, K); seg_d = g.midpoint(vB, K); ld = g.dist(vB, K)

    # Circle (I, d) meets line l at B!
    d.construct_circle_by_radius(I, seg_d); d.style(color="sky", pattern="dashed", weight="thin")
    c_d = g.Circle(I, ld)
    l_line = g.Line(L1, L2)
    b_pts = g.line_circle_intersect(l_line, c_d)
    B = b_pts[0] if b_pts[0][0] < b_pts[1][0] else b_pts[1]
    B_other = b_pts[1] if B == b_pts[0] else b_pts[0]
    avoid = [I, Rpt, L1, L2, B, B_other]
    d.construct_intersection(g.pick_safe_click_on_circle(c_d, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_line(l_line, avoid, bounds=BOUNDS))
    d.label_point(B, "B")
    d.select_objects(B_other); d.hide_selected()

    # Tangents from B to (I, Rpt) -> two lines! Lay off BC = a on the lower-right tangent ray!
    d.invoke_tool("Tangents (Pt to Circle)", I, Rpt, B)
    tb = g.tangent_points_from_point(B, c_i)
    # Pick the tangent point with larger y (lower tangent = side BC) vs smaller y (upper = side BA)
    T_bc = tb[0] if tb[0][1] > tb[1][1] else tb[1]
    T_ba = tb[1] if T_bc == tb[0] else tb[0]
    l_bc, l_ba = g.Line(B, T_bc), g.Line(B, T_ba)
    ux, uy = l_bc.direction()
    if ux < 0:
        ux, uy = -ux, -uy
    C = (B[0] + ux * la, B[1] + uy * la)
    C_other = (B[0] - ux * la, B[1] - uy * la)
    d.construct_circle_by_radius(B, seg_a)
    c_a = g.Circle(B, la)
    avoid2 = [I, Rpt, L1, L2, B, C, C_other, T_bc, T_ba]
    ca_pt = g.pick_safe_click_on_circle(c_a, avoid2, bounds=BOUNDS)
    d.construct_intersection(ca_pt, g.pick_safe_click_on_line(l_bc, avoid2, bounds=BOUNDS))
    d.label_point(C, "C")
    d.select_objects(ca_pt, C_other); d.hide_selected()

    # Second tangent from C to (I, Rpt) meets ray BA at A!
    d.invoke_tool("Tangents (Pt to Circle)", I, Rpt, C)
    tc = g.tangent_points_from_point(C, c_i)
    T_ca = tc[0] if g.dist(tc[0], T_bc) > g.dist(tc[1], T_bc) else tc[1]
    l_ca = g.Line(C, T_ca)
    A = g.line_line_intersect(l_ba, l_ca)
    avoid3 = [I, Rpt, L1, L2, A, B, C, T_bc, T_ba, T_ca]
    d.construct_intersection(g.pick_safe_click_on_line(l_ba, avoid3, bounds=BOUNDS),
                             g.pick_safe_click_on_line(l_ca, avoid3, bounds=BOUNDS), "A")

    r.draw_triangle(d, A, B, C, color="blue", weight="thick")
    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/secC_s14_ex22.png")
    d.drag_vertex(a2, [(610, 200), (520, 200), (560, 200)], step_dur=0.55)
    d.finish_problem("sketches/ch01/secC_s14_ex22_circumscribed_tri_a_B_line.gsp")


# §14 Ex. 23 (p. 21): Triangle ABC given base BC, angle B, and angle theta = <BM_b C
def build_s14_23(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_secC_s14_ex23_tri_BC_B_median_ang.mp4")
    a1, a2, seg_a, la = r.add_given_segment(d, (220, 200), (600, 200))  # a = 380
    vB, bp1, bp2 = r.add_given_angle(d, (800, 290), len_ray=130, deg1=0, deg2=-58, label="B0")
    vT, tp1, tp2 = r.add_given_angle(d, (1120, 290), len_ray=130, deg1=0, deg2=-66, label="t0")

    B, X = (700, 1080), (1460, 1080)
    d.add_point(B, "B"); d.add_point(X)
    C = r.lay_off_on_ray(d, B, X, seg_a, la, label="C")
    d.construct_segment(B, C)
    Ma = g.midpoint(B, C)
    d.construct_midpoint(Ma, "Ma")

    # Ray BX at angle B; parallel through Ma is locus 1 of Mb!
    ray_ba = r.copy_angle_to_ray(d, vB, bp1, bp2, B, C, same_orientation=True, ray_dst_exists=True)
    d.style(color="sky", pattern="dashed", weight="thin")
    ux, uy = ray_ba.direction()
    d.construct_parallel(Ma, (B[0] + ux * 180.0, B[1] + uy * 180.0))
    d.style(color="sky", pattern="dashed", weight="medium")
    par_ma = g.parallel_line(Ma, ray_ba)

    # Locus 7 circle on BC for angle theta = locus 2 of Mb!
    _, c_loc7 = r.construct_locus7_circle(d, B, C, vT, tp1, tp2, above=True, seg_ab_exists=True, color="green")
    pts = g.line_circle_intersect(par_ma, c_loc7)
    Mb = pts[0] if pts[0][1] < pts[1][1] else pts[1]
    Mb_other = pts[1] if Mb == pts[0] else pts[0]
    avoid = [B, C, Ma, Mb, Mb_other]
    d.construct_intersection(g.pick_safe_click_on_line(par_ma, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_loc7, avoid, bounds=BOUNDS))
    d.label_point(Mb, "Mb")
    d.select_objects(Mb_other); d.hide_selected()

    # Line C Mb meets ray BA at A!
    d.construct_line(C, Mb); d.style(color="sky", pattern="dashed", weight="thin")
    l_cm = g.Line(C, Mb)
    A = g.line_line_intersect(l_cm, ray_ba)
    avoid2 = [B, C, Ma, Mb, A]
    d.construct_intersection(g.pick_safe_click_on_line(l_cm, avoid2, bounds=BOUNDS),
                             (B[0] + ux * (g.dist(B, A) + 90.0), B[1] + uy * (g.dist(B, A) + 90.0)), "A")

    r.draw_triangle(d, A, B, C, color="blue", weight="thick")
    d.construct_segment(B, Mb); d.style(color="red", pattern="dashed", weight="medium")
    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/secC_s14_ex23.png")
    d.drag_vertex(a2, [(650, 200), (540, 200), (600, 200)], step_dur=0.55)
    d.finish_problem("sketches/ch01/secC_s14_ex23_tri_BC_B_median_ang.gsp")


def main() -> None:
    which = sys.argv[1:] or ["s14_12", "s14_13", "s14_14", "s14_15", "s14_16",
                             "s14_17", "s14_18", "s14_20", "s14_21", "s14_22", "s14_23"]
    host, port, pw = discover_vnc_endpoint()
    vnc = VNCClient(host, port, pw)
    vnc.connect()
    d = GSPDriver(vnc, speed=1.20)
    jobs = {
        "s14_12": build_s14_12, "s14_13": build_s14_13, "s14_14": build_s14_14,
        "s14_15": build_s14_15, "s14_16": build_s14_16, "s14_17": build_s14_17,
        "s14_18": build_s14_18, "s14_20": build_s14_20, "s14_21": build_s14_21,
        "s14_22": build_s14_22, "s14_23": build_s14_23,
    }
    for key in which:
        print(f"=== Running {key} ===", flush=True)
        jobs[key](d)
    vnc.close()
    print("SEC C PART 3 COMPLETE!", flush=True)


if __name__ == "__main__":
    main()

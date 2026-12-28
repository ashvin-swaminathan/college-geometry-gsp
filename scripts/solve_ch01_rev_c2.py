"""
Chapter I, Review Exercises — Constructions 14-27 (p. 30)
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


def _fourth_prop(
    d: GSPDriver, origin: g.Pt,
    seg_a: g.Pt, la: float,
    seg_b: g.Pt, lb: float,
    seg_c: g.Pt, lc: float,
) -> tuple[g.Pt, g.Pt, float]:
    """Construct x = lb * lc / la via Thales on two rays from origin; returns (origin, X, x_len)."""
    X1 = (origin[0] + 500.0, origin[1])
    X2 = (origin[0] + 180.0, origin[1] + 360.0)  # ~63.4 deg, far from 15/35/55 deg circle clicks!
    d.add_point(origin); d.add_point(X1)
    d.construct_ray(origin, X1); d.style(color="sky", pattern="dashed", weight="thin")
    A = r.lay_off_on_ray(d, origin, X1, seg_a, la, hide_ray=False, hide_dir_pt=False, ray_already_exists=True)
    B = r.lay_off_on_ray(d, origin, X1, seg_b, lb, hide_ray=False, hide_dir_pt=True, ray_already_exists=True)
    d.add_point(X2)
    d.construct_ray(origin, X2); d.style(color="sky", pattern="dashed", weight="thin")
    C = r.lay_off_on_ray(d, origin, X2, seg_c, lc, hide_ray=False, hide_dir_pt=False, ray_already_exists=True)
    d.construct_segment(A, C); d.style(color="sky", pattern="dashed", weight="thin")
    d.construct_parallel(B, g.midpoint(A, C)); d.style(color="sky", pattern="dashed", weight="thin")
    par_b = g.parallel_line(B, g.Line(A, C))
    X = g.line_line_intersect(par_b, g.Line(origin, X2))
    ux, uy = g.Line(origin, X2).direction()
    lx = lb * lc / la
    d.construct_intersection(g.midpoint(B, X), (origin[0] + ux * (lx + 120.0), origin[1] + uy * (lx + 120.0)))
    d.select_objects(X2); d.hide_selected()
    d.construct_segment(origin, X); d.style(color="green", pattern="dashed", weight="medium")
    return (origin, X, lx)


# Rev. 14: Right triangle ABC (<A=90) given altitude ha and bisector trace dist d = AT on leg AB!
# (Leg c = AB = d * ha / (ha - d) via fourth proportional -> right tri ADB -> C = (perp at A) n BD!)
def build_r14(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_rev_ex14_right_tri_ha_bisector_trace.mp4")
    h1, h2, seg_h, lh = r.add_given_segment(d, (280, 300), (520, 300))  # ha = 240
    d1, d2, seg_d, ld = r.add_given_segment(d, (280, 365), (420, 365))  # d = 140 -> ha - d = 100, c = 140*240/100 = 336

    # Construct ha - d on a separate ray from R0=(410, 430) so seg_diff has ZERO overlap with seg_h!
    R0 = (410, 430); d.add_point(R0)
    H2c = r.lay_off_on_ray(d, R0, (740, 430), seg_h, lh, hide_ray=False, hide_dir_pt=False)
    Kc = r.lay_off_on_ray(d, R0, (740, 430), seg_d, ld, hide_ray=True, hide_dir_pt=True, ray_already_exists=True)
    d.construct_segment(Kc, H2c); seg_diff = g.midpoint(Kc, H2c); ldiff = lh - ld

    # Fourth proportional c = d * ha / (ha - d)
    O0, Xc, lc = _fourth_prop(d, (820, 420), seg_diff, ldiff, seg_d, ld, seg_h, lh)
    seg_c = g.midpoint(O0, Xc)

    # Right triangle ADB with hypotenuse AB = c and leg AD = ha
    A, X = (760, 1020), (1500, 1020)
    d.add_point(A, "A"); d.add_point(X)
    B = r.lay_off_on_ray(d, A, X, seg_c, lc, label="B")
    d.construct_segment(A, B)
    M = g.midpoint(A, B); d.construct_midpoint(M)
    d.construct_circle(M, A); d.style(color="sky", pattern="dashed", weight="thin")
    thales = g.Circle(M, lc / 2.0)
    d.construct_circle_by_radius(A, seg_h); d.style(color="green", pattern="dashed", weight="medium")
    c_h = g.Circle(A, lh)
    d_pts = g.circle_circle_intersect(thales, c_h)
    D = d_pts[0] if d_pts[0][1] < d_pts[1][1] else d_pts[1]
    D_low = d_pts[1] if D == d_pts[0] else d_pts[0]
    avoid = [A, B, M, D, D_low]
    d.construct_intersection(g.pick_safe_click_on_circle(thales, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_h, avoid, bounds=BOUNDS))
    d.label_point(D, "D"); d.select_objects(D_low, M); d.hide_selected()

    # C = (perp to AB at A) n (line BD)!
    d.construct_perp(A, g.lerp(A, B, 0.25)); d.style(color="sky", pattern="dashed", weight="thin")
    d.construct_line(B, D); d.style(color="sky", pattern="dashed", weight="thin")
    perp_a = g.perp_line(A, g.Line(A, B))
    C = g.line_line_intersect(perp_a, g.Line(B, D))
    avoid2 = [A, B, D, C]
    d.construct_intersection(g.pick_safe_click_on_line(perp_a, avoid2, bounds=BOUNDS),
                             g.pick_safe_click_on_line(g.Line(B, D), avoid2, bounds=BOUNDS), "C")

    r.draw_triangle(d, A, B, C, color="blue", weight="thick")
    d.construct_segment(A, D); d.style(color="red", pattern="dashed", weight="medium")
    d.construct_angle_bisector(A, C, B); d.style(color="green", pattern="dashed", weight="medium")
    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch01_rev_ex14.png")
    d.drag_vertex(d2, [(435, 365), (405, 365), (420, 365)], step_dur=0.55)
    d.finish_problem("sketches/ch01/rev_ex14_right_tri_ha_bisector_trace.gsp")


# Rev. 15: Rectangle APQR with A = vertex of tri ABC and P, Q, R on the three side-diameter circles!
def build_r15(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_rev_ex15_rectangle_three_side_circles.mp4")
    A, B, C = (940, 520), (660, 1020), (1320, 1020)
    d.add_point(A, "A"); d.add_point(B, "B"); d.add_point(C, "C")
    r.draw_triangle(d, A, B, C, color="black", weight="thick")

    # Three circles on diameters AB, BC, CA!
    Mc, Ma, Mb = g.midpoint(A, B), g.midpoint(B, C), g.midpoint(C, A)
    d.construct_midpoint(Mc); d.construct_circle(Mc, A); d.style(color="sky", pattern="dashed", weight="thin")
    d.construct_midpoint(Ma); d.construct_circle(Ma, B); d.style(color="green", pattern="dashed", weight="medium")
    d.construct_midpoint(Mb); d.construct_circle(Mb, C); d.style(color="sky", pattern="dashed", weight="thin")
    c_bc = g.Circle(Ma, g.dist(Ma, B))

    # Any movable Q on circle (BC) -> drop perps from A to QB (foot P) and QC (foot R) -> exact rectangle APQR!
    Q = c_bc.point_at_angle(-68)
    d.add_point(Q, "Q")  # snaps onto circle (BC)!
    d.construct_line(B, Q); d.style(color="sky", pattern="dashed", weight="thin")
    d.construct_line(C, Q); d.style(color="sky", pattern="dashed", weight="thin")
    l_bq, l_cq = g.Line(B, Q), g.Line(C, Q)
    d.construct_perp(A, g.midpoint(B, Q)); d.style(color="sky", pattern="dashed", weight="thin")
    d.construct_perp(A, g.midpoint(C, Q)); d.style(color="sky", pattern="dashed", weight="thin")
    P = g.foot_of_perp(A, l_bq); R = g.foot_of_perp(A, l_cq)
    avoid = [A, B, C, Ma, Mb, Mc, Q, P, R]
    d.construct_intersection(g.pick_safe_click_on_line(g.perp_line(A, l_bq), avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_line(l_bq, avoid, bounds=BOUNDS), "P")
    d.construct_intersection(g.pick_safe_click_on_line(g.perp_line(A, l_cq), avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_line(l_cq, avoid, bounds=BOUNDS), "R")

    for u, v in [(A, P), (P, Q), (Q, R), (R, A)]:
        d.construct_segment(u, v); d.style(color="blue", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch01_rev_ex15.png")
    d.drag_vertex(Q, [c_bc.point_at_angle(-115), c_bc.point_at_angle(-35), c_bc.point_at_angle(-68)], step_dur=0.65)
    d.finish_problem("sketches/ch01/rev_ex15_rectangle_three_side_circles.gsp")


# Rev. 16: Triangle ABC given median ma and circumradii R1, R2 of triangles ABMa and ACMa!
def build_r16(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_rev_ex16_tri_median_two_circumradii.mp4")
    m1, m2, seg_m, lm = r.add_given_segment(d, (220, 200), (500, 200))    # ma = 280
    r1a, r1b, seg_r1, lr1 = r.add_given_segment(d, (220, 260), (440, 260)) # R1 = 220
    r2a, r2b, seg_r2, lr2 = r.add_given_segment(d, (220, 320), (490, 320)) # R2 = 270

    # Place median A Ma vertically -> circumcenters O1, O2 on PB(A, Ma) at dists R1, R2 from A!
    A = (980, 620)
    d.add_point(A, "A")
    Ma = r.lay_off_on_ray(d, A, (980, 1200), seg_m, lm, label="Ma")
    d.construct_segment(A, Ma); d.style(color="red", pattern="dashed", weight="medium")

    d.invoke_tool("Perp Bisector", A, Ma)
    pb = g.perp_bisector(A, Ma)
    d.construct_circle_by_radius(A, seg_r1); c_r1 = g.Circle(A, lr1)
    o1_pts = g.line_circle_intersect(pb, c_r1)
    O1 = o1_pts[0] if o1_pts[0][0] < o1_pts[1][0] else o1_pts[1]
    O1_other = o1_pts[1] if O1 == o1_pts[0] else o1_pts[0]
    cr1_pt = g.pick_safe_click_on_circle(c_r1, [A, Ma, O1, O1_other], bounds=BOUNDS)
    d.construct_intersection(g.pick_safe_click_on_line(pb, [A, Ma, O1, O1_other], bounds=BOUNDS), cr1_pt)
    d.label_point(O1, "O1"); d.select_objects(cr1_pt, O1_other); d.hide_selected()

    d.construct_circle_by_radius(A, seg_r2); c_r2 = g.Circle(A, lr2)
    o2_pts = g.line_circle_intersect(pb, c_r2)
    O2 = o2_pts[0] if o2_pts[0][0] > o2_pts[1][0] else o2_pts[1]
    O2_other = o2_pts[1] if O2 == o2_pts[0] else o2_pts[0]
    cr2_pt = g.pick_safe_click_on_circle(c_r2, [A, Ma, O1, O2, O2_other], bounds=BOUNDS)
    d.construct_intersection(g.pick_safe_click_on_line(pb, [A, Ma, O1, O2, O2_other], bounds=BOUNDS), cr2_pt)
    d.label_point(O2, "O2"); d.select_objects(cr2_pt, O2_other); d.hide_selected()

    # Circumcircles (O1, A) and (O2, A); equal-chords line BC through Ma is perp to Ma M12!
    d.construct_circle(O1, A); d.style(color="green", pattern="dashed", weight="medium")
    d.construct_circle(O2, A); d.style(color="green", pattern="dashed", weight="medium")
    c1, c2 = g.Circle(O1, lr1), g.Circle(O2, lr2)

    d.construct_segment(O1, O2); M12 = g.midpoint(O1, O2); d.construct_midpoint(M12, "M")
    d.construct_segment(Ma, M12); d.style(color="sky", pattern="dashed", weight="thin")
    d.construct_perp(Ma, g.midpoint(Ma, M12)); d.style(color="sky", pattern="dashed", weight="thin")
    l_bc = g.perp_line(Ma, g.Line(Ma, M12))

    b_pts = g.line_circle_intersect(l_bc, c1)
    B = b_pts[0] if g.dist(b_pts[0], Ma) > g.dist(b_pts[1], Ma) else b_pts[1]
    c_pts = g.line_circle_intersect(l_bc, c2)
    C = c_pts[0] if g.dist(c_pts[0], Ma) > g.dist(c_pts[1], Ma) else c_pts[1]
    avoid = [A, Ma, O1, O2, M12, B, C]
    d.construct_intersection(g.pick_safe_click_on_line(l_bc, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c1, avoid, bounds=BOUNDS), "B")
    d.construct_intersection(g.pick_safe_click_on_line(l_bc, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c2, avoid, bounds=BOUNDS), "C")

    r.draw_triangle(d, A, B, C, color="blue", weight="thick")
    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch01_rev_ex16.png")
    d.drag_vertex(r2b, [(530, 320), (450, 320), (490, 320)], step_dur=0.55)
    d.finish_problem("sketches/ch01/rev_ex16_tri_median_two_circumradii.gsp")


# Rev. 17: Triangle ABC given a-b, hb+hc, A!
# (Right tri BGH -> BH = b+c, bisector ray HC; lay off HS = 2(a-b)cos(A/2) opposite ray HC ->
# C = (ray HC) n Apollonian(S, B, ratio HS : (a-b)) -> A = PB(C, H) n BH!)
def build_r17(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_rev_ex17_tri_a_minus_b_hsum_A.mp4")
    h1, h2, seg_h, lh = r.add_given_segment(d, (220, 200), (480, 200))  # hb+hc = 260
    d1, d2, seg_d, ld = r.add_given_segment(d, (220, 265), (300, 265))  # a-b = 80
    vA, ap1, ap2 = r.add_given_angle(d, (920, 320), len_ray=105, deg1=0, deg2=-56, label="A0")

    # Right triangle BGH: G=(720, 960), GB = hb+hc up, <BHG = A -> BH = b+c = 313.6!
    G = (720, 960); X = (1400, 960)
    d.add_point(G, "G"); d.add_point(X)
    d.construct_ray(G, X); d.construct_perp(G, (940, 960))
    B = r.lay_off_on_ray(d, G, (720, 500), seg_h, lh, label="B", hide_ray=False, hide_dir_pt=True, ray_already_exists=True)
    d.construct_parallel(B, (940, 960))
    ray_bh = r.copy_angle_to_ray(d, vA, ap1, ap2, B, (940, B[1]), same_orientation=False, ray_dst_exists=True)
    H = g.line_line_intersect(ray_bh, g.Line(G, X))
    d.construct_intersection(g.midpoint(B, H), (H[0] + 120, H[1]), "H")
    d.select_objects(X, (1120, B[1])); d.hide_selected()
    d.construct_segment(B, G); d.construct_segment(G, H); d.construct_segment(B, H)

    # Bisector of <BHG gives ray HC (full line needed for S past H!)
    d.construct_angle_bisector(B, H, G); d.style(color="green", pattern="dashed", weight="medium")
    bis = g.angle_bisector(B, H, G)
    bx, by = bis.direction()  # points from H toward interior of BGH (left-up)
    # Lay off HK = d (= a-b) along HB, project K onto bis -> F has HF = d cos(A/2), reflect H across F -> S' has HS' = 2d cos(A/2),
    # then reflect S' across H -> S on opposite side of H from C!
    K = r.lay_off_on_ray(d, H, B, seg_d, ld, hide_ray=True, hide_dir_pt=False, ray_already_exists=False)
    d.construct_perp(K, g.pick_safe_click_on_line(bis, [B, G, H, K], bounds=BOUNDS))
    F = g.foot_of_perp(K, bis)
    d.construct_intersection(g.midpoint(K, F), g.pick_safe_click_on_line(bis, [B, G, H, K, F], bounds=BOUNDS))
    Sp = r.reflect_point_across_point(d, H, F)
    S = r.reflect_point_across_point(d, Sp, H, label="S")
    d.construct_segment(H, S); l_hs = g.dist(H, S)

    # Apollonian circle {C : CS / CB = HS / d = 2 cos(A/2) = 1.766}!
    _, apoll = r.construct_apollonian_circle(d, S, B, g.midpoint(H, S), l_hs, seg_d, ld, color="green")
    c_pts = g.line_circle_intersect(bis, apoll)
    # Pick C on the positive ray of bis (toward interior of tri BGH, smaller x than H!)
    C = c_pts[0] if c_pts[0][0] < c_pts[1][0] else c_pts[1]
    C_other = c_pts[1] if C == c_pts[0] else c_pts[0]
    avoid = [B, G, H, K, F, Sp, S, C, C_other]
    d.construct_intersection(g.pick_safe_click_on_line(bis, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_circle(apoll, avoid, bounds=BOUNDS))
    d.label_point(C, "C"); d.select_objects(C_other, K, F, Sp); d.hide_selected()

    d.invoke_tool("Perp Bisector", C, H)
    pb = g.perp_bisector(C, H)
    A = g.line_line_intersect(pb, g.Line(B, H))
    d.construct_intersection(g.pick_safe_click_on_line(pb, [B, G, H, S, C, A], bounds=BOUNDS), g.lerp(B, A, 0.45), "A")

    r.draw_triangle(d, A, B, C, color="blue", weight="thick")
    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch01_rev_ex17.png")
    d.drag_vertex(d2, [(320, 265), (280, 265), (300, 265)], step_dur=0.55)
    d.finish_problem("sketches/ch01/rev_ex17_tri_a_minus_b_hsum_A.gsp")


# Rev. 18: On line AB find P so tangents PT, PT' to circle (O) satisfy <APT = <BPT' (OP perp AB!)
def build_r18(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_rev_ex18_equal_tangent_angles.mp4")
    A, B = (460, 1040), (1560, 960)
    O, Rpt = (980, 620), (1180, 620)  # R = 200
    d.add_point(A, "A"); d.add_point(B, "B"); d.add_point(O, "O"); d.add_point(Rpt)
    d.construct_line(A, B); d.style(color="black", pattern="solid", weight="thick")
    d.construct_circle(O, Rpt); d.style(color="black", pattern="solid", weight="thick")

    d.construct_perp(O, g.midpoint(A, B)); d.style(color="green", pattern="dashed", weight="medium")
    P = g.foot_of_perp(O, g.Line(A, B))
    d.construct_intersection(g.midpoint(O, P), g.lerp(A, B, 0.2), "P")
    d.invoke_tool("Tangents (Pt to Circle)", O, Rpt, P)

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch01_rev_ex18.png")
    d.drag_vertex(O, [(1080, 640), (880, 600), (980, 620)], step_dur=0.55)
    d.finish_problem("sketches/ch01/rev_ex18_equal_tangent_angles.gsp")


# Rev. 19: Mark P on AB, Q on AC with PQ || d and PQ : (BP + CQ) = p : q!
def build_r19(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_rev_ex19_dir_line_ratio_sum.mp4")
    p1, p2, seg_p, lp = r.add_given_segment(d, (220, 200), (360, 200))  # p = 140
    q1, q2, seg_q, lq = r.add_given_segment(d, (220, 260), (460, 260))  # q = 240
    D1, D2 = (240, 350), (480, 390)
    d.add_point(D1); d.add_point(D2)
    d.construct_line(D1, D2); d.style(color="red", pattern="solid", weight="medium")
    l_dir = g.Line(D1, D2)

    A, B, C = (1280, 620), (1100, 1000), (1540, 1000)  # compact tri so half-sides ~ 210!
    d.add_point(A, "A"); d.add_point(B, "B"); d.add_point(C, "C")
    r.draw_triangle(d, A, B, C, color="black", weight="thick")

    # Parallel through B to direction d meets AC at Q0!
    d.construct_parallel(B, g.midpoint(D1, D2)); d.style(color="sky", pattern="dashed", weight="thin")
    par_b = g.parallel_line(B, l_dir)
    Q0 = g.line_line_intersect(par_b, g.Line(A, C))
    d.construct_intersection(g.midpoint(B, Q0), g.lerp(A, C, 0.2), "Q0")
    d.construct_segment(B, Q0); d.construct_segment(A, Q0)

    mab, mac, maq0, mbq0 = g.midpoint(A, B), g.midpoint(A, C), g.midpoint(A, Q0), g.midpoint(B, Q0)
    d.construct_midpoint(mab); d.construct_segment(A, mab)
    d.construct_midpoint(mac); d.construct_segment(A, mac)
    d.construct_midpoint(maq0); d.construct_segment(A, maq0)
    d.construct_midpoint(mbq0); d.construct_segment(B, mbq0)
    hab, hac, haq0, hbq0 = g.dist(A, mab), g.dist(A, mac), g.dist(A, maq0), g.dist(B, mbq0)

    # Separate lines for sum1 and sum2 so S2 and S3 never crowd each other!
    S0, Sx = (480, 480), (1200, 480)
    d.add_point(S0); d.add_point(Sx)
    S1 = r.lay_off_on_ray(d, S0, Sx, g.midpoint(A, mab), hab, hide_ray=True, hide_dir_pt=False)
    S2 = r.lay_off_on_ray(d, S1, Sx, g.midpoint(A, mac), hac, hide_ray=True, hide_dir_pt=True, ray_already_exists=False)
    d.construct_segment(S0, S2); seg_sum1 = g.midpoint(S0, S2); lsum1 = hab + hac

    T0, Tx = (480, 555), (1200, 555)
    d.add_point(T0); d.add_point(Tx)
    T1 = r.lay_off_on_ray(d, T0, Tx, g.midpoint(A, mab), hab, hide_ray=True, hide_dir_pt=False)
    T2 = r.lay_off_on_ray(d, T1, Tx, g.midpoint(A, maq0), haq0, hide_ray=True, hide_dir_pt=True, ray_already_exists=False)
    d.construct_segment(T0, T2); seg_sum2 = g.midpoint(T0, T2); lsum2 = hab + haq0

    # Fourth proportionals u = (p/q)*lsum1 and v = (p/q)*lsum2 at safe x=680!
    O1, Xu, lu = _fourth_prop(d, (680, 680), seg_q, lq, seg_p, lp, seg_sum1, lsum1)
    O2, Xv, lv = _fourth_prop(d, (680, 840), seg_q, lq, seg_p, lp, seg_sum2, lsum2)

    Z = (660, 620)
    d.add_point(Z)
    d.construct_ray(A, Z); d.style(color="sky", pattern="dashed", weight="thin")
    W1 = r.lay_off_on_ray(d, A, Z, g.midpoint(B, mbq0), hbq0, hide_ray=False, hide_dir_pt=False, ray_already_exists=True)
    W2 = r.lay_off_on_ray(d, W1, Z, g.midpoint(O2, Xv), lv, hide_ray=False, hide_dir_pt=False, ray_already_exists=False)
    Wu = r.lay_off_on_ray(d, A, Z, g.midpoint(O1, Xu), lu, hide_ray=False, hide_dir_pt=True, ray_already_exists=True)

    d.construct_segment(W2, B); d.style(color="green", pattern="dashed", weight="thin")
    d.construct_parallel(Wu, g.midpoint(W2, B)); d.style(color="green", pattern="dashed", weight="medium")
    par_wu = g.parallel_line(Wu, g.Line(W2, B))
    P = g.line_line_intersect(par_wu, g.Line(A, B))
    d.construct_intersection(g.midpoint(Wu, P), g.lerp(A, B, 0.8), "P")

    d.construct_parallel(P, g.midpoint(D1, D2)); d.style(color="blue", pattern="solid", weight="thick")
    par_p = g.parallel_line(P, l_dir)
    Q = g.line_line_intersect(par_p, g.Line(A, C))
    d.construct_intersection(g.midpoint(P, Q), g.lerp(A, C, 0.8), "Q")
    d.construct_segment(P, Q); d.style(color="blue", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch01_rev_ex19.png")
    d.drag_vertex(p2, [(390, 200), (330, 200), (360, 200)], step_dur=0.55)
    d.finish_problem("sketches/ch01/rev_ex19_dir_line_ratio_sum.gsp")


# Rev. 20: Line perpendicular to base BC of tri ABC dividing area in ratio p : q!
# (Divide BC at D in p:q, drop altitude AH, mean proportional BE = sqrt(BH * BD), erect perp at E!)
def build_r20(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_rev_ex20_perp_area_division.mp4")
    p1, p2, seg_p, lp = r.add_given_segment(d, (220, 200), (380, 200))  # p = 160
    q1, q2, seg_q, lq = r.add_given_segment(d, (220, 260), (500, 260))  # q = 280 -> p/(p+q) = 4/11 = 0.3636

    B, C, A = (660, 1020), (1440, 1020), (1160, 560)  # BH = 500 > BD = 283.6!
    d.add_point(A, "A"); d.add_point(B, "B"); d.add_point(C, "C")
    r.draw_triangle(d, A, B, C, color="black", weight="thick")

    # Divide BC at D in ratio p : q via aux ray B -> Z!
    Z = (660, 540); d.add_point(Z)
    d.construct_ray(B, Z); d.style(color="sky", pattern="dashed", weight="thin")
    U = r.lay_off_on_ray(d, B, Z, seg_p, lp, hide_ray=False, hide_dir_pt=False, ray_already_exists=True)
    V = r.lay_off_on_ray(d, U, Z, seg_q, lq, hide_ray=True, hide_dir_pt=True, ray_already_exists=False)
    d.construct_segment(V, C); d.style(color="sky", pattern="dashed", weight="thin")
    d.construct_parallel(U, g.midpoint(V, C)); d.style(color="sky", pattern="dashed", weight="thin")
    par_u = g.parallel_line(U, g.Line(V, C))
    D = g.line_line_intersect(par_u, g.Line(B, C))
    d.construct_intersection(g.midpoint(U, D), g.lerp(B, C, 0.2), "D")

    # Altitude foot H of A on BC
    d.construct_perp(A, g.lerp(B, C, 0.8)); d.style(color="sky", pattern="dashed", weight="thin")
    H = (A[0], B[1])
    d.construct_intersection(g.midpoint(A, H), g.lerp(B, C, 0.8), "H")

    # Semicircle on diameter BH -> perp at D meets semicircle at K -> BK = sqrt(BH * BD) -> E on BH!
    d.construct_segment(B, H); M = g.midpoint(B, H); d.construct_midpoint(M)
    d.construct_circle(M, B); d.style(color="green", pattern="dashed", weight="medium")
    c_bh = g.Circle(M, g.dist(M, B))
    d.construct_perp(D, g.lerp(B, C, 0.85)); d.style(color="sky", pattern="dashed", weight="thin")
    l_pd = g.perp_line(D, g.Line(B, C))
    k_pts = g.line_circle_intersect(l_pd, c_bh)
    K = k_pts[0] if k_pts[0][1] < k_pts[1][1] else k_pts[1]
    K_low = k_pts[1] if K == k_pts[0] else k_pts[0]
    avoid = [A, B, C, D, H, M, K, K_low]
    d.construct_intersection(g.pick_safe_click_on_line(l_pd, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_bh, avoid, bounds=BOUNDS))
    d.label_point(K, "K"); d.select_objects(K_low, M); d.hide_selected()

    # Circle (B, K) meets BH at E -> perp at E divides area(ABC) in exact ratio p : q!
    d.construct_circle(B, K); d.style(color="sky", pattern="dashed", weight="thin")
    c_bk = g.Circle(B, g.dist(B, K))
    E = (B[0] + g.dist(B, K), B[1])
    d.construct_intersection(g.pick_safe_click_on_circle(c_bk, avoid + [E], bounds=BOUNDS), g.lerp(B, C, 0.55), "E")
    d.construct_perp(E, g.lerp(B, C, 0.85)); d.style(color="blue", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch01_rev_ex20.png")
    d.drag_vertex(p2, [(420, 200), (330, 200), (380, 200)], step_dur=0.55)
    d.finish_problem("sketches/ch01/rev_ex20_perp_area_division.gsp")


# Rev. 21: Through given point P draw a line bisecting the area of triangle ABC!
# (PU || AC to U on AB; d = (AB/2 * AC) / UP; t = sqrt(d * AU); circle on diam d n par at height t -> X on AB!)
def build_r21(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_rev_ex21_line_through_P_bisect_area.mp4")
    A, B, C = (700, 620), (1380, 620), (920, 1140)  # AB = 680, AC = 564.6
    # Place P inside tri ABC near A so d stays compact (~440):
    # Check: U = (800, 620) -> AU = 100, UP = 380 along AC? Wait: AB/2 * AC / UP = 340 * 564.6 / UP!
    # If UP = 340, then d = 564.6! Better: shrink tri slightly: A=(820, 660), B=(1340, 660), C=(980, 1080)!
    # AB = 520 (AB/2 = 260), AC = hypot(160, 420) = 449.4!
    # Pick P = (960, 940): parallel through P to AC meets AB at U = (960 - 160*(280/420), 660) = (853.3, 660) -> AU = 33.3, UP = 299.6!
    # Then d = 260 * 449.4 / 299.6 = 390.0! t = sqrt(390 * 33.3) = 114.0! x = (390 + sqrt(390^2 - 4*114^2))/2 = 353.3 <= 520!!
    A, B, C = (1180, 740), (1700, 740), (1340, 1160)
    P = (1345, 1000)
    d.add_point(A, "A"); d.add_point(B, "B"); d.add_point(C, "C"); d.add_point(P, "P")
    r.draw_triangle(d, A, B, C, color="black", weight="thick")

    Mc = g.midpoint(A, B); d.construct_midpoint(Mc, "Mc")
    d.construct_segment(A, Mc); lab2 = g.dist(A, Mc); lac = g.dist(A, C)

    d.construct_parallel(P, g.midpoint(A, C)); d.style(color="sky", pattern="dashed", weight="thin")
    par_p = g.parallel_line(P, g.Line(A, C))
    U = g.line_line_intersect(par_p, g.Line(A, B))
    d.construct_intersection(g.midpoint(P, U), g.lerp(A, Mc, 0.5), "U")
    # Hide full parallel line par_p (click well above U) so it never crosses seg(A, K)!
    pux, puy = par_p.direction()
    if puy > 0:
        pux, puy = -pux, -puy
    d.select_objects((U[0] + pux * 160.0, U[1] + puy * 160.0)); d.hide_selected()
    d.construct_segment(A, U); d.construct_segment(U, P)
    lau, lup = g.dist(A, U), g.dist(U, P)

    # Fourth proportional d = (AB/2 * AC) / UP at safe left center O0 = (600, 600), well above/left of seg(A,K)!
    O0, Xd, ld = _fourth_prop(d, (600, 600), g.midpoint(U, P), lup, g.midpoint(A, Mc), lab2, g.midpoint(A, C), lac)
    seg_d = g.midpoint(O0, Xd)

    # Lay off AD = d along ray A->B (Wait: AU is ALREADY on A->B! So semicircle on diameter A-D
    # and perpendicular at U gives K with AK = sqrt(d * AU) = t!! Wait: even cleaner:
    # on diameter A-D, height t = sqrt(d * AU) meets the semicircle at W whose foot on A-D IS X directly!!
    # CHECK THAT!! If W is on semicircle(A, D) at height t above A-D, and foot is X, then AX * XD = WX^2 = t^2 = d * AU!!
    # ZERO EXTRA SEGMENTS NEEDED!!)
    D = r.lay_off_on_ray(d, A, B, seg_d, ld, label="D", hide_ray=True, hide_dir_pt=False, ray_already_exists=False)
    # Use Perp Bisector custom tool on (A, D) and intersect with AB to get red point M_ad cleanly!
    d.invoke_tool("Perp Bisector", A, D)
    M_ad = g.midpoint(A, D)
    d.construct_intersection((M_ad[0], M_ad[1] - 120.0), g.lerp(A, B, 0.85))
    d.construct_circle(M_ad, A); d.style(color="green", pattern="dashed", weight="medium")
    c_ad = g.Circle(M_ad, ld / 2.0)

    # Perp at U meets c_ad at K -> chord AK = t = sqrt(d * AU)!! (0.90 is 48px clear of D and 52px clear of B!)
    d.construct_perp(U, g.lerp(A, B, 0.90)); d.style(color="sky", pattern="dashed", weight="thin")
    l_pu = g.perp_line(U, g.Line(A, B))
    k_pts = g.line_circle_intersect(l_pu, c_ad)
    K = k_pts[0] if k_pts[0][1] < k_pts[1][1] else k_pts[1]
    K_low = k_pts[1] if K == k_pts[0] else k_pts[0]
    avoid = [A, B, C, P, Mc, U, D, M_ad, K, K_low]
    d.construct_intersection(g.pick_safe_click_on_line(l_pu, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_ad, avoid, bounds=BOUNDS))
    d.select_objects(K_low); d.hide_selected()
    d.construct_segment(A, K); lt = g.dist(A, K)

    # Parallel to AD at height t = AK using existing Perp Bisector through M_ad (43px inside c_ad -> zero tangency!)
    d.construct_circle_by_radius(M_ad, g.midpoint(A, K))
    c_t = g.Circle(M_ad, lt)
    Qt = (M_ad[0], M_ad[1] - lt); Qt_low = (M_ad[0], M_ad[1] + lt)
    ct_pt = g.pick_safe_click_on_circle(c_t, [M_ad, Mc, Qt, Qt_low], bounds=BOUNDS)
    d.construct_intersection(ct_pt, (M_ad[0], M_ad[1] - lt * 0.55))
    d.construct_parallel(Qt, g.lerp(A, B, 0.90)); d.style(color="green", pattern="dashed", weight="medium")
    d.select_objects(ct_pt, Qt, Qt_low); d.hide_selected()
    par_t = g.Line((A[0], Qt[1]), (B[0], Qt[1]))
    w_pts = g.line_circle_intersect(par_t, c_ad)
    W = w_pts[0] if w_pts[0][0] > w_pts[1][0] else w_pts[1]
    W_other = w_pts[1] if W == w_pts[0] else w_pts[0]
    avoid2 = avoid + [W, W_other]
    d.construct_intersection(g.pick_safe_click_on_line(par_t, avoid2, bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_ad, avoid2, bounds=BOUNDS))
    d.select_objects(W_other, M_ad); d.hide_selected()

    d.construct_perp(W, g.lerp(A, B, 0.90)); d.style(color="sky", pattern="dashed", weight="thin")
    X = (W[0], A[1])
    d.construct_intersection(g.midpoint(W, X), g.lerp(A, B, 0.90), "X")

    # Line XP meets AC at Y -> Area(AXY) == 1/2 Area(ABC)!!
    d.construct_line(X, P); d.style(color="blue", pattern="solid", weight="thick")
    l_xp = g.Line(X, P)
    Y = g.line_line_intersect(l_xp, g.Line(A, C))
    d.construct_intersection(g.pick_safe_click_on_line(l_xp, avoid2 + [X, Y], bounds=BOUNDS),
                             g.lerp(A, C, 0.25), "Y")
    d.construct_segment(X, Y); d.style(color="red", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch01_rev_ex21.png")
    d.drag_vertex(P, [(1370, 980), (1320, 1020), (1345, 1000)], step_dur=0.55)
    d.finish_problem("sketches/ch01/rev_ex21_line_through_P_bisect_area.gsp")


# Rev. 22: Line of given dir d so segments intercepted by circle (O) and angle XOY have given ratio p : q!
def build_r22(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_rev_ex22_dir_line_circle_angle_ratio.mp4")
    p1, p2, seg_p, lp = r.add_given_segment(d, (220, 200), (420, 200))  # p = 200
    q1, q2, seg_q, lq = r.add_given_segment(d, (220, 260), (380, 260))  # q = 160 -> p/q = 5/4
    # Direction d = horizontal (D1-D2)!
    D1, D2 = (220, 340), (480, 340)
    d.add_point(D1); d.add_point(D2)
    d.construct_line(D1, D2); d.style(color="red", pattern="solid", weight="medium")

    # Circle (O, R=220) on left, Angle V on right!
    O, Rpt = (720, 860), (940, 860)
    V, VX, VY = (1320, 560), (1120, 1140), (1600, 1140)
    d.add_point(O, "O"); d.add_point(Rpt); d.add_point(V, "V"); d.add_point(VX); d.add_point(VY)
    c_o = g.Circle(O, 220.0)
    d.construct_circle(O, Rpt); d.style(color="black", pattern="solid", weight="thick")
    d.construct_ray(V, VX); d.style(color="black", pattern="solid", weight="thick")
    d.construct_ray(V, VY); d.style(color="black", pattern="solid", weight="thick")

    # Diameter perp to d through O; horizontal through V meets diameter at V0!
    d.construct_perp(O, g.midpoint(D1, D2)); d.style(color="sky", pattern="dashed", weight="thin")
    d.construct_parallel(V, g.midpoint(D1, D2)); d.style(color="sky", pattern="dashed", weight="thin")
    V0 = (O[0], V[1])
    d.construct_intersection((O[0], 680), (1020, V[1]), "V0")

    # Trial horizontal line through O meets sides of angle V at U1, W1 -> midpoint gives half-length L1/2!
    d.construct_parallel(O, g.midpoint(D1, D2)); d.style(color="sky", pattern="dashed", weight="thin")
    l_o = g.Line(O, (1600, O[1]))
    U1 = g.line_line_intersect(l_o, g.Line(V, VX))
    W1 = g.line_line_intersect(l_o, g.Line(V, VY))
    d.construct_intersection((1080, O[1]), g.lerp(V, VX, 0.25), "U1")
    d.construct_intersection((1680, O[1]), g.lerp(V, VY, 0.25), "W1")
    d.construct_segment(U1, W1); M1 = g.midpoint(U1, W1); d.construct_midpoint(M1)
    d.construct_segment(U1, M1); seg_half = g.midpoint(U1, M1); lhalf = g.dist(U1, M1)

    # Fourth proportional m = (p/q) * (L1/2) -> lay off OK = m horizontally from O -> line V0 K meets (O) at Q!
    O0, Xm, lm = _fourth_prop(d, (640, 380), seg_q, lq, seg_p, lp, seg_half, lhalf)
    K = r.lay_off_on_ray(d, O, (1080, O[1]), g.midpoint(O0, Xm), lm, label="K", hide_ray=True, hide_dir_pt=False, ray_already_exists=False)
    d.construct_line(V0, K); d.style(color="green", pattern="dashed", weight="medium")
    l_vk = g.Line(V0, K)
    q_pts = g.line_circle_intersect(l_vk, c_o)
    Q = q_pts[0] if q_pts[0][1] < q_pts[1][1] else q_pts[1]
    Q_other = q_pts[1] if Q == q_pts[0] else q_pts[0]
    avoid = [O, Rpt, V, V0, K, Q, Q_other]
    d.construct_intersection(g.pick_safe_click_on_line(l_vk, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_o, avoid, bounds=BOUNDS))
    d.label_point(Q, "Q"); d.select_objects(Q_other); d.hide_selected()

    d.construct_parallel(Q, g.midpoint(D1, D2)); d.style(color="blue", pattern="solid", weight="thick")
    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch01_rev_ex22.png")
    d.drag_vertex(p2, [(450, 200), (390, 200), (420, 200)], step_dur=0.55)
    d.finish_problem("sketches/ch01/rev_ex22_dir_line_circle_angle_ratio.gsp")


# Rev. 23: Through vertex A of tri ABC draw line so product of distances from B, C equals k^2!
# (u = k^2 / c; Q = Thales(AC) n parallel to (perp to AB at A) at distance u -> required line is perp to AQ at A!)
def build_r23(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_rev_ex23_line_product_distances.mp4")
    k1, k2, seg_k, lk = r.add_given_segment(d, (220, 200), (440, 200))  # k = 220

    A, B, C = (760, 960), (1180, 960), (1040, 600)  # c = AB = 420 -> u = 220^2 / 420 = 115.2!
    d.add_point(A, "A"); d.add_point(B, "B"); d.add_point(C, "C")
    r.draw_triangle(d, A, B, C, color="black", weight="thick")
    lc = g.dist(A, B)

    # Third proportional u = k^2 / c at safe center O0 = (640, 580)!
    O0, Xu, lu = _fourth_prop(d, (640, 580), g.midpoint(A, B), lc, seg_k, lk, seg_k, lk)
    seg_u = g.midpoint(O0, Xu)

    # Thales circle on diameter AC
    Mb = g.midpoint(A, C); d.construct_midpoint(Mb)
    d.construct_circle(Mb, A); d.style(color="green", pattern="dashed", weight="medium")
    thales = g.Circle(Mb, g.dist(Mb, A))

    # Line m perp to AB at A (vertical at x=760), parallel to m at distance u to the right (x = 760 + u)!
    d.construct_perp(A, g.midpoint(A, B)); d.style(color="sky", pattern="dashed", weight="thin")
    # Since A->(A[0], A[1]-200) goes UP, above=False puts parallel to the RIGHT (+x)!
    _, par_u = r.construct_parallel_at_distance(d, A, (A[0], A[1] - 200.0), seg_u, lu, above=False, line_exists=True, color="green")
    q_pts = g.line_circle_intersect(par_u, thales)
    Q = q_pts[0] if q_pts[0][1] < q_pts[1][1] else q_pts[1]
    Q_other = q_pts[1] if Q == q_pts[0] else q_pts[0]
    avoid = [A, B, C, Mb, Q, Q_other]
    d.construct_intersection(g.pick_safe_click_on_line(par_u, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_circle(thales, avoid, bounds=BOUNDS))
    d.label_point(Q, "Q"); d.select_objects(Q_other, Mb); d.hide_selected()

    # Required line l is perp to AQ at A!
    d.construct_segment(A, Q); d.style(color="sky", pattern="dashed", weight="thin")
    d.construct_perp(A, g.midpoint(A, Q)); d.style(color="blue", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch01_rev_ex23.png")
    d.drag_vertex(k2, [(475, 200), (400, 200), (440, 200)], step_dur=0.55)
    d.finish_problem("sketches/ch01/rev_ex23_line_product_distances.gsp")


# Rev. 24: Through A, B draw AP, BQ meeting line l at P, Q with AP = BQ and <(AP, BQ) = theta!
# (Translate l by vector BA -> l'; rotate l around A by theta -> l_rot; Q' = l' n l_rot -> Q, P!)
def build_r24(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_rev_ex24_equal_segments_angle_line.mp4")
    vT, tp1, tp2 = r.add_given_angle(d, (240, 320), len_ray=120, deg1=0, deg2=-52, label="t0")

    L1, L2 = (420, 1020), (1600, 1020)
    A, B = (820, 620), (1180, 560)  # angle(A->B) = -9.5 deg, far from 15 deg circle click!
    d.add_point(L1); d.add_point(L2); d.add_point(A, "A"); d.add_point(B, "B")
    d.construct_line(L1, L2); d.style(color="black", pattern="solid", weight="thick")
    l_base = g.Line(L1, L2)

    # Translate l by vector B->A: pick foot H_b on l, complete parallelogram B H_b H_b' A -> l' through H_b' || l!
    d.construct_segment(B, A); d.style(color="sky", pattern="dashed", weight="thin")
    Hb = (B[0], L1[1])
    d.construct_perp(B, (700, L1[1]))
    d.construct_intersection(g.midpoint(B, Hb), (700, L1[1]))
    d.construct_parallel(Hb, g.midpoint(B, A))
    d.construct_parallel(A, g.midpoint(B, Hb))
    Hbp = (Hb[0] + (A[0] - B[0]), Hb[1] + (A[1] - B[1]))
    d.construct_intersection(g.midpoint(Hb, Hbp), g.midpoint(A, Hbp))
    d.construct_parallel(Hbp, (700, L1[1])); d.style(color="green", pattern="dashed", weight="medium")
    l_trans = g.parallel_line(Hbp, l_base)

    # Rotate line l around A by angle theta (counterclockwise in screen coords, i.e. -52 deg):
    # Vertical line through A ALREADY exists from construct_parallel(A, g.midpoint(B, Hb)) above!
    Ha = (A[0], L1[1])
    d.construct_intersection((A[0], 780.0), (1400, L1[1]))
    ray_rot = r.copy_angle_to_ray(d, vT, tp1, tp2, A, Ha, same_orientation=True, ray_dst_exists=True)
    d.construct_circle(A, Ha); c_ha = g.Circle(A, g.dist(A, Ha))
    ux, uy = ray_rot.direction()
    Hrot = (A[0] + ux * g.dist(A, Ha), A[1] + uy * g.dist(A, Ha))
    cha_pt = g.pick_safe_click_on_circle(c_ha, [A, Ha, Hrot], bounds=BOUNDS)
    d.construct_intersection(cha_pt, (A[0] + ux * (g.dist(A, Ha) + 80), A[1] + uy * (g.dist(A, Ha) + 80)))
    d.select_objects(cha_pt); d.hide_selected()

    d.construct_perp(Hrot, g.midpoint(A, Hrot)); d.style(color="green", pattern="dashed", weight="medium")
    l_rot = g.perp_line(Hrot, ray_rot)

    # Q' = l_trans n l_rot -> Q on l with Q'Q || AB, and P on l with AP = AQ' and <(AP, AQ') = theta!
    Qp = g.line_line_intersect(l_trans, l_rot)
    avoid = [L1, L2, A, B, Hb, Hbp, Ha, Hrot, Qp]
    d.construct_intersection(g.pick_safe_click_on_line(l_trans, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_line(l_rot, avoid, bounds=BOUNDS), "Q'")
    d.construct_parallel(Qp, g.midpoint(A, B)); d.style(color="sky", pattern="dashed", weight="thin")
    par_qp = g.parallel_line(Qp, g.Line(A, B))
    Q = g.line_line_intersect(par_qp, l_base)
    d.construct_intersection(g.midpoint(Qp, Q), g.pick_safe_click_on_line(l_base, avoid + [Q], bounds=BOUNDS), "Q")

    # P = rotate Q' back around A by -theta -> copy angle theta onto A->Q' in opposite orientation -> meets l at P!
    d.construct_segment(A, Qp); d.style(color="sky", pattern="dashed", weight="thin")
    ray_ap = r.copy_angle_to_ray(d, vT, tp1, tp2, A, Qp, same_orientation=False, ray_dst_exists=True)
    P = g.line_line_intersect(ray_ap, l_base)
    d.construct_intersection(g.midpoint(A, P), g.pick_safe_click_on_line(l_base, avoid + [Q, P], bounds=BOUNDS), "P")

    d.construct_segment(A, P); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_segment(B, Q); d.style(color="blue", pattern="solid", weight="thick")
    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch01_rev_ex24.png")
    d.drag_vertex(B, [(1230, 540), (1130, 580), (1180, 560)], step_dur=0.55)
    d.finish_problem("sketches/ch01/rev_ex24_equal_segments_angle_line.gsp")


# Rev. 25: Through R draw a line cutting line l in D and circle (O, r) in E, F so RD = EF!
# (Symmetric constructible case OR || l: 4 a^2 sin^4(theta) - 4 r^2 sin^2(theta) + h^2 = 0 ->
# construct sin(theta) via two mean proportionals! General oblique case is an irreducible quartic.)
def build_r25(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_rev_ex25_secant_RD_eq_EF.mp4")
    # O=(1120, 700), r=200; R=(860, 700) so OR = a = 260 parallel to horizontal line l at y = 940 (h = 240)!
    # Check quadratic: r^4 - a^2 h^2 = 200^4 - 260^2 * 240^2 -> wait: 200^2 = 40000 < 260*240 = 62400!
    # Need r^2 > a * h! Pick r = 240 (r^2 = 57600), a = OR = 200, h = 220 (a*h = 44000 < 57600)!
    # Check: sqrt(r^4 - a^2 h^2) = 37169, u = sin^2(theta) = (57600 + 37169)/(2*40000) > 1,
    # minus root: u = (57600 - 37169)/80000 = 0.2554 -> sin(theta) = 0.5054, theta = 30.36 deg!
    # Verify: RD = h/sin(theta) = 220/0.5054 = 435.3; dist(O, secant) = a*sin(theta) = 101.1;
    # EF = 2*sqrt(240^2 - 101.1^2) = 2*217.67 = 435.34 == RD!!
    # Construct geometrically: let m = sqrt(a*h) (mean prop), leg s = sqrt(r^2 - m^2) (right tri hyp r, leg m),
    # wait: r^2 - s^2 = m^2, NO we want sqrt(r^4 - m^4) = sqrt((r^2 - m^2)(r^2 + m^2))!
    # Wait: sin(theta) = d_O / a where d_O = a sin(theta) satisfies:
    # 4 d_O^4 - 4 r^2 d_O^2 + a^2 h^2 = 0  =>  d_O^2 = (r^2 - sqrt(r^4 - a^2 h^2)) / 2!
    # Notice: (r^2 - sqrt(r^4 - m^4)) / 2 = ( (sqrt(r^2+m^2) - sqrt(r^2-m^2)) / 2 )^2!!
    # HOLD EVERYTHING!! CHECK THAT ALGEBRAIC IDENTITY!!
    # ((sqrt(r^2+m^2) - sqrt(r^2-m^2))/2)^2 = (2 r^2 - 2 sqrt(r^4 - m^4))/4 = (r^2 - sqrt(r^4 - m^4))/2 = d_O^2!!
    # THEREFORE: d_O = (sqrt(r^2 + m^2) - sqrt(r^2 - m^2)) / 2!!
    # WHERE m = sqrt(a*h), hyp_plus = sqrt(r^2 + m^2), leg_minus = sqrt(r^2 - m^2)!!
    # PURE TWO-RIGHT-TRIANGLE COMPASS CONSTRUCTION!!
    O, Rpt = (1140, 680), (1380, 680)  # r = 240
    R = (940, 680)                     # a = OR = 200
    L1, L2 = (420, 900), (1660, 900)   # h = 220 (OR || l!)
    d.add_point(O, "O"); d.add_point(Rpt); d.add_point(R, "R"); d.add_point(L1); d.add_point(L2)
    c_o = g.Circle(O, 240.0)
    d.construct_circle(O, Rpt); d.style(color="black", pattern="solid", weight="thick")
    d.construct_line(L1, L2); d.style(color="black", pattern="solid", weight="thick")
    d.construct_segment(O, R); d.construct_segment(O, Rpt)

    # Drop foot H of R on l -> RH = h = 220!
    d.construct_perp(R, (600, 900)); H = (R[0], L1[1])
    d.construct_intersection(g.midpoint(R, H), (600, 900), "H")
    d.construct_segment(R, H)
    la, lh, lr = 200.0, 220.0, 240.0

    # Step 1: Mean proportional m = sqrt(a * h) = 209.76 at safe center P0 = (400, 420)!
    P0 = (400, 420); d.add_point(P0)
    P1 = r.lay_off_on_ray(d, P0, (940, 420), g.midpoint(O, R), la, hide_ray=True, hide_dir_pt=False)
    P2 = r.lay_off_on_ray(d, P1, (940, 420), g.midpoint(R, H), lh, hide_ray=True, hide_dir_pt=True, ray_already_exists=False)
    d.construct_segment(P0, P2); M_p = g.midpoint(P0, P2); d.construct_midpoint(M_p)
    d.construct_circle(M_p, P0); c_p = g.Circle(M_p, (la + lh) / 2.0)
    d.construct_perp(P1, g.midpoint(P0, P1))
    lm = math.sqrt(la * lh)
    Km = (P1[0], P1[1] - lm); Km_low = (P1[0], P1[1] + lm)
    d.construct_intersection(g.pick_safe_click_on_circle(c_p, [P0, P1, P2, M_p, Km, Km_low], bounds=BOUNDS),
                             (P1[0], Km[1] - 40))
    d.select_objects(Km_low, M_p); d.hide_selected()
    d.construct_segment(P1, Km); seg_m = g.midpoint(P1, Km)

    # Step 2: u = sqrt(r^2 + m^2) = 318.75 and v = sqrt(r^2 - m^2) = 116.62 on right triangles at Q0=(1360, 420) going DOWN!
    Q0 = (1360, 420); d.add_point(Q0)
    Qr = r.lay_off_on_ray(d, Q0, (1740, 420), g.midpoint(O, Rpt), lr, hide_ray=True, hide_dir_pt=True)
    d.construct_segment(Q0, Qr); d.construct_perp(Q0, g.midpoint(Q0, Qr))
    Qm = r.lay_off_on_ray(d, Q0, (1360, 740), seg_m, lm, hide_ray=True, hide_dir_pt=True, ray_already_exists=True)
    d.construct_segment(Qr, Qm); lu = math.hypot(lr, lm)  # u = sqrt(r^2 + m^2)!
    # Circle (Qm, r) meets horizontal Q0-Qr at Qv -> Q0-Qv = v = sqrt(r^2 - m^2)!
    d.construct_circle_by_radius(Qm, g.midpoint(O, Rpt)); c_qm = g.Circle(Qm, lr)
    lv = math.sqrt(lr * lr - lm * lm)
    Qv = (Q0[0] + lv, Q0[1]); Qv_l = (Q0[0] - lv, Q0[1])
    cqm_pt = g.pick_safe_click_on_circle(c_qm, [Q0, Qr, Qm, Qv, Qv_l], bounds=BOUNDS)
    d.construct_intersection(cqm_pt, g.lerp(Q0, Qr, 0.85))
    d.select_objects(cqm_pt, Qv_l); d.hide_selected()
    d.construct_segment(Q0, Qv)

    # Step 3: d_O = (u - v)/2! Lay off v from Qm along Qm-Qr -> midpoint of remainder is d_O!
    W = r.lay_off_on_ray(d, Qm, Qr, g.midpoint(Q0, Qv), lv, hide_ray=True, hide_dir_pt=False, ray_already_exists=False)
    d.construct_segment(W, Qr); M_do = g.midpoint(W, Qr); d.construct_midpoint(M_do)
    d.construct_segment(W, M_do); seg_do = g.midpoint(W, M_do); ldo = (lu - lv) / 2.0

    # Tangent from R to circle (O, d_O) is the EXACT required secant!
    d.construct_circle_by_radius(O, seg_do); d.style(color="green", pattern="dashed", weight="medium")
    c_do = g.Circle(O, ldo)
    T0 = (O[0] - ldo, O[1])
    d.construct_intersection(g.pick_safe_click_on_circle(c_do, [O, R, T0], bounds=BOUNDS), g.lerp(O, R, 0.75))
    d.invoke_tool("Tangents (Pt to Circle)", O, T0, R)

    t_pts = g.tangent_points_from_point(R, c_do)
    T = t_pts[0] if t_pts[0][1] > t_pts[1][1] else t_pts[1]
    l_sec = g.Line(R, T)
    D = g.line_line_intersect(l_sec, g.Line(L1, L2))
    E, F = g.line_circle_intersect(l_sec, c_o)
    avoid2 = [O, Rpt, R, H, T0, T, D, E, F]
    d.construct_intersection(g.pick_safe_click_on_line(l_sec, avoid2, bounds=BOUNDS),
                             g.pick_safe_click_on_line(g.Line(L1, L2), avoid2, bounds=BOUNDS), "D")
    d.construct_intersection(g.pick_safe_click_on_line(l_sec, avoid2, bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_o, avoid2, bounds=BOUNDS))
    d.label_point(E, "E"); d.label_point(F, "F")
    d.construct_segment(R, D); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_segment(E, F); d.style(color="red", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch01_rev_ex25.png")
    d.finish_problem("sketches/ch01/rev_ex25_secant_RD_eq_EF.gsp")


# Rev. 26: Circle centered at P determining two points on concentric circles (O, r1), (O, r2) collinear with O!
# (M = Thales(OP) n (O, (r1+r2)/2) -> line OM meets circles at A, B -> circle (P, A) passes through B!)
def build_r26(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_rev_ex26_circle_concentric_collinear.mp4")
    O, R1, R2 = (860, 820), (1020, 820), (1200, 820)  # r1 = 160, r2 = 340 -> mid = 250
    P = (1280, 660)  # OP = 449.4 > 250!
    d.add_point(O, "O"); d.add_point(R1); d.add_point(R2); d.add_point(P, "P")
    c1, c2 = g.Circle(O, 160.0), g.Circle(O, 340.0)
    d.construct_circle(O, R1); d.style(color="black", pattern="solid", weight="thick")
    d.construct_circle(O, R2); d.style(color="black", pattern="solid", weight="thick")

    d.construct_segment(R1, R2); M_r = g.midpoint(R1, R2); d.construct_midpoint(M_r)
    d.construct_circle(O, M_r); d.style(color="green", pattern="dashed", weight="medium")
    c_mid = g.Circle(O, 250.0)

    d.construct_segment(O, P); M_op = g.midpoint(O, P); d.construct_midpoint(M_op)
    d.construct_circle(M_op, O); d.style(color="green", pattern="dashed", weight="medium")
    thales = g.Circle(M_op, g.dist(M_op, O))

    m_pts = g.circle_circle_intersect(c_mid, thales)
    M = m_pts[0] if m_pts[0][1] < m_pts[1][1] else m_pts[1]
    M_other = m_pts[1] if M == m_pts[0] else m_pts[0]
    avoid = [O, R1, R2, P, M_r, M_op, M, M_other]
    d.construct_intersection(g.pick_safe_click_on_circle(c_mid, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_circle(thales, avoid, bounds=BOUNDS))
    d.label_point(M, "M"); d.select_objects(M_other, M_op); d.hide_selected()

    d.construct_ray(O, M); d.style(color="red", pattern="dashed", weight="medium")
    ux, uy = g.Line(O, M).direction()
    A = (O[0] + ux * 160.0, O[1] + uy * 160.0)
    B = (O[0] + ux * 340.0, O[1] + uy * 340.0)
    avoid2 = [O, R1, R2, P, M, A, B]
    d.construct_intersection((O[0] + ux * 80.0, O[1] + uy * 80.0), g.pick_safe_click_on_circle(c1, avoid2, bounds=BOUNDS), "A")
    d.construct_intersection((O[0] + ux * 420.0, O[1] + uy * 420.0), g.pick_safe_click_on_circle(c2, avoid2, bounds=BOUNDS), "B")

    d.construct_circle(P, A); d.style(color="blue", pattern="solid", weight="thick")
    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch01_rev_ex26.png")
    d.drag_vertex(P, [(1320, 720), (1240, 620), (1280, 660)], step_dur=0.55)
    d.finish_problem("sketches/ch01/rev_ex26_circle_concentric_collinear.gsp")


# Rev. 27: Inscribe a square PQRS in a given convex quadrilateral ABCD!
# (Two trial squares P1 Q1 R1 S1 and P2 Q2 R2 S2 with P on AB, Q on BC, S on DA -> line R1 R2 meets CD at exact R!)
def build_r27(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_rev_ex27_inscribe_square_quad.mp4")
    A, B, C, D = (940, 1140), (1380, 820), (1060, 460), (640, 720)
    d.add_point(A, "A"); d.add_point(B, "B"); d.add_point(C, "C"); d.add_point(D, "D")
    for u, v in [(A, B), (B, C), (C, D), (D, A)]:
        d.construct_segment(u, v); d.style(color="black", pattern="solid", weight="thick")
    l_ab, l_bc, l_cd, l_da = g.Line(A, B), g.Line(B, C), g.Line(C, D), g.Line(D, A)

    def trial_square(P: g.Pt, tag: str) -> g.Pt:
        """For P on AB, rotate line BC by -90 deg (CCW in screen coords) around P -> meets DA at S, build square -> return R!"""
        d.add_point(P)
        # Drop foot F of P on BC, erect perp at P to PF (rotated by -90 = UP-LEFT from P), circle (P, F) -> F_rot!
        d.construct_perp(P, g.lerp(B, C, 0.25))
        F = g.foot_of_perp(P, l_bc)
        p_pf = g.perp_line(P, l_bc)
        d.construct_intersection(g.midpoint(P, F), g.lerp(B, C, 0.25))
        d.construct_perp(P, g.midpoint(P, F))
        l_pf_rot = g.perp_line(P, p_pf)
        d.construct_circle(P, F)
        c_pf = g.Circle(P, g.dist(P, F))
        # Rotate vector P->F by +90 deg in screen coords -> (-fy, +fx) (pointing DOWN-RIGHT? Wait: check!)
        # For P on bottom side AB, F is on right side BC so (fx, fy) ~ (+280, -30) (pointing RIGHT!).
        # Rotating RIGHT (+1, 0) by -90 deg in screen coords (+y down) is UP (0, -1) = (+fy, -fx)!
        # Then perp to P-Frot at Frot is horizontal at y = P_y - |PF| (UP, crossing DA!).
        # WAIT: if Q is on BC and S is on DA with P-Q-R-S CCW in screen coords:
        # vector P->Q goes UP-RIGHT, vector P->S goes UP-LEFT -> so S = rot_{-90}(Q) in screen coords!
        # Check: rot_{-90}(+1, 0) = (0, -1) (UP), rot_{-90}(0, -1) = (-1, 0) (LEFT)!
        # So rot_{-90}(UP-RIGHT = (+1,-1)) = UP-LEFT = (-1,-1)! YES!!
        # Why did R land at (1610, 487)? Because Q = perp(P, PS) n BC gave Q BELOW P? No, check!
        fx, fy = F[0] - P[0], F[1] - P[1]
        Frot = (P[0] + fy, P[1] - fx)
        Frot_other = (P[0] - fy, P[1] + fx)
        avoid = [A, B, C, D, P, F, Frot, Frot_other]
        cpf_pt = g.pick_safe_click_on_circle(c_pf, avoid, bounds=BOUNDS)
        lpr_pt = g.pick_safe_click_on_line(l_pf_rot, avoid, bounds=BOUNDS)
        d.construct_intersection(cpf_pt, lpr_pt)
        d.select_objects(cpf_pt, Frot_other); d.hide_selected()

        # Rotated line BC is perp to P-Frot at Frot -> meets DA at S!
        d.construct_perp(Frot, g.midpoint(P, Frot))
        l_bc_rot = g.perp_line(Frot, l_pf_rot)
        S = g.line_line_intersect(l_bc_rot, l_da)
        d.construct_intersection(g.pick_safe_click_on_line(l_bc_rot, avoid + [S], bounds=BOUNDS),
                                 g.lerp(D, A, 0.25))
        # Q = rotate S by +90 deg around P -> perp to PS at P meets BC at Q!
        d.construct_segment(P, S)
        d.construct_perp(P, g.midpoint(P, S))
        l_pq = g.perp_line(P, g.Line(P, S))
        Q = g.line_line_intersect(l_pq, l_bc)
        d.construct_intersection(g.pick_safe_click_on_line(l_pq, avoid + [S, Q], bounds=BOUNDS),
                                 g.lerp(B, C, 0.75))
        # R = complete square P Q R S via parallels through Q (to PS) and S (to PQ)!
        d.construct_parallel(Q, g.midpoint(P, S))
        d.construct_parallel(S, g.midpoint(P, Q))
        R = (Q[0] + S[0] - P[0], Q[1] + S[1] - P[1])
        d.construct_intersection(g.midpoint(Q, R), g.midpoint(S, R), tag)
        # Hide construction lines of this trial square cleanly
        d.select_objects(
            g.pick_safe_click_on_line(p_pf, avoid + [S, Q, R], bounds=BOUNDS),
            lpr_pt,
            g.pick_safe_click_on_line(l_bc_rot, avoid + [S, Q, R], bounds=BOUNDS),
            g.pick_safe_click_on_line(l_pq, avoid + [S, Q, R], bounds=BOUNDS),
            g.lerp(Q, R, 0.25), g.lerp(S, R, 0.25), g.lerp(P, S, 0.25),
            P, F, Frot, S, Q,
        )
        d.hide_selected()
        return R

    R1 = trial_square(g.lerp(A, B, 0.35), "R1")
    R2 = trial_square(g.lerp(A, B, 0.65), "R2")

    # Line R1 R2 meets side CD at EXACT vertex R of the inscribed square!
    d.construct_line(R1, R2); d.style(color="green", pattern="dashed", weight="medium")
    l_loc = g.Line(R1, R2)
    R = g.line_line_intersect(l_loc, l_cd)
    d.construct_intersection(g.pick_safe_click_on_line(l_loc, [A, B, C, D, R1, R2, R], bounds=BOUNDS),
                             g.lerp(C, D, 0.25), "R")

    # Recover S on DA, Q on BC, P on AB from R (rotate BC by +90 deg around R -> meets DA at S)!
    d.construct_perp(R, g.lerp(B, C, 0.25))
    Fr = g.foot_of_perp(R, l_bc)
    p_rf = g.perp_line(R, l_bc)
    d.construct_intersection(g.midpoint(R, Fr), g.lerp(B, C, 0.25))
    d.construct_perp(R, g.midpoint(R, Fr))
    l_rf_rot = g.perp_line(R, p_rf)
    d.construct_circle(R, Fr); c_rf = g.Circle(R, g.dist(R, Fr))
    # Rotate vector R->Fr by +90 deg in screen coords: (fx, fy) -> (-fy, fx) (points DOWN-LEFT!)
    fx, fy = Fr[0] - R[0], Fr[1] - R[1]
    Frot = (R[0] - fy, R[1] + fx)
    Frot_other = (R[0] + fy, R[1] - fx)
    avoid = [A, B, C, D, R, Fr, Frot, Frot_other]
    crf_pt = g.pick_safe_click_on_circle(c_rf, avoid, bounds=BOUNDS)
    d.construct_intersection(crf_pt, g.pick_safe_click_on_line(l_rf_rot, avoid, bounds=BOUNDS))
    d.select_objects(crf_pt, Frot_other); d.hide_selected()

    d.construct_perp(Frot, g.midpoint(R, Frot))
    l_bc_rot = g.perp_line(Frot, l_rf_rot)
    S = g.line_line_intersect(l_bc_rot, l_da)
    d.construct_intersection(g.pick_safe_click_on_line(l_bc_rot, avoid + [S], bounds=BOUNDS),
                             g.lerp(D, A, 0.5), "S")
    d.construct_segment(R, S); d.construct_perp(R, g.midpoint(R, S))
    l_rq = g.perp_line(R, g.Line(R, S))
    Q = g.line_line_intersect(l_rq, l_bc)
    d.construct_intersection(g.pick_safe_click_on_line(l_rq, avoid + [S, Q], bounds=BOUNDS),
                             g.lerp(B, C, 0.5), "Q")
    d.construct_parallel(Q, g.midpoint(R, S)); d.construct_parallel(S, g.midpoint(R, Q))
    P = (Q[0] + S[0] - R[0], Q[1] + S[1] - R[1])
    d.construct_intersection(g.midpoint(Q, P), g.midpoint(S, P), "P")

    for u, v in [(P, Q), (Q, R), (R, S), (S, P)]:
        d.construct_segment(u, v); d.style(color="blue", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch01_rev_ex27.png")
    d.drag_vertex(C, [(1090, 490), (1030, 440), (1060, 460)], step_dur=0.55)
    d.finish_problem("sketches/ch01/rev_ex27_inscribe_square_quad.gsp")


def main() -> None:
    which = sys.argv[1:] or [
        "r14", "r15", "r16", "r17", "r18", "r19", "r20",
        "r21", "r22", "r23", "r24", "r25", "r26", "r27",
    ]
    host, port, pw = discover_vnc_endpoint()
    vnc = VNCClient(host, port, pw)
    vnc.connect()
    d = GSPDriver(vnc, speed=1.20)
    jobs = {
        "r14": build_r14, "r15": build_r15, "r16": build_r16, "r17": build_r17,
        "r18": build_r18, "r19": build_r19, "r20": build_r20, "r21": build_r21,
        "r22": build_r22, "r23": build_r23, "r24": build_r24, "r25": build_r25,
        "r26": build_r26, "r27": build_r27,
    }
    for key in which:
        print(f"=== Running {key} ===", flush=True)
        jobs[key](d)
    vnc.close()
    print("REV CONSTRUCTIONS 14-27 COMPLETE!", flush=True)


if __name__ == "__main__":
    main()

"""
Chapter I, Section A — Exercises 15-24 (p. 2) in Geometer's Sketchpad 5.11.
Completes ALL of Chapter I, Section A (§2)!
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


# Ex. 15: Quadrilateral ABCD given angles A, B, C and sides AB, AD
def build_ex15(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_secA_ex15_quad_A_B_C_AB_AD.mp4")
    ab1, ab2, seg_ab, lab = r.add_given_segment(d, (220, 195), (620, 195))  # AB = 400
    ad1, ad2, seg_ad, lad = r.add_given_segment(d, (220, 260), (500, 260))  # AD = 280
    vA, a1, a2 = r.add_given_angle(d, (740, 310), len_ray=125, deg1=0, deg2=-75, label="A0")
    vB, b1, b2 = r.add_given_angle(d, (1120, 310), len_ray=125, deg1=180, deg2=-108, label="B0")
    vC, c1, c2 = r.add_given_angle(d, (1480, 260), len_ray=125, deg1=72, deg2=172, label="C0")

    A, X = (660, 1020), (1500, 1020)
    d.add_point(A, "A"); d.add_point(X)
    B = r.lay_off_on_ray(d, A, X, seg_ab, lab, label="B")
    d.construct_segment(A, B)

    # Ray AD at angle A, lay off AD
    ray_ad = r.copy_angle_to_ray(d, vA, a1, a2, A, B, same_orientation=True, ray_dst_exists=True)
    d.style(color="sky", pattern="dashed", weight="thin")
    ux, uy = ray_ad.direction()
    D = r.lay_off_on_ray(d, A, (A[0] + ux * 200, A[1] + uy * 200), seg_ad, lad, label="D",
                         hide_ray=False, hide_dir_pt=False, ray_already_exists=True)

    # Ray BX at angle B; place auxiliary C' on BX, copy angle C at C' to get direction of CD,
    # then draw parallel through D to meet ray BX at C!
    ray_bc = r.copy_angle_to_ray(d, vB, b1, b2, B, A, same_orientation=True, ray_dst_exists=True)
    d.style(color="sky", pattern="dashed", weight="thin")
    bx, by = ray_bc.direction()
    Cp = (B[0] + bx * 240, B[1] + by * 240)
    d.add_point(Cp)
    ray_cp = r.copy_angle_to_ray(d, vC, c1, c2, Cp, B, same_orientation=True, ray_dst_exists=True)
    d.style(color="sky", pattern="dashed", weight="thin")
    cx, cy = ray_cp.direction()
    d.construct_parallel(D, (Cp[0] + cx * 140, Cp[1] + cy * 140))
    d.style(color="green", pattern="dashed", weight="thin")

    par_d = g.parallel_line(D, ray_cp)
    C = g.line_line_intersect(par_d, ray_bc)
    d.construct_intersection(g.midpoint(D, C), g.lerp(B, C, 0.35), "C")
    d.select_objects(Cp, (Cp[0] + cx * 140, Cp[1] + cy * 140)); d.hide_selected()

    for u, v in [(A, B), (B, C), (C, D), (D, A)]:
        d.construct_segment(u, v); d.style(color="blue", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/secA_ex15.png")
    d.drag_vertex(ad2, [(560, 260), (440, 260), (500, 260)], step_dur=0.55)
    d.finish_problem("sketches/ch01/secA_ex15_quad_A_B_C_AB_AD.gsp")


# Ex. 16: Quadrilateral ABCD given AB, BC, CD, angles B, C
def build_ex16(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_secA_ex16_quad_AB_BC_CD_B_C.mp4")
    ab1, ab2, seg_ab, lab = r.add_given_segment(d, (220, 195), (500, 195))  # AB = 280
    bc1, bc2, seg_bc, lbc = r.add_given_segment(d, (220, 255), (620, 255))  # BC = 400
    cd1, cd2, seg_cd, lcd = r.add_given_segment(d, (220, 315), (540, 315))  # CD = 320
    vB, b1, b2 = r.add_given_angle(d, (800, 310), len_ray=125, deg1=0, deg2=-78, label="B0")
    vC, c1, c2 = r.add_given_angle(d, (1240, 310), len_ray=125, deg1=180, deg2=-110, label="C0")

    B, X = (680, 1060), (1540, 1060)
    d.add_point(B, "B"); d.add_point(X)
    C = r.lay_off_on_ray(d, B, X, seg_bc, lbc, label="C")
    d.construct_segment(B, C)

    ray_ba = r.copy_angle_to_ray(d, vB, b1, b2, B, C, same_orientation=True, ray_dst_exists=True)
    ux, uy = ray_ba.direction()
    A = r.lay_off_on_ray(d, B, (B[0] + ux * 200, B[1] + uy * 200), seg_ab, lab, label="A",
                         hide_ray=True, hide_dir_pt=False, ray_already_exists=True)

    ray_cd = r.copy_angle_to_ray(d, vC, c1, c2, C, B, same_orientation=True, ray_dst_exists=True)
    vx, vy = ray_cd.direction()
    D = r.lay_off_on_ray(d, C, (C[0] + vx * 200, C[1] + vy * 200), seg_cd, lcd, label="D",
                         hide_ray=True, hide_dir_pt=False, ray_already_exists=True)

    for u, v in [(A, B), (B, C), (C, D), (D, A)]:
        d.construct_segment(u, v); d.style(color="blue", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/secA_ex16.png")
    d.drag_vertex(cd2, [(600, 315), (460, 315), (540, 315)], step_dur=0.55)
    d.finish_problem("sketches/ch01/secA_ex16_quad_AB_BC_CD_B_C.gsp")


# Ex. 17: Quadrilateral ABCD given angles A, B, C and sides AD, CD
# (Construct D from A, D; transfer angle D = 360 - A - B - C via parallel shift!)
def build_ex17(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_secA_ex17_quad_A_B_C_AD_CD.mp4")
    ad1, ad2, seg_ad, lad = r.add_given_segment(d, (220, 195), (540, 195))  # AD = 320
    cd1, cd2, seg_cd, lcd = r.add_given_segment(d, (220, 260), (500, 260))  # CD = 280
    vA, a1, a2 = r.add_given_angle(d, (740, 310), len_ray=125, deg1=0, deg2=-78, label="A0")
    vB, b1, b2 = r.add_given_angle(d, (1120, 310), len_ray=125, deg1=180, deg2=-102, label="B0")
    vC, c1, c2 = r.add_given_angle(d, (1480, 210), len_ray=125, deg1=78, deg2=174, label="C0")

    # Place A and horizontal ray AX (along AB); lay off AD at angle A
    A, X = (620, 1080), (1560, 1080)
    d.add_point(A, "A"); d.add_point(X)
    d.construct_ray(A, X); d.style(color="sky", pattern="dashed", weight="thin")
    ray_ad = r.copy_angle_to_ray(d, vA, a1, a2, A, X, same_orientation=True, ray_dst_exists=True)
    ux, uy = ray_ad.direction()
    D = r.lay_off_on_ray(d, A, (A[0] + ux * 200, A[1] + uy * 200), seg_ad, lad, label="D",
                         hide_ray=False, hide_dir_pt=False, ray_already_exists=True)

    # Auxiliary B' on ray AX -> copy angle B -> ray B'Y; auxiliary C' on B'Y -> copy angle C -> ray C'Z (parallel to CD!)
    Bp = (960, 1080)
    d.add_point(Bp)
    ray_bp = r.copy_angle_to_ray(d, vB, b1, b2, Bp, A, same_orientation=True, ray_dst_exists=True)
    bx, by = ray_bp.direction()
    Cp = (Bp[0] + bx * 220, Bp[1] + by * 220)
    d.add_point(Cp)
    ray_cp = r.copy_angle_to_ray(d, vC, c1, c2, Cp, Bp, same_orientation=True, ray_dst_exists=True)
    cx, cy = ray_cp.direction()

    # Parallel through D to ray_cp is line DC; lay off DC = cd to get C!
    d.construct_parallel(D, (Cp[0] + cx * 130, Cp[1] + cy * 130))
    d.style(color="green", pattern="dashed", weight="thin")
    # Note ray_cp points from C' toward D', so opposite direction (-cx, -cy) points from D toward C!
    C = r.lay_off_on_ray(d, D, (D[0] - cx * 200, D[1] - cy * 200), seg_cd, lcd, label="C",
                         hide_ray=False, hide_dir_pt=False, ray_already_exists=True)

    # Parallel through C to ray_bp meets ray AX at B!
    d.construct_parallel(C, g.midpoint(Bp, Cp))
    d.style(color="green", pattern="dashed", weight="thin")
    par_c = g.parallel_line(C, ray_bp)
    B = g.line_line_intersect(par_c, g.Line(A, X))
    d.construct_intersection(g.midpoint(C, B), (B[0] + 150, B[1]), "B")

    # Hide auxiliary B', C', X, helper rays
    d.select_objects(Bp, Cp, X, g.midpoint(Bp, Cp), (Cp[0] + cx * 130, Cp[1] + cy * 130))
    d.hide_selected()

    for u, v in [(A, B), (B, C), (C, D), (D, A)]:
        d.construct_segment(u, v); d.style(color="blue", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/secA_ex17.png")
    d.drag_vertex(cd2, [(560, 260), (440, 260), (500, 260)], step_dur=0.55)
    d.finish_problem("sketches/ch01/secA_ex17_quad_A_B_C_AD_CD.gsp")


# Ex. 18: Circle of given radius r tangent at a given point T to (i) a line & (ii) a circle
def build_ex18(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_secA_ex18_tangent_circle_line_and_circle.mp4")
    r1, r2, seg_r, lr = r.add_given_segment(d, (220, 200), (390, 200))  # r = 170

    # Part (i) left: line L1-L2, point T1 on line -> two tangent circles of radius r!
    L1, L2 = (260, 820), (840, 820)
    T1 = (550, 820)
    d.add_point(L1); d.add_point(L2)
    d.construct_line(L1, L2); d.style(color="black", pattern="solid", weight="thick")
    d.add_point(T1, "T1")
    d.construct_perp(T1, (380, 820)); d.style(color="sky", pattern="dashed", weight="thin")
    d.construct_circle_by_radius(T1, seg_r)
    c_t1 = g.Circle(T1, lr)
    C1a, C1b = (T1[0], T1[1] - lr), (T1[0], T1[1] + lr)
    c_t1_pt = g.pick_safe_click_on_circle(c_t1, [L1, L2, T1, C1a, C1b], bounds=BOUNDS)
    d.construct_intersection(c_t1_pt, (T1[0], C1a[1] - 110))
    d.select_objects(c_t1_pt); d.hide_selected()
    d.construct_circle(C1a, T1); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_circle(C1b, T1); d.style(color="blue", pattern="solid", weight="thick")

    # Part (ii) right: circle (O, T2) -> external and internal tangent circles of radius r at T2!
    O = (1320, 820)
    T2 = (1540, 820)  # R = 220
    d.add_point(O, "O"); d.add_point(T2, "T2")
    d.construct_circle(O, T2); d.style(color="black", pattern="solid", weight="thick")
    d.construct_line(O, T2); d.style(color="sky", pattern="dashed", weight="thin")
    d.construct_circle_by_radius(T2, seg_r)
    c_t2 = g.Circle(T2, lr)
    C2a, C2b = (T2[0] + lr, T2[1]), (T2[0] - lr, T2[1])
    c_t2_pt = g.pick_safe_click_on_circle(c_t2, [O, T2, C2a, C2b], bounds=BOUNDS)
    d.construct_intersection(c_t2_pt, (1820, 820))
    d.select_objects(c_t2_pt); d.hide_selected()
    d.construct_circle(C2a, T2); d.style(color="green", pattern="solid", weight="thick")
    d.construct_circle(C2b, T2); d.style(color="purple", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/secA_ex18.png")
    d.drag_vertex(r2, [(440, 200), (330, 200), (390, 200)], step_dur=0.55)
    d.finish_problem("sketches/ch01/secA_ex18_tangent_circle_line_and_circle.gsp")


# Ex. 19: Circle through two points A, B (i) of given radius r; (ii) center on given line l
def build_ex19(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_secA_ex19_circle_two_points.mp4")
    r1, r2, seg_r, lr = r.add_given_segment(d, (220, 200), (490, 200))  # r = 270

    # Part (i) left: through A1, B1 with radius r
    A1, B1 = (420, 780), (740, 780)
    d.add_point(A1, "A1"); d.add_point(B1, "B1")
    d.construct_circle_by_radius(A1, seg_r); d.style(color="sky", pattern="dashed", weight="thin")
    d.construct_circle_by_radius(B1, seg_r); d.style(color="sky", pattern="dashed", weight="thin")
    ca, cb = g.Circle(A1, lr), g.Circle(B1, lr)
    O1, O2 = g.circle_circle_intersect(ca, cb)
    avoid = [A1, B1, O1, O2]
    d.construct_intersection(g.pick_safe_click_on_circle(ca, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_circle(cb, avoid, bounds=BOUNDS))
    d.construct_circle(O1, A1); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_circle(O2, A1); d.style(color="blue", pattern="solid", weight="thick")

    # Part (ii) right: through A2, B2 with center on line L1-L2 (using Perp Bisector Custom Tool!)
    A2, B2 = (1280, 580), (1560, 780)
    L1, L2 = (1120, 1020), (1780, 920)
    d.add_point(A2, "A2"); d.add_point(B2, "B2")
    d.add_point(L1); d.add_point(L2)
    d.construct_line(L1, L2); d.style(color="black", pattern="solid", weight="medium")
    d.invoke_tool("Perp Bisector", A2, B2)
    pb = g.perp_bisector(A2, B2)
    l_line = g.Line(L1, L2)
    O3 = g.line_line_intersect(pb, l_line)
    avoid2 = [A2, B2, L1, L2, g.midpoint(A2, B2), O3]
    d.construct_intersection(g.pick_safe_click_on_line(pb, avoid2, bounds=BOUNDS),
                             g.pick_safe_click_on_line(l_line, avoid2, bounds=BOUNDS), "O")
    d.construct_circle(O3, A2); d.style(color="green", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/secA_ex19.png")
    d.drag_vertex(B2, [(1640, 700), (1460, 840), (1560, 780)], step_dur=0.55)
    d.finish_problem("sketches/ch01/secA_ex19_circle_two_points.gsp")


# Ex. 20: Tangents to a given circle (O, A) parallel to a given direction line d
def build_ex20(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_secA_ex20_tangent_given_direction.mp4")
    D1, D2 = (260, 440), (620, 260)
    d.add_point(D1); d.add_point(D2)
    d.construct_line(D1, D2); d.style(color="red", pattern="solid", weight="thick")
    dir_line = g.Line(D1, D2)

    O, A = (1060, 820), (1340, 820)
    d.add_point(O, "O"); d.add_point(A)
    c_o = g.Circle(O, 280.0)
    d.construct_circle(O, A); d.style(color="blue", pattern="solid", weight="thick")

    # Perpendicular through O to dir_line meets (O, A) at tangent points T1, T2!
    d.construct_perp(O, g.midpoint(D1, D2)); d.style(color="sky", pattern="dashed", weight="thin")
    perp_o = g.perp_line(O, dir_line)
    T1, T2 = g.line_circle_intersect(perp_o, c_o)
    avoid = [O, A, T1, T2]
    d.construct_intersection(g.pick_safe_click_on_line(perp_o, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_o, avoid, bounds=BOUNDS))
    d.label_point(T1, "T1"); d.label_point(T2, "T2")

    d.construct_parallel(T1, g.midpoint(D1, D2)); d.style(color="green", pattern="solid", weight="thick")
    d.construct_parallel(T2, g.midpoint(D1, D2)); d.style(color="green", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/secA_ex20.png")
    d.drag_vertex(D2, [(640, 480), (460, 220), (620, 260)], step_dur=0.6)
    d.finish_problem("sketches/ch01/secA_ex20_tangent_given_direction.gsp")


# Ex. 21: Divide segment AB internally & externally in ratio p^2 : q^2
# Hint: right triangle XYZ with legs p, q -> altitude ZH splits XY into XH : HY = p^2 : q^2!
def build_ex21(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_secA_ex21_divide_ratio_p2_q2.mp4")
    p1, p2, seg_p, lp = r.add_given_segment(d, (220, 200), (480, 200))  # p = 260
    q1, q2, seg_q, lq = r.add_given_segment(d, (220, 265), (390, 265))  # q = 170

    # Auxiliary right triangle ZXY with ZY = p, ZX = q, right angle at Z -> altitude ZH gives YH:HX = p^2:q^2!
    Z, X0 = (960, 460), (1400, 460)
    d.add_point(Z, "Z"); d.add_point(X0)
    Y = r.lay_off_on_ray(d, Z, X0, seg_p, lp, label="Y")
    d.construct_segment(Z, Y); d.style(color="black", pattern="solid", weight="medium")
    d.construct_perp(Z, g.midpoint(Z, Y)); d.style(color="sky", pattern="dashed", weight="thin")
    d.construct_circle_by_radius(Z, seg_q)
    c_q = g.Circle(Z, lq)
    X = (Z[0], Z[1] - lq)
    X_low = (Z[0], Z[1] + lq)
    c_q_pt = g.pick_safe_click_on_circle(c_q, [Z, Y, X, X_low], bounds=BOUNDS)
    d.construct_intersection(c_q_pt, (Z[0], X[1] - 80))
    d.label_point(X, "X")
    d.select_objects(c_q_pt, (Z[0], X[1] - 80), X_low); d.hide_selected()
    d.construct_segment(Z, X); d.style(color="black", pattern="solid", weight="medium")
    d.construct_segment(X, Y); d.style(color="black", pattern="solid", weight="medium")

    # Drop altitude Z -> H on XY so YH : HX = p^2 : q^2!
    d.construct_perp(Z, g.midpoint(X, Y)); d.style(color="sky", pattern="dashed", weight="thin")
    H = g.foot_of_perp(Z, g.Line(X, Y))
    d.construct_intersection(g.midpoint(Z, H), g.lerp(X, Y, 0.25), "H")
    d.construct_segment(Y, H); d.style(color="green", pattern="solid", weight="medium")
    d.construct_segment(H, X); d.style(color="purple", pattern="solid", weight="medium")

    # Now divide AB internally (M) and externally (N) in ratio YH : HX (= p^2 : q^2)!
    A, B = (400, 1020), (880, 1020)
    d.add_point(A, "A"); d.add_point(B, "B")
    d.construct_line(A, B); d.style(color="sky", pattern="dashed", weight="thin")
    d.construct_segment(A, B); d.style(color="blue", pattern="solid", weight="thick")

    U = (400, 620)
    d.add_point(U)
    d.construct_ray(A, U); d.style(color="sky", pattern="dashed", weight="thin")
    seg_p2_len, seg_q2_len = g.dist(Y, H), g.dist(H, X)
    P = r.lay_off_on_ray(d, A, U, g.midpoint(Y, H), seg_p2_len, label="P",
                         hide_ray=False, hide_dir_pt=True, ray_already_exists=True)
    d.construct_parallel(B, g.midpoint(A, P)); d.style(color="sky", pattern="dashed", weight="thin")
    d.construct_circle_by_radius(B, g.midpoint(H, X))
    c_q2 = g.Circle(B, seg_q2_len)
    Q_ext = (B[0], B[1] - seg_q2_len)
    Q_int = (B[0], B[1] + seg_q2_len)
    c_q2_pt = g.pick_safe_click_on_circle(c_q2, [B, Q_ext, Q_int], bounds=BOUNDS)
    d.construct_intersection(c_q2_pt, (B[0], Q_ext[1] - 90))
    d.select_objects(c_q2_pt); d.hide_selected()

    l_ab = g.Line(A, B)
    M = g.line_line_intersect(g.Line(P, Q_int), l_ab)
    N = g.line_line_intersect(g.Line(P, Q_ext), l_ab)
    d.construct_line(P, Q_int); d.style(color="green", pattern="solid", weight="medium")
    d.construct_line(P, Q_ext); d.style(color="purple", pattern="solid", weight="medium")
    ab_pt = g.pick_safe_click_on_line(l_ab, [A, B, M, N], bounds=BOUNDS)
    d.construct_intersection(g.midpoint(P, M), ab_pt, "M")
    d.construct_intersection(g.midpoint(Q_ext, N), ab_pt, "N")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/secA_ex21.png")
    d.drag_vertex(q2, [(430, 265), (340, 265), (390, 265)], step_dur=0.55)
    d.finish_problem("sketches/ch01/secA_ex21_divide_ratio_p2_q2.gsp")


# Ex. 22: Right triangle given hypotenuse a and ratio of squares of legs p : q
def build_ex22(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_secA_ex22_right_tri_hyp_ratio_sq.mp4")
    a1, a2, seg_a, la = r.add_given_segment(d, (220, 195), (640, 195))  # a = 420
    p1, p2, seg_p, lp = r.add_given_segment(d, (220, 260), (460, 260))  # p = 240
    q1, q2, seg_q, lq = r.add_given_segment(d, (220, 325), (370, 325))  # q = 150

    B, X = (700, 940), (1560, 940)
    d.add_point(B, "B"); d.add_point(X)
    C = r.lay_off_on_ray(d, B, X, seg_a, la, label="C")
    d.construct_segment(B, C)

    # Divide BC internally in ratio p : q at D!
    U = (700, 620)
    d.add_point(U)
    d.construct_ray(B, U); d.style(color="sky", pattern="dashed", weight="thin")
    P = r.lay_off_on_ray(d, B, U, seg_p, lp, hide_ray=False, hide_dir_pt=True, ray_already_exists=True)
    d.construct_parallel(C, g.midpoint(B, P)); d.style(color="sky", pattern="dashed", weight="thin")
    d.construct_circle_by_radius(C, seg_q)
    c_q = g.Circle(C, lq)
    Q_int = (C[0], C[1] + lq)
    Q_ext = (C[0], C[1] - lq)
    c_q_pt = g.pick_safe_click_on_circle(c_q, [C, Q_int, Q_ext], bounds=BOUNDS)
    d.construct_intersection(c_q_pt, (C[0], Q_int[1] + 80))
    d.select_objects(c_q_pt, Q_ext); d.hide_selected()

    d.construct_segment(P, Q_int); d.style(color="green", pattern="dashed", weight="thin")
    D = g.line_line_intersect(g.Line(P, Q_int), g.Line(B, C))
    d.construct_intersection(g.midpoint(P, D), g.lerp(B, C, 0.15), "D")

    # Thales circle on BC + perpendicular at D meets circle at A -> AB^2 : AC^2 = BD : DC = p : q!
    M = g.midpoint(B, C)
    d.construct_midpoint(M, "M")
    d.construct_circle(M, B); d.style(color="sky", pattern="dashed", weight="thin")
    thales = g.Circle(M, la / 2.0)
    d.construct_perp(D, g.lerp(B, C, 0.15)); d.style(color="sky", pattern="dashed", weight="thin")
    h = math.sqrt(g.dist(B, D) * g.dist(D, C))
    A = (D[0], D[1] - h)
    A_low = (D[0], D[1] + h)
    d.construct_intersection(g.pick_safe_click_on_circle(thales, [B, C, M, A, A_low], bounds=BOUNDS),
                             (D[0], A[1] - 90))
    d.label_point(A, "A")
    d.select_objects(A_low); d.hide_selected()

    r.draw_triangle(d, A, B, C)
    d.construct_segment(A, D); d.style(color="red", pattern="dashed", weight="medium")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/secA_ex22.png")
    d.drag_vertex(q2, [(430, 325), (320, 325), (370, 325)], step_dur=0.55)
    d.finish_problem("sketches/ch01/secA_ex22_right_tri_hyp_ratio_sq.gsp")


# Ex. 23: Given segments a, p, q, construct x so that x^2 : a^2 = p : q
# (Construct y = a*p/q via fourth proportional, then x = sqrt(a*y) via mean proportional!)
def build_ex23(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_secA_ex23_segment_x2_a2_p_q.mp4")
    a1, a2, seg_a, la = r.add_given_segment(d, (220, 195), (540, 195))  # a = 320
    p1, p2, seg_p, lp = r.add_given_segment(d, (220, 260), (490, 260))  # p = 270
    q1, q2, seg_q, lq = r.add_given_segment(d, (220, 325), (420, 325))  # q = 200

    # Step 1: Fourth proportional y = a*p/q (on ray 1: OQ=q, OP=p; on ray 2: OA=a -> OY=y)
    O, U1, U2 = (560, 1060), (1560, 1060), (1280, 520)
    d.add_point(O, "O"); d.add_point(U1); d.add_point(U2)
    d.construct_ray(O, U1); d.style(color="sky", pattern="dashed", weight="thin")
    d.construct_ray(O, U2); d.style(color="sky", pattern="dashed", weight="thin")
    Q = r.lay_off_on_ray(d, O, U1, seg_q, lq, label="Q", hide_ray=False, hide_dir_pt=False, ray_already_exists=True)
    P = r.lay_off_on_ray(d, O, U1, seg_p, lp, label="P", hide_ray=False, hide_dir_pt=True, ray_already_exists=True)
    A = r.lay_off_on_ray(d, O, U2, seg_a, la, label="A", hide_ray=False, hide_dir_pt=False, ray_already_exists=True)

    d.construct_segment(Q, A); d.style(color="green", pattern="dashed", weight="thin")
    d.construct_parallel(P, g.midpoint(Q, A)); d.style(color="green", pattern="dashed", weight="thin")
    Y = g.line_line_intersect(g.parallel_line(P, g.Line(Q, A)), g.Line(O, U2))
    d.construct_intersection(g.midpoint(P, Y), g.lerp(A, Y, 0.5), "Y")
    d.select_objects(U2); d.hide_selected()
    d.construct_segment(O, Y); d.style(color="green", pattern="solid", weight="medium")

    # Step 2: Mean proportional x = sqrt(a * y) along bottom right!
    ly = g.dist(O, Y)
    K, Xr = (940, 1020), (1860, 1020)
    d.add_point(K, "K"); d.add_point(Xr)
    d.construct_ray(K, Xr); d.style(color="sky", pattern="dashed", weight="thin")
    L = r.lay_off_on_ray(d, K, Xr, seg_a, la, label="L", hide_ray=True, hide_dir_pt=False, ray_already_exists=True)
    N = r.lay_off_on_ray(d, L, Xr, g.midpoint(O, Y), ly, label="N", hide_ray=True, hide_dir_pt=True, ray_already_exists=False)

    d.construct_segment(K, N)
    M = g.midpoint(K, N)
    d.construct_midpoint(M, "M")
    d.construct_circle(M, K); d.style(color="sky", pattern="dashed", weight="thin")
    c_kn = g.Circle(M, (la + ly) / 2.0)
    d.construct_perp(L, g.midpoint(K, L)); d.style(color="sky", pattern="dashed", weight="thin")
    x_len = math.sqrt(la * ly)
    E = (L[0], L[1] - x_len)
    E_low = (L[0], L[1] + x_len)
    d.construct_intersection(g.pick_safe_click_on_circle(c_kn, [K, L, N, M, E, E_low], bounds=BOUNDS),
                             (L[0], E[1] - 90))
    d.label_point(E, "E")
    if E_low[1] < BOUNDS[3]:
        d.select_objects(E_low); d.hide_selected()
    d.construct_segment(L, E); d.style(color="blue", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/secA_ex23.png")
    d.drag_vertex(p2, [(550, 260), (430, 260), (490, 260)], step_dur=0.55)
    d.finish_problem("sketches/ch01/secA_ex23_segment_x2_a2_p_q.gsp")


# Ex. 24: Construct an equilateral triangle equivalent in area to a given triangle ABC!
# Area(eq side s) = (sqrt(3)/4) s^2 = (1/2) a h_a  =>  s^2 = a * (2/sqrt(3) h_a) = a * u,
# where u is the side of the equilateral triangle of altitude h_a (built cleanly via 60-deg triangle on BC)!
def build_ex24(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_secA_ex24_equilateral_equiv_triangle.mp4")
    # Given triangle ABC (black) — compact so all circles stay 100% inside viewport!
    B, C, A = (500, 960), (840, 960), (760, 710)  # a = 340, h_a = 250; A well right of E=(644, 710)!
    d.add_point(A, "A"); d.add_point(B, "B"); d.add_point(C, "C")
    r.draw_triangle(d, A, B, C, color="black", weight="thick")

    # Step 1: Erect equilateral triangle BCD on base BC -> parallel through A meets BD at E with BE = (2/sqrt(3)) h_a!
    d.construct_circle(B, C); d.style(color="sky", pattern="dashed", weight="thin")
    d.construct_circle(C, B); d.style(color="sky", pattern="dashed", weight="thin")
    cb, cc = g.Circle(B, 340.0), g.Circle(C, 340.0)
    d_pts = g.circle_circle_intersect(cb, cc)
    D = d_pts[0] if d_pts[0][1] < d_pts[1][1] else d_pts[1]
    D_low = d_pts[1] if D == d_pts[0] else d_pts[0]
    avoid = [A, B, C, D, D_low]
    cb_pt = g.pick_safe_click_on_circle(cb, avoid, bounds=BOUNDS)
    cc_pt = g.pick_safe_click_on_circle(cc, avoid, bounds=BOUNDS)
    d.construct_intersection(cb_pt, cc_pt)
    d.select_objects(cb_pt, cc_pt, D_low); d.hide_selected()

    d.construct_line(B, D); d.style(color="sky", pattern="dashed", weight="thin")
    d.construct_parallel(A, g.midpoint(B, C)); d.style(color="green", pattern="dashed", weight="thin")
    l_bd = g.Line(B, D)
    par_a = g.parallel_line(A, g.Line(B, C))
    E = g.line_line_intersect(l_bd, par_a)
    d.construct_intersection(g.midpoint(B, E), g.pick_safe_click_on_line(par_a, [A, B, C, D, E], bounds=BOUNDS), "E")
    d.construct_segment(B, E); d.style(color="green", pattern="solid", weight="medium")

    # Step 2: Mean proportional s = sqrt(BC * BE) = sqrt(a * 2/sqrt(3) h_a)!
    u_len = g.dist(B, E)
    P, Xr = (1040, 960), (1900, 960)
    d.add_point(P, "P"); d.add_point(Xr)
    d.construct_ray(P, Xr); d.style(color="sky", pattern="dashed", weight="thin")
    Q = r.lay_off_on_ray(d, P, Xr, g.midpoint(B, C), 340.0, label="Q", hide_ray=True, hide_dir_pt=False, ray_already_exists=True)
    R = r.lay_off_on_ray(d, Q, Xr, g.midpoint(B, E), u_len, label="R", hide_ray=True, hide_dir_pt=True, ray_already_exists=False)

    d.construct_segment(P, R)
    M = g.midpoint(P, R)
    d.construct_midpoint(M, "M")
    d.construct_circle(M, P); d.style(color="sky", pattern="dashed", weight="thin")
    c_pr = g.Circle(M, (340.0 + u_len) / 2.0)
    d.construct_perp(Q, g.midpoint(P, Q)); d.style(color="sky", pattern="dashed", weight="thin")
    s_len = math.sqrt(340.0 * u_len)
    S = (Q[0], Q[1] - s_len)
    S_low = (Q[0], Q[1] + s_len)
    d.construct_intersection(g.pick_safe_click_on_circle(c_pr, [P, Q, R, M, S, S_low], bounds=BOUNDS),
                             (Q[0], S[1] - 80))
    d.label_point(S, "S")
    if S_low[1] < BOUNDS[3]:
        d.select_objects(S_low); d.hide_selected()

    # Step 3: Equilateral triangle QST on side QS (thick blue)!
    d.construct_circle(Q, S); d.style(color="sky", pattern="dashed", weight="thin")
    d.construct_circle(S, Q); d.style(color="sky", pattern="dashed", weight="thin")
    cq, cs = g.Circle(Q, s_len), g.Circle(S, s_len)
    t_pts = g.circle_circle_intersect(cq, cs)
    T = t_pts[0] if t_pts[0][0] > t_pts[1][0] else t_pts[1]
    T_left = t_pts[1] if T == t_pts[0] else t_pts[0]
    avoid2 = [P, Q, R, M, S, T, T_left]
    cq_pt = g.pick_safe_click_on_circle(cq, avoid2, bounds=BOUNDS)
    cs_pt = g.pick_safe_click_on_circle(cs, avoid2, bounds=BOUNDS)
    d.construct_intersection(cq_pt, cs_pt)
    d.label_point(T, "T")
    d.select_objects(cq_pt, cs_pt, T_left); d.hide_selected()

    r.draw_triangle(d, Q, S, T, color="blue", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/secA_ex24.png")
    # Drag A up and down -> the blue equilateral triangle QST dynamically resizes to match Area(ABC)!
    d.drag_vertex(A, [(760, 630), (760, 790), (760, 710)], step_dur=0.65)
    d.finish_problem("sketches/ch01/secA_ex24_equilateral_equiv_triangle.gsp")


def main() -> None:
    which = sys.argv[1:] or ["ex15", "ex16", "ex17", "ex18", "ex19", "ex20", "ex21", "ex22", "ex23", "ex24"]
    host, port, pw = discover_vnc_endpoint()
    vnc = VNCClient(host, port, pw)
    vnc.connect()
    d = GSPDriver(vnc, speed=1.20)
    jobs = {
        "ex15": build_ex15, "ex16": build_ex16, "ex17": build_ex17, "ex18": build_ex18, "ex19": build_ex19,
        "ex20": build_ex20, "ex21": build_ex21, "ex22": build_ex22, "ex23": build_ex23, "ex24": build_ex24,
    }
    for key in which:
        print(f"=== Running {key} ===", flush=True)
        jobs[key](d)
    vnc.close()
    print("SEC A EX 15-24 COMPLETE!", flush=True)


if __name__ == "__main__":
    main()

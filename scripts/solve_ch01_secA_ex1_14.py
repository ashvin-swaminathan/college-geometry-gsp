"""
Chapter I, Section A — Exercises 1-4 and 6-14 (p. 2) in Geometer's Sketchpad 5.11.
(Exercise 5 is already complete in sketches/ch01/secA_ex05_triangle_a_b_ma.gsp.)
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


# Ex. 1: Construct triangle given a, b, c
def build_ex01(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_secA_ex01_triangle_a_b_c.mp4")
    a1, a2, seg_a, la = r.add_given_segment(d, (220, 200), (660, 200))  # a = 440
    b1, b2, seg_b, lb = r.add_given_segment(d, (220, 265), (590, 265))  # b = 370
    c1, c2, seg_c, lc = r.add_given_segment(d, (220, 330), (540, 330))  # c = 320

    B, X = (740, 920), (1600, 920)
    d.add_point(B, "B"); d.add_point(X)
    C = r.lay_off_on_ray(d, B, X, seg_a, la, label="C")

    d.construct_circle_by_radius(B, seg_c); d.style(color="sky", pattern="dashed", weight="thin")
    d.construct_circle_by_radius(C, seg_b); d.style(color="sky", pattern="dashed", weight="thin")
    cb, cc = g.Circle(B, lc), g.Circle(C, lb)
    pts = g.circle_circle_intersect(cb, cc)
    A = pts[0] if pts[0][1] < pts[1][1] else pts[1]
    A_low = pts[1] if A == pts[0] else pts[0]
    avoid = [B, C, A, A_low]
    d.construct_intersection(g.pick_safe_click_on_circle(cb, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_circle(cc, avoid, bounds=BOUNDS))
    d.label_point(A, "A")
    if A_low[1] < BOUNDS[3]:
        d.select_objects(A_low); d.hide_selected()

    r.draw_triangle(d, A, B, C)
    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/secA_ex01.png")
    d.drag_vertex(b2, [(650, 265), (530, 265), (590, 265)], step_dur=0.55)
    d.finish_problem("sketches/ch01/secA_ex01_triangle_a_b_c.gsp")


# Ex. 2: Construct triangle given a, b, C
def build_ex02(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_secA_ex02_triangle_a_b_C.mp4")
    a1, a2, seg_a, la = r.add_given_segment(d, (220, 200), (660, 200))
    b1, b2, seg_b, lb = r.add_given_segment(d, (220, 265), (560, 265))
    vC, c1, c2 = r.add_given_angle(d, (880, 310), len_ray=150, deg1=180, deg2=125, label="C0")

    B, X = (740, 920), (1600, 920)
    d.add_point(B, "B"); d.add_point(X)
    C = r.lay_off_on_ray(d, B, X, seg_a, la, label="C")
    d.construct_segment(B, C)

    ray_ca = r.copy_angle_to_ray(d, vC, c1, c2, C, B, same_orientation=True, ray_dst_exists=True)
    d.style(color="sky", pattern="dashed", weight="thin")
    ux, uy = ray_ca.direction()
    A = r.lay_off_on_ray(d, C, (C[0] + ux * 200, C[1] + uy * 200), seg_b, lb, label="A",
                         hide_ray=False, hide_dir_pt=False, ray_already_exists=True)
    r.draw_triangle(d, A, B, C)
    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/secA_ex02.png")
    d.drag_vertex(b2, [(640, 265), (480, 265), (560, 265)], step_dur=0.55)
    d.finish_problem("sketches/ch01/secA_ex02_triangle_a_b_C.gsp")


# Ex. 3: Construct triangle given a, B, C
def build_ex03(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_secA_ex03_triangle_a_B_C.mp4")
    a1, a2, seg_a, la = r.add_given_segment(d, (220, 210), (680, 210))
    vB, b1, b2 = r.add_given_angle(d, (820, 320), len_ray=140, deg1=0, deg2=-52, label="B0")
    vC, c1, c2 = r.add_given_angle(d, (1240, 320), len_ray=140, deg1=180, deg2=-120, label="C0")

    B, X = (700, 920), (1600, 920)
    d.add_point(B, "B"); d.add_point(X)
    C = r.lay_off_on_ray(d, B, X, seg_a, la, label="C")
    d.construct_segment(B, C)

    ray_b = r.copy_angle_to_ray(d, vB, b1, b2, B, C, same_orientation=True, ray_dst_exists=True)
    d.style(color="sky", pattern="dashed", weight="thin")
    ray_c = r.copy_angle_to_ray(d, vC, c1, c2, C, B, same_orientation=True, ray_dst_exists=True)
    d.style(color="sky", pattern="dashed", weight="thin")

    A = g.line_line_intersect(ray_b, ray_c)
    d.construct_intersection(g.midpoint(B, A), g.midpoint(C, A), "A")
    r.draw_triangle(d, A, B, C)
    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/secA_ex03.png")
    d.drag_vertex(a2, [(760, 210), (580, 210), (680, 210)], step_dur=0.55)
    d.finish_problem("sketches/ch01/secA_ex03_triangle_a_B_C.gsp")


# Ex. 4: Construct triangle given a, h_a, B
def build_ex04(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_secA_ex04_triangle_a_ha_B.mp4")
    a1, a2, seg_a, la = r.add_given_segment(d, (220, 200), (660, 200))
    h1, h2, seg_h, lh = r.add_given_segment(d, (220, 265), (520, 265))  # h_a = 300
    vB, b1, b2 = r.add_given_angle(d, (860, 310), len_ray=140, deg1=0, deg2=-58, label="B0")

    B, X = (740, 920), (1600, 920)
    d.add_point(B, "B"); d.add_point(X)
    C = r.lay_off_on_ray(d, B, X, seg_a, la, label="C")
    d.construct_segment(B, C)

    # Parallel to BC at distance h_a
    d.construct_perp(B, g.lerp(B, C, 0.35))
    d.construct_circle_by_radius(B, seg_h)
    c_h = g.Circle(B, lh)
    H = (B[0], B[1] - lh)
    H_low = (B[0], B[1] + lh)
    c_h_pt = g.pick_safe_click_on_circle(c_h, [B, C, H, H_low], bounds=BOUNDS)
    perp_pt = (B[0], H[1] - 110)
    d.construct_intersection(c_h_pt, perp_pt)
    d.construct_parallel(H, g.lerp(B, C, 0.35))
    d.style(color="green", pattern="dashed", weight="thin")
    d.select_objects(c_h_pt, perp_pt, H, H_low); d.hide_selected()

    # Copy angle B at B -> ray meets parallel line at A!
    ray_b = r.copy_angle_to_ray(d, vB, b1, b2, B, C, same_orientation=True, ray_dst_exists=True)
    d.style(color="sky", pattern="dashed", weight="thin")
    par = g.Line(H, (H[0] + 400, H[1]))
    A = g.line_line_intersect(ray_b, par)
    d.construct_intersection(g.midpoint(B, A), (A[0] + 220, A[1]), "A")
    r.draw_triangle(d, A, B, C)
    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/secA_ex04.png")
    d.drag_vertex(h2, [(580, 265), (450, 265), (520, 265)], step_dur=0.55)
    d.finish_problem("sketches/ch01/secA_ex04_triangle_a_ha_B.gsp")


# Ex. 6: Construct triangle given a, B, t_b (internal angle bisector from B)
def build_ex06(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_secA_ex06_triangle_a_B_tb.mp4")
    a1, a2, seg_a, la = r.add_given_segment(d, (220, 200), (660, 200))
    t1, t2, seg_t, lt = r.add_given_segment(d, (220, 265), (560, 265))  # t_b = 340
    vB, b1, b2 = r.add_given_angle(d, (860, 310), len_ray=140, deg1=0, deg2=-62, label="B0")

    B, X = (680, 920), (1560, 920)
    d.add_point(B, "B"); d.add_point(X)
    C = r.lay_off_on_ray(d, B, X, seg_a, la, label="C")
    d.construct_segment(B, C)

    ray_b = r.copy_angle_to_ray(d, vB, b1, b2, B, C, same_orientation=True, ray_dst_exists=True)
    d.style(color="sky", pattern="dashed", weight="thin")
    # Put a point U on ray_b to construct angle bisector of C-B-U
    ux, uy = ray_b.direction()
    U = (B[0] + ux * 260, B[1] + uy * 260)
    d.add_point(U)
    d.construct_angle_bisector(C, B, U)
    d.style(color="red", pattern="dashed", weight="thin")
    bis = g.angle_bisector(C, B, U)
    bx, by = bis.direction()
    Tb = r.lay_off_on_ray(d, B, (B[0] + bx * 200, B[1] + by * 200), seg_t, lt, label="Tb",
                          hide_ray=False, hide_dir_pt=False, ray_already_exists=True)
    # Line C-Tb meets ray_b at A!
    d.construct_line(C, Tb); d.style(color="sky", pattern="dashed", weight="thin")
    A = g.line_line_intersect(g.Line(C, Tb), ray_b)
    d.construct_intersection(g.lerp(Tb, A, 0.5), g.lerp(U, A, 0.5), "A")
    d.select_objects(U); d.hide_selected()

    r.draw_triangle(d, A, B, C)
    d.construct_segment(B, Tb); d.style(color="red", pattern="solid", weight="medium")
    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/secA_ex06.png")
    d.drag_vertex(t2, [(610, 265), (500, 265), (560, 265)], step_dur=0.55)
    d.finish_problem("sketches/ch01/secA_ex06_triangle_a_B_tb.gsp")


# Ex. 7: Construct triangle given A, h_a, t_a
def build_ex07(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_secA_ex07_triangle_A_ha_ta.mp4")
    h1, h2, seg_h, lh = r.add_given_segment(d, (220, 200), (500, 200))  # h_a = 280
    t1, t2, seg_t, lt = r.add_given_segment(d, (220, 265), (540, 265))  # t_a = 320 (> h_a!)
    vA, a1, a2 = r.add_given_angle(d, (920, 290), len_ray=120, deg1=120, deg2=60, label="A0")

    # Bisect given angle A0 to get half-angle (a1 - vA - M_bis)
    d.construct_angle_bisector(a1, vA, a2); d.style(color="sky", pattern="dashed", weight="thin")
    bis0 = g.angle_bisector(a1, vA, a2)
    b0x, b0y = bis0.direction()
    d.construct_circle(vA, a1)
    c_a0 = g.Circle(vA, 120.0)
    M0 = (vA[0] + b0x * 120.0, vA[1] + b0y * 120.0)
    c_a0_pt = g.pick_safe_click_on_circle(c_a0, [vA, a1, a2, M0], bounds=BOUNDS)
    d.construct_intersection(c_a0_pt, (vA[0] + b0x * 75, vA[1] + b0y * 75))
    d.select_objects(c_a0_pt); d.hide_selected()
    d.construct_segment(vA, M0); d.style(color="sky", pattern="dashed", weight="thin")

    # Base line l through D = (1020, 1020), erect perp of length h_a -> A
    D, X = (1020, 1020), (1680, 1020)
    d.add_point(D, "D"); d.add_point(X)
    d.construct_line(D, X); d.style(color="sky", pattern="dashed", weight="thin")
    d.construct_perp(D, (1400, 1020)); d.style(color="sky", pattern="dashed", weight="thin")
    d.construct_circle_by_radius(D, seg_h)
    c_h = g.Circle(D, lh)
    A = (D[0], D[1] - lh)
    A_low = (D[0], D[1] + lh)
    c_h_pt = g.pick_safe_click_on_circle(c_h, [D, X, A, A_low], bounds=BOUNDS)
    d.construct_intersection(c_h_pt, (D[0], A[1] - 110))
    d.label_point(A, "A")
    d.select_objects(c_h_pt, X, A_low); d.hide_selected()

    # Circle (A, t_a) meets base line l at T (right of D) -> AT = t_a!
    d.construct_circle_by_radius(A, seg_t)
    c_t = g.Circle(A, lt)
    l_base = g.Line(D, (D[0] + 500, D[1]))
    t_pts = g.line_circle_intersect(l_base, c_t)
    T = t_pts[0] if t_pts[0][0] > t_pts[1][0] else t_pts[1]
    T_other = t_pts[1] if T == t_pts[0] else t_pts[0]
    c_t_pt = g.pick_safe_click_on_circle(c_t, [A, D, T, T_other], bounds=BOUNDS)
    d.construct_intersection(c_t_pt, (1480, 1020))
    d.label_point(T, "T")
    d.select_objects(c_t_pt, T_other); d.hide_selected()
    d.construct_segment(A, T); d.style(color="red", pattern="dashed", weight="medium")

    # Copy half-angle (M0 - vA - a1) onto BOTH sides of ray AT -> rays AB and AC meet base line at B, C!
    ray_b = r.copy_angle_to_ray(d, vA, M0, a1, A, T, same_orientation=True, ray_dst_exists=True)
    d.style(color="sky", pattern="dashed", weight="thin")
    ray_c = r.copy_angle_to_ray(d, vA, M0, a1, A, T, same_orientation=False, ray_dst_exists=True)
    d.style(color="sky", pattern="dashed", weight="thin")

    B = g.line_line_intersect(ray_b, l_base)
    C = g.line_line_intersect(ray_c, l_base)
    base_pt = g.pick_safe_click_on_line(l_base, [D, T, B, C], bounds=BOUNDS)
    d.construct_intersection(g.midpoint(A, B), base_pt, "B")
    d.construct_intersection(g.midpoint(A, C), base_pt, "C")

    r.draw_triangle(d, A, B, C)
    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/secA_ex07.png")
    d.drag_vertex(t2, [(590, 265), (510, 265), (540, 265)], step_dur=0.55)
    d.finish_problem("sketches/ch01/secA_ex07_triangle_A_ha_ta.gsp")


# Ex. 8: Right triangle (angle A = 90) given hypotenuse a, angle B
def build_ex08(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_secA_ex08_right_tri_a_B.mp4")
    a1, a2, seg_a, la = r.add_given_segment(d, (220, 210), (700, 210))  # a = 480
    vB, b1, b2 = r.add_given_angle(d, (880, 310), len_ray=140, deg1=0, deg2=-36, label="B0")

    B, X = (700, 900), (1560, 900)
    d.add_point(B, "B"); d.add_point(X)
    C = r.lay_off_on_ray(d, B, X, seg_a, la, label="C")
    d.construct_segment(B, C)
    M = g.midpoint(B, C)
    d.construct_midpoint(M, "M")
    d.construct_circle(M, B); d.style(color="sky", pattern="dashed", weight="thin")
    thales = g.Circle(M, la / 2.0)

    ray_b = r.copy_angle_to_ray(d, vB, b1, b2, B, C, same_orientation=True, ray_dst_exists=True)
    d.style(color="sky", pattern="dashed", weight="thin")
    a_pts = g.line_circle_intersect(ray_b, thales)
    A = a_pts[0] if g.dist(a_pts[0], B) > g.dist(a_pts[1], B) else a_pts[1]
    avoid = [B, C, M, A]
    d.construct_intersection(g.midpoint(B, A), g.pick_safe_click_on_circle(thales, avoid, bounds=BOUNDS))
    d.label_point(A, "A")
    r.draw_triangle(d, A, B, C)
    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/secA_ex08.png")
    d.drag_vertex(a2, [(780, 210), (600, 210), (700, 210)], step_dur=0.55)
    d.finish_problem("sketches/ch01/secA_ex08_right_tri_a_B.gsp")


# Ex. 9: Right triangle (angle A = 90) given leg b, angle C
def build_ex09(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_secA_ex09_right_tri_b_C.mp4")
    b1, b2, seg_b, lb = r.add_given_segment(d, (220, 210), (620, 210))
    vC, c1, c2 = r.add_given_angle(d, (960, 310), len_ray=140, deg1=180, deg2=140, label="C0")

    A, X = (740, 1020), (1540, 1020)
    d.add_point(A, "A"); d.add_point(X)
    C = r.lay_off_on_ray(d, A, X, seg_b, lb, label="C")
    d.construct_segment(A, C)
    d.construct_perp(A, g.midpoint(A, C)); d.style(color="sky", pattern="dashed", weight="thin")
    perp_a = g.perp_line(A, g.Line(A, C))

    ray_c = r.copy_angle_to_ray(d, vC, c1, c2, C, A, same_orientation=True, ray_dst_exists=True)
    d.style(color="sky", pattern="dashed", weight="thin")
    B = g.line_line_intersect(perp_a, ray_c)
    d.construct_intersection((A[0], B[1] - 110), g.midpoint(C, B), "B")
    r.draw_triangle(d, A, B, C)
    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/secA_ex09.png")
    d.drag_vertex(b2, [(700, 210), (540, 210), (620, 210)], step_dur=0.55)
    d.finish_problem("sketches/ch01/secA_ex09_right_tri_b_C.gsp")


# Ex. 10: Right triangle (angle A = 90) given hypotenuse a, leg b
def build_ex10(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_secA_ex10_right_tri_a_b.mp4")
    a1, a2, seg_a, la = r.add_given_segment(d, (220, 200), (700, 200))  # a = 480
    b1, b2, seg_b, lb = r.add_given_segment(d, (220, 265), (580, 265))  # b = 360

    B, X = (700, 900), (1560, 900)
    d.add_point(B, "B"); d.add_point(X)
    C = r.lay_off_on_ray(d, B, X, seg_a, la, label="C")
    d.construct_segment(B, C)
    M = g.midpoint(B, C)
    d.construct_midpoint(M, "M")
    d.construct_circle(M, B); d.style(color="sky", pattern="dashed", weight="thin")
    d.construct_circle_by_radius(C, seg_b); d.style(color="green", pattern="dashed", weight="thin")

    thales, cb = g.Circle(M, la / 2.0), g.Circle(C, lb)
    pts = g.circle_circle_intersect(thales, cb)
    A = pts[0] if pts[0][1] < pts[1][1] else pts[1]
    A_low = pts[1] if A == pts[0] else pts[0]
    avoid = [B, C, M, A, A_low]
    d.construct_intersection(g.pick_safe_click_on_circle(thales, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_circle(cb, avoid, bounds=BOUNDS))
    d.label_point(A, "A")
    if A_low[1] < BOUNDS[3]:
        d.select_objects(A_low); d.hide_selected()
    r.draw_triangle(d, A, B, C)
    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/secA_ex10.png")
    d.drag_vertex(b2, [(640, 265), (480, 265), (580, 265)], step_dur=0.55)
    d.finish_problem("sketches/ch01/secA_ex10_right_tri_a_b.gsp")


# Ex. 11: Right triangle (angle A = 90) given legs b, c
def build_ex11(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_secA_ex11_right_tri_b_c.mp4")
    b1, b2, seg_b, lb = r.add_given_segment(d, (220, 200), (620, 200))  # b = 400
    c1, c2, seg_c, lc = r.add_given_segment(d, (220, 265), (510, 265))  # c = 290

    A, X = (740, 1020), (1540, 1020)
    d.add_point(A, "A"); d.add_point(X)
    C = r.lay_off_on_ray(d, A, X, seg_b, lb, label="C")
    d.construct_segment(A, C)
    d.construct_perp(A, g.midpoint(A, C)); d.style(color="sky", pattern="dashed", weight="thin")
    d.construct_circle_by_radius(A, seg_c)
    c_c = g.Circle(A, lc)
    B = (A[0], A[1] - lc)
    B_low = (A[0], A[1] + lc)
    c_c_pt = g.pick_safe_click_on_circle(c_c, [A, C, B, B_low], bounds=BOUNDS)
    d.construct_intersection(c_c_pt, (A[0], B[1] - 110))
    d.label_point(B, "B")
    d.select_objects(c_c_pt, B_low); d.hide_selected()

    r.draw_triangle(d, A, B, C)
    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/secA_ex11.png")
    d.drag_vertex(c2, [(580, 265), (440, 265), (510, 265)], step_dur=0.55)
    d.finish_problem("sketches/ch01/secA_ex11_right_tri_b_c.gsp")


# Ex. 12: Parallelogram ABCD given AB, BC, AC
def build_ex12(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_secA_ex12_parallelogram_AB_BC_AC.mp4")
    ab1, ab2, seg_ab, lab = r.add_given_segment(d, (220, 195), (560, 195))  # AB = 340
    bc1, bc2, seg_bc, lbc = r.add_given_segment(d, (220, 255), (470, 255))  # BC = 250
    ac1, ac2, seg_ac, lac = r.add_given_segment(d, (220, 315), (660, 315))  # AC = 440

    A, X = (680, 920), (1500, 920)
    d.add_point(A, "A"); d.add_point(X)
    B = r.lay_off_on_ray(d, A, X, seg_ab, lab, label="B")

    d.construct_circle_by_radius(B, seg_bc); d.style(color="sky", pattern="dashed", weight="thin")
    d.construct_circle_by_radius(A, seg_ac); d.style(color="sky", pattern="dashed", weight="thin")
    cb, ca = g.Circle(B, lbc), g.Circle(A, lac)
    pts = g.circle_circle_intersect(cb, ca)
    C = pts[0] if pts[0][1] < pts[1][1] else pts[1]
    C_low = pts[1] if C == pts[0] else pts[0]
    avoid = [A, B, C, C_low]
    cb_pt = g.pick_safe_click_on_circle(cb, avoid, bounds=BOUNDS)
    ca_pt = g.pick_safe_click_on_circle(ca, avoid, bounds=BOUNDS)
    d.construct_intersection(cb_pt, ca_pt)
    d.label_point(C, "C")
    to_hide = [cb_pt, ca_pt]
    if C_low[1] < BOUNDS[3]:
        to_hide.append(C_low)
    d.select_objects(*to_hide); d.hide_selected()

    d.construct_segment(A, B); d.construct_segment(B, C)
    d.construct_parallel(A, g.midpoint(B, C)); d.style(color="sky", pattern="dashed", weight="thin")
    d.construct_parallel(C, g.midpoint(A, B)); d.style(color="sky", pattern="dashed", weight="thin")
    D = (A[0] + (C[0] - B[0]), A[1] + (C[1] - B[1]))
    d.construct_intersection(g.midpoint(A, D), g.midpoint(C, D), "D")

    for u, v in [(A, B), (B, C), (C, D), (D, A)]:
        d.construct_segment(u, v); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_segment(A, C); d.style(color="green", pattern="dashed", weight="medium")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/secA_ex12.png")
    d.drag_vertex(ac2, [(710, 315), (600, 315), (660, 315)], step_dur=0.55)
    d.finish_problem("sketches/ch01/secA_ex12_parallelogram_AB_BC_AC.gsp")


# Ex. 13: Parallelogram ABCD given AB, AC, angle B
def build_ex13(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_secA_ex13_parallelogram_AB_AC_B.mp4")
    ab1, ab2, seg_ab, lab = r.add_given_segment(d, (220, 200), (540, 200))  # AB = 320
    ac1, ac2, seg_ac, lac = r.add_given_segment(d, (220, 265), (640, 265))  # AC = 420
    vB, b1, b2 = r.add_given_angle(d, (920, 310), len_ray=140, deg1=180, deg2=-112, label="B0")

    A, X = (680, 940), (1500, 940)
    d.add_point(A, "A"); d.add_point(X)
    B = r.lay_off_on_ray(d, A, X, seg_ab, lab, label="B")
    d.construct_segment(A, B)

    ray_bc = r.copy_angle_to_ray(d, vB, b1, b2, B, A, same_orientation=True, ray_dst_exists=True)
    d.style(color="sky", pattern="dashed", weight="thin")
    d.construct_circle_by_radius(A, seg_ac); d.style(color="sky", pattern="dashed", weight="thin")
    ca = g.Circle(A, lac)
    c_pts = g.line_circle_intersect(ray_bc, ca)
    C = c_pts[0] if c_pts[0][1] < c_pts[1][1] else c_pts[1]
    ca_pt = g.pick_safe_click_on_circle(ca, [A, B, C], bounds=BOUNDS)
    d.construct_intersection(ca_pt, g.midpoint(B, C), "C")
    d.select_objects(ca_pt); d.hide_selected()

    d.construct_parallel(A, g.midpoint(B, C)); d.style(color="sky", pattern="dashed", weight="thin")
    d.construct_parallel(C, g.midpoint(A, B)); d.style(color="sky", pattern="dashed", weight="thin")
    D = (A[0] + (C[0] - B[0]), A[1] + (C[1] - B[1]))
    d.construct_intersection(g.midpoint(A, D), g.midpoint(C, D), "D")

    for u, v in [(A, B), (B, C), (C, D), (D, A)]:
        d.construct_segment(u, v); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_segment(A, C); d.style(color="green", pattern="dashed", weight="medium")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/secA_ex13.png")
    d.drag_vertex(ac2, [(690, 265), (580, 265), (640, 265)], step_dur=0.55)
    d.finish_problem("sketches/ch01/secA_ex13_parallelogram_AB_AC_B.gsp")


# Ex. 14: Parallelogram ABCD given AB, BD, angle ABD
def build_ex14(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_secA_ex14_parallelogram_AB_BD_ABD.mp4")
    ab1, ab2, seg_ab, lab = r.add_given_segment(d, (220, 200), (580, 200))  # AB = 360
    bd1, bd2, seg_bd, lbd = r.add_given_segment(d, (220, 265), (560, 265))  # BD = 340
    vB, b1, b2 = r.add_given_angle(d, (920, 310), len_ray=140, deg1=180, deg2=-132, label="B0")

    A, X = (680, 960), (1500, 960)
    d.add_point(A, "A"); d.add_point(X)
    B = r.lay_off_on_ray(d, A, X, seg_ab, lab, label="B")
    d.construct_segment(A, B)

    ray_bd = r.copy_angle_to_ray(d, vB, b1, b2, B, A, same_orientation=True, ray_dst_exists=True)
    d.style(color="sky", pattern="dashed", weight="thin")
    ux, uy = ray_bd.direction()
    D = r.lay_off_on_ray(d, B, (B[0] + ux * 200, B[1] + uy * 200), seg_bd, lbd, label="D",
                         hide_ray=False, hide_dir_pt=False, ray_already_exists=True)
    d.construct_segment(A, D)
    d.construct_parallel(D, g.midpoint(A, B)); d.style(color="sky", pattern="dashed", weight="thin")
    d.construct_parallel(B, g.midpoint(A, D)); d.style(color="sky", pattern="dashed", weight="thin")
    C = (B[0] + (D[0] - A[0]), B[1] + (D[1] - A[1]))
    d.construct_intersection(g.midpoint(D, C), g.midpoint(B, C), "C")

    for u, v in [(A, B), (B, C), (C, D), (D, A)]:
        d.construct_segment(u, v); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_segment(B, D); d.style(color="green", pattern="dashed", weight="medium")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/secA_ex14.png")
    d.drag_vertex(bd2, [(610, 265), (500, 265), (560, 265)], step_dur=0.55)
    d.finish_problem("sketches/ch01/secA_ex14_parallelogram_AB_BD_ABD.gsp")


def main() -> None:
    which = sys.argv[1:] or ["ex01", "ex02", "ex03", "ex04", "ex06", "ex07", "ex08", "ex09", "ex10", "ex11", "ex12", "ex13", "ex14"]
    host, port, pw = discover_vnc_endpoint()
    vnc = VNCClient(host, port, pw)
    vnc.connect()
    d = GSPDriver(vnc, speed=1.20)
    jobs = {
        "ex01": build_ex01, "ex02": build_ex02, "ex03": build_ex03, "ex04": build_ex04,
        "ex06": build_ex06, "ex07": build_ex07, "ex08": build_ex08, "ex09": build_ex09,
        "ex10": build_ex10, "ex11": build_ex11, "ex12": build_ex12, "ex13": build_ex13, "ex14": build_ex14,
    }
    for key in which:
        print(f"=== Running {key} ===", flush=True)
        jobs[key](d)
    vnc.close()
    print("SEC A EX 1-14 COMPLETE!", flush=True)


if __name__ == "__main__":
    main()

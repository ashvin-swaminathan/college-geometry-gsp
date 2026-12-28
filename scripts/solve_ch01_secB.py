"""
Chapter I, Section B — Exercises 1-5 and 7-13 (§10, pp. 10-11) in Geometer's Sketchpad 5.11.
(Exercises 6 and 14 are already complete in sketches/ch01/.)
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


# B.1: Through given point P draw a line making equal angles with sides of given angle AOB
def build_b01(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_secB_ex01_equal_angles_line.mp4")
    O, A, B = (460, 1020), (1560, 1020), (1240, 380)
    P = (1020, 760)
    d.add_point(O, "O"); d.add_point(A, "A"); d.add_point(B, "B"); d.add_point(P, "P")
    d.construct_ray(O, A); d.style(color="black", pattern="solid", weight="thick")
    d.construct_ray(O, B); d.style(color="black", pattern="solid", weight="thick")

    d.construct_angle_bisector(A, O, B)
    d.style(color="sky", pattern="dashed", weight="thin")
    bis = g.angle_bisector(A, O, B)
    bis_pt = g.pick_safe_click_on_line(bis, [O, A, B, P], bounds=BOUNDS)

    # Required line through P perpendicular to angle bisector!
    d.construct_perp(P, bis_pt)
    d.style(color="blue", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/secB_ex01.png")
    d.drag_vertex(P, [(1180, 680), (860, 820), (1020, 760)], step_dur=0.55)
    d.finish_problem("sketches/ch01/secB_ex01_equal_angles_line.gsp")


# B.2: Through P draw a line on which two parallel lines intercept a segment of length d
def build_b02(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_secB_ex02_parallel_intercept.mp4")
    d1, d2, seg_d, ld = r.add_given_segment(d, (220, 200), (540, 200))  # d = 320

    L1a, L1b = (360, 620), (1680, 620)
    L2a = (360, 880)
    P = (1180, 1080)
    d.add_point(L1a); d.add_point(L1b); d.add_point(L2a); d.add_point(P, "P")
    d.construct_line(L1a, L1b); d.style(color="black", pattern="solid", weight="thick")
    d.construct_parallel(L2a, (700, 620)); d.style(color="black", pattern="solid", weight="thick")

    # Pick A = (560, 620) on l1, intersect (A, d) with l2 at B1, B2; draw parallels through P!
    A = (560, 620)
    d.add_point(A, "A")
    d.construct_circle_by_radius(A, seg_d); d.style(color="sky", pattern="dashed", weight="thin")
    ca = g.Circle(A, ld)
    l2 = g.Line(L2a, (1680, 880))
    B1, B2 = g.line_circle_intersect(l2, ca)
    avoid = [L1a, L1b, L2a, P, A, B1, B2]
    d.construct_intersection(g.pick_safe_click_on_circle(ca, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_line(l2, avoid, bounds=BOUNDS))
    d.construct_segment(A, B1); d.style(color="green", pattern="dashed", weight="thin")
    d.construct_segment(A, B2); d.style(color="green", pattern="dashed", weight="thin")

    d.construct_parallel(P, g.midpoint(A, B1)); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_parallel(P, g.midpoint(A, B2)); d.style(color="purple", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/secB_ex02.png")
    d.drag_vertex(d2, [(620, 200), (490, 200), (540, 200)], step_dur=0.55)
    d.finish_problem("sketches/ch01/secB_ex02_parallel_intercept.gsp")


# B.3: Through intersection P of two equal circles draw equal chords PX, PY forming angle alpha
def build_b03(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_secB_ex03_equal_chords_angle.mp4")
    r1, r2, seg_r, lr = r.add_given_segment(d, (220, 200), (490, 200))  # R = 270
    vA, a1, a2 = r.add_given_angle(d, (720, 300), len_ray=125, deg1=0, deg2=-55, label="a")

    O1, O2 = (780, 860), (1180, 860)
    d.add_point(O1, "O1"); d.add_point(O2, "O2")
    d.construct_circle_by_radius(O1, seg_r); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_circle_by_radius(O2, seg_r); d.style(color="blue", pattern="solid", weight="thick")
    c1, c2 = g.Circle(O1, lr), g.Circle(O2, lr)
    p_pts = g.circle_circle_intersect(c1, c2)
    P = p_pts[0] if p_pts[0][1] < p_pts[1][1] else p_pts[1]
    P2 = p_pts[1] if P == p_pts[0] else p_pts[0]
    avoid = [O1, O2, P, P2]
    d.construct_intersection(g.pick_safe_click_on_circle(c1, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c2, avoid, bounds=BOUNDS))
    d.label_point(P, "P")
    d.select_objects(P2); d.hide_selected()

    # Rotate center O1 around P by given angle alpha -> O1' with PO1' = R; circle (O1', P) meets c2 at Y!
    d.construct_ray(P, O1); d.style(color="sky", pattern="dashed", weight="thin")
    ray_rot = r.copy_angle_to_ray(d, vA, a1, a2, P, O1, same_orientation=True, ray_dst_exists=True)
    d.style(color="sky", pattern="dashed", weight="thin")
    ux, uy = ray_rot.direction()
    O1p = r.lay_off_on_ray(d, P, (P[0] + ux * 200, P[1] + uy * 200), seg_r, lr, label="O1'",
                           hide_ray=True, hide_dir_pt=False, ray_already_exists=True)
    d.construct_circle(O1p, P); d.style(color="green", pattern="dashed", weight="thin")
    c_rot = g.Circle(O1p, lr)
    y_pts = g.circle_circle_intersect(c_rot, c2)
    Y = y_pts[0] if g.dist(y_pts[0], P) > g.dist(y_pts[1], P) else y_pts[1]
    avoid2 = [O1, O2, P, O1p, Y]
    d.construct_intersection(g.pick_safe_click_on_circle(c_rot, avoid2, bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c2, avoid2, bounds=BOUNDS))
    d.label_point(Y, "Y")

    # Circle (P, Y) meets c1 at X (on the matching rotated side) -> PX = PY and <XPY = alpha!
    d.construct_circle(P, Y); d.style(color="purple", pattern="dashed", weight="thin")
    c_py = g.Circle(P, g.dist(P, Y))
    x_pts = g.circle_circle_intersect(c_py, c1)
    # Pick X whose angle from Y around P matches alpha (opposite direction of O1->O1')
    X = x_pts[0] if x_pts[0][0] < x_pts[1][0] else x_pts[1]
    X_other = x_pts[1] if X == x_pts[0] else x_pts[0]
    avoid3 = [O1, O2, P, O1p, Y, X, X_other]
    d.construct_intersection(g.pick_safe_click_on_circle(c_py, avoid3, bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c1, avoid3, bounds=BOUNDS))
    d.label_point(X, "X")
    d.select_objects(X_other); d.hide_selected()

    d.construct_segment(P, X); d.style(color="red", pattern="solid", weight="thick")
    d.construct_segment(P, Y); d.style(color="red", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/secB_ex03.png")
    d.drag_vertex(O2, [(1240, 860), (1100, 860), (1180, 860)], step_dur=0.55)
    d.finish_problem("sketches/ch01/secB_ex03_equal_chords_angle.gsp")


# B.4: Through point P on circle (O, P) draw chord twice as long as its distance from O
def build_b04(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_secB_ex04_chord_twice_dist.mp4")
    O, P = (980, 780), (1280, 780)
    d.add_point(O, "O"); d.add_point(P, "P")
    c_o = g.Circle(O, 300.0)
    d.construct_circle(O, P); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_segment(O, P); d.style(color="sky", pattern="dashed", weight="thin")

    # Perpendicular to OP at O meets (O, P) at K1, K2 -> chords PK1, PK2 have length R*sqrt(2) = 2*(R/sqrt(2))!
    d.construct_perp(O, g.midpoint(O, P)); d.style(color="sky", pattern="dashed", weight="thin")
    K1, K2 = (O[0], O[1] - 300.0), (O[0], O[1] + 300.0)
    d.construct_intersection((O[0], O[1] - 410), g.pick_safe_click_on_circle(c_o, [O, P, K1, K2], bounds=BOUNDS))
    d.label_point(K1, "K1"); d.label_point(K2, "K2")
    d.construct_segment(P, K1); d.style(color="red", pattern="solid", weight="thick")
    d.construct_segment(P, K2); d.style(color="red", pattern="solid", weight="thick")

    # Show midpoint M of PK1 and perpendicular OM to visualize OM = PM = MK1!
    M = g.midpoint(P, K1)
    d.construct_midpoint(M, "M")
    d.construct_segment(O, M); d.style(color="green", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/secB_ex04.png")
    d.drag_vertex(P, [(1220, 620), (1220, 940), (1280, 780)], step_dur=0.55)
    d.finish_problem("sketches/ch01/secB_ex04_chord_twice_dist.gsp")


# B.5: On produced diameter AB of (O, A) find P whose tangents equal the radius R (OP = R*sqrt(2))
def build_b05(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_secB_ex05_tangent_equals_radius.mp4")
    O, A = (780, 780), (1040, 780)  # R = 260 -> OP = 260*sqrt(2) = 367.7
    d.add_point(O, "O"); d.add_point(A, "A")
    c_o = g.Circle(O, 260.0)
    d.construct_circle(O, A); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_line(O, A); d.style(color="sky", pattern="dashed", weight="thin")

    # Perp to OA at O meets (O, A) at K -> AK = R*sqrt(2); circle (O, radius AK) meets line OA at P1, P2!
    d.construct_perp(O, g.midpoint(O, A)); d.style(color="sky", pattern="dashed", weight="thin")
    K = (O[0], O[1] - 260.0)
    K_low = (O[0], O[1] + 260.0)
    d.construct_intersection((O[0], K[1] - 110), g.pick_safe_click_on_circle(c_o, [O, A, K, K_low], bounds=BOUNDS))
    d.label_point(K, "K")
    d.select_objects(K_low); d.hide_selected()

    d.construct_segment(A, K); d.style(color="green", pattern="dashed", weight="medium")
    d.construct_circle_by_radius(O, g.midpoint(A, K)); d.style(color="sky", pattern="dashed", weight="thin")
    op_len = 260.0 * math.sqrt(2.0)
    c_p = g.Circle(O, op_len)
    P = (O[0] + op_len, O[1])
    P_left = (O[0] - op_len, O[1])
    c_p_pt = g.pick_safe_click_on_circle(c_p, [O, A, K, P, P_left], bounds=BOUNDS)
    d.construct_intersection(c_p_pt, (1340, 780))
    d.label_point(P, "P")
    d.select_objects(P_left); d.hide_selected()

    # Verify with our Tangents (Pt to Circle) Custom Tool -> PT1 = PT2 = R!
    d.invoke_tool("Tangents (Pt to Circle)", O, A, P)

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/secB_ex05.png")
    d.drag_vertex(A, [(1100, 780), (980, 780), (1040, 780)], step_dur=0.55)
    d.finish_problem("sketches/ch01/secB_ex05_tangent_equals_radius.gsp")


# B.7: Through two points A, B draw a circle whose common chord with (O, R) is parallel to line d
def build_b07(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_secB_ex07_common_chord_parallel.mp4")
    D1, D2 = (260, 440), (620, 260)
    d.add_point(D1); d.add_point(D2)
    d.construct_line(D1, D2); d.style(color="red", pattern="solid", weight="thick")

    O, Rpt = (920, 660), (1140, 660)
    A, B = (1020, 470), (1320, 600)
    d.add_point(O, "O"); d.add_point(Rpt); d.add_point(A, "A"); d.add_point(B, "B")
    d.construct_circle(O, Rpt); d.style(color="black", pattern="solid", weight="thick")

    # Center O' = (Perp Bisector(A, B), perp to d through O)!
    d.invoke_tool("Perp Bisector", A, B)
    d.construct_perp(O, g.midpoint(D1, D2)); d.style(color="sky", pattern="dashed", weight="thin")
    pb = g.perp_bisector(A, B)
    perp_o = g.perp_line(O, g.Line(D1, D2))
    Op = g.line_line_intersect(pb, perp_o)
    avoid = [O, Rpt, A, B, g.midpoint(A, B), Op]
    d.construct_intersection(g.pick_safe_click_on_line(pb, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_line(perp_o, avoid, bounds=BOUNDS), "O'")
    d.construct_circle(Op, A); d.style(color="blue", pattern="solid", weight="thick")

    # Highlight the common chord in thick green -> parallel to red line d!
    c1, c2 = g.Circle(O, 220.0), g.Circle(Op, g.dist(Op, A))
    I1, I2 = g.circle_circle_intersect(c1, c2)
    avoid2 = avoid + [I1, I2]
    d.construct_intersection(g.pick_safe_click_on_circle(c1, avoid2, bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c2, avoid2, bounds=BOUNDS))
    d.construct_segment(I1, I2); d.style(color="green", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/secB_ex07.png")
    d.drag_vertex(D2, [(620, 420), (480, 220), (620, 260)], step_dur=0.6)
    d.finish_problem("sketches/ch01/secB_ex07_common_chord_parallel.gsp")


# B.8: Construct a parallelogram given the midpoints M1, M2, M3 of three of its sides
def build_b08(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_secB_ex08_parallelogram_three_midpoints.mp4")
    M1, M2, M3 = (680, 960), (1120, 900), (1320, 560)
    d.add_point(M1, "M1"); d.add_point(M2, "M2"); d.add_point(M3, "M3")

    d.construct_segment(M1, M3); d.style(color="sky", pattern="dashed", weight="thin")
    O = g.midpoint(M1, M3)
    d.construct_midpoint(O, "O")
    M4 = r.reflect_point_across_point(d, M2, O, label="M4")
    d.construct_segment(M2, M4); d.style(color="sky", pattern="dashed", weight="thin")

    # Sides of ABCD are parallel to M1M3 (through M2, M4) and parallel to M2M4 (through M1, M3)!
    d.construct_parallel(M2, g.lerp(M1, M3, 0.25)); d.style(color="green", pattern="dashed", weight="thin")
    d.construct_parallel(M4, g.lerp(M1, M3, 0.25)); d.style(color="green", pattern="dashed", weight="thin")
    d.construct_parallel(M1, g.lerp(M2, M4, 0.25)); d.style(color="green", pattern="dashed", weight="thin")
    d.construct_parallel(M3, g.lerp(M2, M4, 0.25)); d.style(color="green", pattern="dashed", weight="thin")

    l_13, l_24 = g.Line(M1, M3), g.Line(M2, M4)
    p_m2 = g.parallel_line(M2, l_13)
    p_m4 = g.parallel_line(M4, l_13)
    p_m1 = g.parallel_line(M1, l_24)
    p_m3 = g.parallel_line(M3, l_24)
    A = g.line_line_intersect(p_m4, p_m1)
    B = g.line_line_intersect(p_m1, p_m2)
    C = g.line_line_intersect(p_m2, p_m3)
    D = g.line_line_intersect(p_m3, p_m4)

    d.construct_intersection(g.midpoint(M4, A), g.midpoint(M1, A), "A")
    d.construct_intersection(g.midpoint(M1, B), g.midpoint(M2, B), "B")
    d.construct_intersection(g.midpoint(M2, C), g.midpoint(M3, C), "C")
    d.construct_intersection(g.midpoint(M3, D), g.midpoint(M4, D), "D")

    for u, v in [(A, B), (B, C), (C, D), (D, A)]:
        d.construct_segment(u, v); d.style(color="blue", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/secB_ex08.png")
    d.drag_vertex(M2, [(1200, 980), (1020, 860), (1120, 900)], step_dur=0.55)
    d.finish_problem("sketches/ch01/secB_ex08_parallelogram_three_midpoints.gsp")


# B.9: On leg AB of right triangle ABC (angle A = 90), find P equidistant from hypotenuse BC and vertex A
def build_b09(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_secB_ex09_equidistant_hyp_vertex.mp4")
    A, B = (620, 1080), (1380, 1080)
    d.add_point(A, "A"); d.add_point(B, "B")
    d.construct_segment(A, B); d.style(color="black", pattern="solid", weight="thick")
    d.construct_perp(A, g.midpoint(A, B)); d.style(color="sky", pattern="dashed", weight="thin")
    C = (620, 520)
    d.add_point(C, "C")  # Point on perp at A -> dynamic right triangle!
    d.construct_segment(A, C); d.style(color="black", pattern="solid", weight="thick")
    d.construct_segment(B, C); d.style(color="black", pattern="solid", weight="thick")

    # Angle bisector of <ACB meets leg AB at P!
    d.construct_angle_bisector(A, C, B); d.style(color="red", pattern="dashed", weight="medium")
    bis = g.angle_bisector(A, C, B)
    P = g.line_line_intersect(bis, g.Line(A, B))
    d.construct_intersection(g.midpoint(C, P), g.lerp(P, B, 0.5), "P")

    # Verification circle (P, A) is tangent to BOTH AC at A AND hypotenuse BC!
    d.construct_circle(P, A); d.style(color="blue", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/secB_ex09.png")
    d.drag_vertex(C, [(620, 380), (620, 680), (620, 520)], step_dur=0.55)
    d.finish_problem("sketches/ch01/secB_ex09_equidistant_hyp_vertex.gsp")


# B.10(i): Equal circles with centers O1, O2 having a common tangent through given point P
def build_b10(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_secB_ex10_equal_circles_tangent_P.mp4")
    O1, O2, P = (660, 820), (1340, 820), (1080, 540)
    d.add_point(O1, "O1"); d.add_point(O2, "O2"); d.add_point(P, "P")
    d.construct_segment(O1, O2); d.style(color="sky", pattern="dashed", weight="thin")
    M = g.midpoint(O1, O2)
    d.construct_midpoint(M, "M")

    # Solution 1 (External tangent through P, parallel to O1 O2):
    d.construct_parallel(P, g.lerp(O1, O2, 0.25)); d.style(color="green", pattern="solid", weight="thick")
    d.construct_perp(O1, (820, 540)); d.style(color="sky", pattern="dashed", weight="thin")
    T1 = (O1[0], P[1])
    d.construct_intersection((O1[0], 660), (860, 540), "T1")
    d.construct_segment(O1, T1)
    d.construct_circle(O1, T1); d.style(color="green", pattern="dashed", weight="medium")
    d.construct_circle_by_radius(O2, g.midpoint(O1, T1)); d.style(color="green", pattern="dashed", weight="medium")

    # Solution 2 (Internal tangent through P & midpoint M of O1 O2):
    d.construct_line(P, M); d.style(color="blue", pattern="solid", weight="thick")
    l_pm = g.Line(P, M)
    T2 = g.foot_of_perp(O1, l_pm)
    d.construct_perp(O1, g.midpoint(P, M)); d.style(color="sky", pattern="dashed", weight="thin")
    d.construct_intersection(g.midpoint(O1, T2), g.lerp(M, T2, 0.5), "T2")
    d.construct_segment(O1, T2)
    d.construct_circle(O1, T2); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_circle_by_radius(O2, g.midpoint(O1, T2)); d.style(color="blue", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/secB_ex10.png")
    d.drag_vertex(P, [(1180, 580), (920, 560), (1080, 540)], step_dur=0.6)
    d.finish_problem("sketches/ch01/secB_ex10_equal_circles_tangent_P.gsp")


# B.11: Through given point P draw a line on which two equal circles intercept equal chords
def build_b11(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_secB_ex11_equal_chords_equal_circles.mp4")
    r1, r2, seg_r, lr = r.add_given_segment(d, (220, 200), (440, 200))  # R = 220
    O1, O2 = (660, 820), (1300, 820)
    P = (1020, 680)
    d.add_point(O1, "O1"); d.add_point(O2, "O2"); d.add_point(P, "P")
    d.construct_circle_by_radius(O1, seg_r); d.style(color="black", pattern="solid", weight="thick")
    d.construct_circle_by_radius(O2, seg_r); d.style(color="black", pattern="solid", weight="thick")

    d.construct_segment(O1, O2); d.style(color="sky", pattern="dashed", weight="thin")
    M = g.midpoint(O1, O2)
    d.construct_midpoint(M, "M")

    # Both solutions: line through P parallel to O1 O2 (blue) AND line PM through midpoint M (red)!
    d.construct_parallel(P, g.lerp(O1, O2, 0.25)); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_line(P, M); d.style(color="red", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/secB_ex11.png")
    d.drag_vertex(P, [(1060, 740), (940, 660), (1020, 680)], step_dur=0.55)
    d.finish_problem("sketches/ch01/secB_ex11_equal_chords_equal_circles.gsp")


# B.12: Tangent to circle (O) between two parallels l1, l2 intercepting segment of length d
def build_b12(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_secB_ex12_tangent_between_parallels.mp4")
    d1, d2, seg_d, ld = r.add_given_segment(d, (220, 200), (660, 200))  # d = 440

    L1a, L1b = (320, 580), (1760, 580)
    L2a = (320, 960)
    O, Rpt = (1220, 770), (1360, 770)  # R = 140 cleanly between y=580 and y=960
    d.add_point(L1a); d.add_point(L1b); d.add_point(L2a)
    d.add_point(O, "O"); d.add_point(Rpt)
    d.construct_line(L1a, L1b); d.style(color="black", pattern="solid", weight="thick")
    d.construct_parallel(L2a, (820, 580)); d.style(color="black", pattern="solid", weight="thick")
    c_o = g.Circle(O, 140.0)
    d.construct_circle(O, Rpt); d.style(color="blue", pattern="solid", weight="thick")

    # Find direction: A on l1 -> circle (A, d) meets l2 at B -> direction AB!
    A = (620, 580)
    d.add_point(A, "A")
    d.construct_circle_by_radius(A, seg_d); d.style(color="sky", pattern="dashed", weight="thin")
    ca = g.Circle(A, ld)
    l2 = g.Line(L2a, (1760, 960))
    b_pts = g.line_circle_intersect(l2, ca)
    B = b_pts[0] if b_pts[0][0] > b_pts[1][0] else b_pts[1]
    B_left = b_pts[1] if B == b_pts[0] else b_pts[0]
    avoid = [L1a, L1b, L2a, O, Rpt, A, B, B_left]
    ca_pt = g.pick_safe_click_on_circle(ca, avoid, bounds=BOUNDS)
    l2_pt = g.pick_safe_click_on_line(l2, avoid, bounds=BOUNDS)
    d.construct_intersection(ca_pt, l2_pt)
    d.label_point(B, "B")
    d.select_objects(ca_pt, B_left); d.hide_selected()
    d.construct_segment(A, B); d.style(color="green", pattern="dashed", weight="medium")

    # Tangents to (O, R) parallel to AB!
    dir_ab = g.Line(A, B)
    perp_o = g.perp_line(O, dir_ab)
    d.construct_perp(O, g.midpoint(A, B)); d.style(color="sky", pattern="dashed", weight="thin")
    T1, T2 = g.line_circle_intersect(perp_o, c_o)
    avoid2 = [O, Rpt, T1, T2]
    d.construct_intersection(g.pick_safe_click_on_line(perp_o, avoid2, bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_o, avoid2, bounds=BOUNDS))
    d.construct_parallel(T1, g.midpoint(A, B)); d.style(color="red", pattern="solid", weight="thick")
    d.construct_parallel(T2, g.midpoint(A, B)); d.style(color="red", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/secB_ex12.png")
    d.drag_vertex(d2, [(740, 200), (620, 200), (660, 200)], step_dur=0.55)
    d.finish_problem("sketches/ch01/secB_ex12_tangent_between_parallels.gsp")


# B.13: Construct right triangle given hypotenuse a and distance d from midpoint M of hyp to one leg
def build_b13(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_secB_ex13_right_tri_hyp_mid_dist.mp4")
    a1, a2, seg_a, la = r.add_given_segment(d, (220, 200), (700, 200))  # a = 480
    d1, d2, seg_d, ld = r.add_given_segment(d, (220, 270), (380, 270))  # d = 160 -> leg c = 2d = 320

    # Double d -> 2d via reflection across d2!
    d3 = r.reflect_point_across_point(d, d1, d2)
    d.construct_segment(d1, d3); d.style(color="sky", pattern="dashed", weight="medium")
    seg_2d = g.midpoint(d2, d3)

    B, X = (700, 960), (1560, 960)
    d.add_point(B, "B"); d.add_point(X)
    C = r.lay_off_on_ray(d, B, X, seg_a, la, label="C")
    d.construct_segment(B, C)
    M = g.midpoint(B, C)
    d.construct_midpoint(M, "M")
    d.construct_circle(M, B); d.style(color="sky", pattern="dashed", weight="thin")
    d.construct_circle_by_radius(B, seg_2d); d.style(color="green", pattern="dashed", weight="thin")

    thales, c2d = g.Circle(M, la / 2.0), g.Circle(B, 2 * ld)
    pts = g.circle_circle_intersect(thales, c2d)
    A = pts[0] if pts[0][1] < pts[1][1] else pts[1]
    A_low = pts[1] if A == pts[0] else pts[0]
    avoid = [B, C, M, A, A_low]
    d.construct_intersection(g.pick_safe_click_on_circle(thales, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c2d, avoid, bounds=BOUNDS))
    d.label_point(A, "A")
    if A_low[1] < BOUNDS[3]:
        d.select_objects(A_low); d.hide_selected()

    r.draw_triangle(d, A, B, C)
    # Drop perpendicular from M to leg AC to visually verify its length == d!
    d.construct_perp(M, g.midpoint(A, C)); d.style(color="red", pattern="dashed", weight="thin")
    H = g.foot_of_perp(M, g.Line(A, C))
    d.construct_intersection(g.midpoint(M, H), g.lerp(A, C, 0.25), "H")
    d.construct_segment(M, H); d.style(color="red", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/secB_ex13.png")
    d.drag_vertex(d2, [(420, 270), (340, 270), (380, 270)], step_dur=0.55)
    d.finish_problem("sketches/ch01/secB_ex13_right_tri_hyp_mid_dist.gsp")


def main() -> None:
    which = sys.argv[1:] or ["b01", "b02", "b03", "b04", "b05", "b07", "b08", "b09", "b10", "b11", "b12", "b13"]
    host, port, pw = discover_vnc_endpoint()
    vnc = VNCClient(host, port, pw)
    vnc.connect()
    d = GSPDriver(vnc, speed=1.20)
    jobs = {
        "b01": build_b01, "b02": build_b02, "b03": build_b03, "b04": build_b04,
        "b05": build_b05, "b07": build_b07, "b08": build_b08, "b09": build_b09,
        "b10": build_b10, "b11": build_b11, "b12": build_b12, "b13": build_b13,
    }
    for key in which:
        print(f"=== Running {key} ===", flush=True)
        jobs[key](d)
    vnc.close()
    print("ALL SECTION B COMPLETE!", flush=True)


if __name__ == "__main__":
    main()

"""
Chapter II — §50 Exercises (2-11; Ex. 1 done), §53 Exercises (1-8), &
Supplementary Exercises (1, 3, 4; Ex. 2 done) in Geometer's Sketchpad 5.11.
Completes 100% of Chapter II!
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
    X1 = (origin[0] + 480.0, origin[1])
    X2 = (origin[0] + 180.0, origin[1] + 360.0)
    d.add_point(origin); d.add_point(X1)
    d.construct_ray(origin, X1); d.style(color="sky", pattern="dashed", weight="thin")
    A = r.lay_off_on_ray(d, origin, X1, seg_a, la, hide_ray=False, hide_dir_pt=False, ray_already_exists=True)
    B = r.lay_off_on_ray(d, origin, X1, seg_b, lb, hide_ray=False, hide_dir_pt=True, ray_already_exists=True)
    d.add_point(X2)
    d.construct_ray(origin, X2); d.style(color="sky", pattern="solid", weight="thin")  # solid -> zero dash-gap miss before hiding!
    C = r.lay_off_on_ray(d, origin, X2, seg_c, lc, hide_ray=False, hide_dir_pt=False, ray_already_exists=True)
    d.construct_segment(A, C); d.style(color="sky", pattern="dashed", weight="thin")
    d.construct_parallel(B, g.midpoint(A, C)); d.style(color="sky", pattern="solid", weight="thin")
    par_b = g.parallel_line(B, g.Line(A, C))
    X = g.line_line_intersect(par_b, g.Line(origin, X2))
    lx = g.dist(origin, X)
    d.construct_intersection(g.midpoint(B, X), g.lerp(origin, C, 0.45))
    d.select_objects(X2, g.lerp(origin, C, 0.45)); d.hide_selected()
    d.construct_segment(origin, X); d.style(color="green", pattern="dashed", weight="medium")
    return (origin, X, lx)


# §50 Ex. 2: Through P draw secant so segment between line l and circle (O) is divided by P in ratio 1:2!
# (Apply homothecy H(P, -2) to line l -> parallel l' meets circle (O) at B -> line PB meets l at A with PB = 2 PA!)
def build_s50_02(d: GSPDriver) -> None:
    d.begin_problem("videos/ch02_s50_ex02_secant_line_circle_ratio.mp4")
    L1, L2 = (680, 740), (680, 1140)
    P = (860, 820)
    O, Rpt = (1220, 800), (1440, 800)  # R = 220
    d.add_point(L1); d.add_point(L2); d.add_point(P, "P"); d.add_point(O, "O"); d.add_point(Rpt)
    c_o = g.Circle(O, 220.0)
    d.construct_line(L1, L2); d.style(color="black", pattern="solid", weight="thick")
    d.construct_circle(O, Rpt); d.style(color="black", pattern="solid", weight="thick")

    # H(P, -2)(L1): L1' = reflect(L1, P), L1'' = reflect(P, L1') -> line through L1'' || l meets (O) at B1, B2!
    L1p = r.reflect_point_across_point(d, L1, P)
    L1pp = r.reflect_point_across_point(d, P, L1p)
    d.construct_parallel(L1pp, (680, 940)); d.style(color="green", pattern="dashed", weight="medium")
    l_hom = g.parallel_line(L1pp, g.Line(L1, L2))
    b_pts = g.line_circle_intersect(l_hom, c_o)
    B = b_pts[0] if b_pts[0][1] < b_pts[1][1] else b_pts[1]
    avoid = [L1, L2, P, O, Rpt, L1p, L1pp, b_pts[0], b_pts[1]]
    d.construct_intersection(g.pick_safe_click_on_line(l_hom, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_o, avoid, bounds=BOUNDS))
    d.label_point(B, "B"); d.select_objects(L1p, L1pp); d.hide_selected()

    d.construct_line(P, B); d.style(color="blue", pattern="solid", weight="thick")
    A = g.line_line_intersect(g.Line(P, B), g.Line(L1, L2))
    d.construct_intersection(g.midpoint(P, A), (680, 940), "A")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch02_s50_ex02.png")
    d.drag_vertex(P, [(890, 780), (830, 860), (860, 820)], step_dur=0.55)
    d.finish_problem("sketches/ch02/s50_ex02_secant_line_circle_ratio.gsp")


# §50 Ex. 3: Through P draw secant so PA : PB = 1 : 2 on circle (O)! (H(P, 2)(O) n (O) -> B!)
def build_s50_03(d: GSPDriver) -> None:
    d.begin_problem("videos/ch02_s50_ex03_secant_chord_ratio.mp4")
    P = (640, 820)
    O, Rpt = (940, 820), (1120, 820)  # R = 180, OP = 300 -> H(P, 2)(O) has O' = (1240, 820), R' = 360 (x:[880..1600], y:[460..1180])!
    d.add_point(P, "P"); d.add_point(O, "O"); d.add_point(Rpt)
    c_o = g.Circle(O, 180.0)
    d.construct_circle(O, Rpt); d.style(color="black", pattern="solid", weight="thick")

    # Image of (O, Rpt) under H(P, 2): O' = reflect(P, O), R' = reflect(P, Rpt)!
    Op = r.reflect_point_across_point(d, P, O, label="O'")
    Rp = r.reflect_point_across_point(d, P, Rpt)
    d.construct_circle(Op, Rp); d.style(color="green", pattern="dashed", weight="medium")
    c_hom = g.Circle(Op, 360.0)

    b_pts = g.circle_circle_intersect(c_o, c_hom)
    B = b_pts[0] if b_pts[0][1] < b_pts[1][1] else b_pts[1]
    avoid = [P, O, Rpt, Op, Rp, b_pts[0], b_pts[1]]
    d.construct_intersection(g.pick_safe_click_on_circle(c_o, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_hom, avoid, bounds=BOUNDS))
    d.label_point(B, "B")

    d.construct_line(P, B); d.style(color="blue", pattern="solid", weight="thick")
    A = g.midpoint(P, B)
    d.construct_midpoint(A, "A")  # lies right on circle (O)!

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch02_s50_ex03.png")
    d.drag_vertex(P, [(680, 820), (610, 820), (640, 820)], step_dur=0.55)
    d.finish_problem("sketches/ch02/s50_ex03_secant_chord_ratio.gsp")


# §50 Ex. 4: On two given circles find A, B collinear with and equidistant from P! (Reflect (O1) across P n (O2)!)
def build_s50_04(d: GSPDriver) -> None:
    d.begin_problem("videos/ch02_s50_ex04_equidistant_two_circles.mp4")
    O1, R1 = (680, 820), (880, 820)   # r1 = 200
    O2, R2 = (1280, 860), (1500, 860) # r2 = 220
    P = (960, 760)
    d.add_point(O1, "O1"); d.add_point(R1); d.add_point(O2, "O2"); d.add_point(R2); d.add_point(P, "P")
    c1, c2 = g.Circle(O1, 200.0), g.Circle(O2, 220.0)
    d.construct_circle(O1, R1); d.style(color="black", pattern="solid", weight="thick")
    d.construct_circle(O2, R2); d.style(color="black", pattern="solid", weight="thick")

    O1p = r.reflect_point_across_point(d, O1, P, label="O1'")
    R1p = r.reflect_point_across_point(d, R1, P)
    d.construct_circle(O1p, R1p); d.style(color="green", pattern="dashed", weight="medium")
    c1p = g.Circle(O1p, 200.0)

    b_pts = g.circle_circle_intersect(c1p, c2)
    B = b_pts[0] if b_pts[0][1] < b_pts[1][1] else b_pts[1]
    avoid = [O1, R1, O2, R2, P, O1p, R1p, b_pts[0], b_pts[1]]
    d.construct_intersection(g.pick_safe_click_on_circle(c1p, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c2, avoid, bounds=BOUNDS))
    d.label_point(B, "B")
    A = r.reflect_point_across_point(d, B, P, label="A")
    d.construct_segment(A, B); d.style(color="blue", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch02_s50_ex04.png")
    d.drag_vertex(P, [(1000, 800), (930, 740), (960, 760)], step_dur=0.55)
    d.finish_problem("sketches/ch02/s50_ex04_equidistant_two_circles.gsp")


# §50 Ex. 5: Triangle ABC given two sides b, c and internal bisector ta!
# (AD = ta, DE = (b/c)*ta -> isosceles tri ACE (AC=CE=b) -> B = (line CD) n (par through A to CE)!)
def build_s50_05(d: GSPDriver) -> None:
    d.begin_problem("videos/ch02_s50_ex05_tri_b_c_ta.mp4")
    b1, b2, seg_b, lb = r.add_given_segment(d, (220, 195), (540, 195))  # b = 320
    c1, c2, seg_c, lc = r.add_given_segment(d, (220, 255), (460, 255))  # c = 240
    t1, t2, seg_t, lt = r.add_given_segment(d, (220, 315), (420, 315))  # ta = 200 -> DE = (320/240)*200 = 266.7, AE = 466.7 < 2b = 640!

    # Fourth proportional DE = b * ta / c at safe origin (640, 480)
    O0, Xde, lde = _fourth_prop(d, (640, 480), seg_c, lc, seg_b, lb, seg_t, lt)
    seg_de = g.midpoint(O0, Xde)

    # Lay off AD = ta and DE = lde along horizontal ray A->X -> C = (A, b) n (E, b)!
    A, X = (700, 960), (1600, 960)
    d.add_point(A, "A"); d.add_point(X)
    D = r.lay_off_on_ray(d, A, X, seg_t, lt, label="D", hide_ray=True, hide_dir_pt=False)
    E = r.lay_off_on_ray(d, D, X, seg_de, lde, label="E", hide_ray=True, hide_dir_pt=True, ray_already_exists=False)
    d.construct_segment(A, E); d.style(color="sky", pattern="dashed", weight="thin")

    d.construct_circle_by_radius(A, seg_b); d.style(color="green", pattern="solid", weight="thin")
    d.construct_circle_by_radius(E, seg_b); d.style(color="green", pattern="solid", weight="thin")
    ca, ce = g.Circle(A, lb), g.Circle(E, lb)
    c_pts = g.circle_circle_intersect(ca, ce)
    C = c_pts[0] if c_pts[0][1] < c_pts[1][1] else c_pts[1]
    C_low = c_pts[1] if C == c_pts[0] else c_pts[0]
    avoid = [A, D, E, C, C_low]
    d.construct_intersection(g.pick_safe_click_on_circle(ca, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_circle(ce, avoid, bounds=BOUNDS))
    d.label_point(C, "C"); d.select_objects(C_low); d.hide_selected()

    # B = (line C D) n (parallel through A to C E)!
    d.construct_segment(C, E); d.style(color="sky", pattern="dashed", weight="thin")
    d.construct_line(C, D); d.style(color="sky", pattern="dashed", weight="thin")
    d.construct_parallel(A, g.midpoint(C, E)); d.style(color="sky", pattern="dashed", weight="thin")
    B = g.line_line_intersect(g.Line(C, D), g.parallel_line(A, g.Line(C, E)))
    d.construct_intersection(g.midpoint(D, B), g.midpoint(A, B), "B")

    r.draw_triangle(d, A, B, C, color="blue", weight="thick")
    d.construct_segment(A, D); d.style(color="red", pattern="solid", weight="medium")
    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch02_s50_ex05.png")
    d.drag_vertex(t2, [(450, 315), (390, 315), (420, 315)], step_dur=0.55)
    d.finish_problem("sketches/ch02/s50_ex05_tri_b_c_ta.gsp")


# §50 Ex. 6: Line cutting two concentric circles in chords of ratio 1:2! (H(A1, -1/2)(c1) n c2 -> A2!)
def build_s50_06(d: GSPDriver) -> None:
    d.begin_problem("videos/ch02_s50_ex06_concentric_chords_ratio.mp4")
    O, A1, R2 = (980, 820), (1180, 820), (1280, 820)  # r1 = 200, r2 = 300 (r2 < 2 r1!)
    d.add_point(O, "O"); d.add_point(A1, "A1"); d.add_point(R2)
    c1, c2 = g.Circle(O, 200.0), g.Circle(O, 300.0)
    d.construct_circle(O, A1); d.style(color="black", pattern="solid", weight="thick")
    d.construct_circle(O, R2); d.style(color="black", pattern="solid", weight="thick")

    # Homothecy H(A1, -1/2) of (O, r1): O_ref = reflect(O, A1), O' = mid(A1, O_ref), circle (O', A1) has center (1280, 820), r=100!
    Oref = r.reflect_point_across_point(d, O, A1)
    d.construct_segment(A1, Oref)
    Op = g.midpoint(A1, Oref); d.construct_midpoint(Op, "O'")
    d.construct_circle(Op, A1); d.style(color="green", pattern="dashed", weight="medium")
    c_hom = g.Circle(Op, 100.0)
    d.select_objects(Oref, g.lerp(A1, Oref, 0.25)); d.hide_selected()

    a2_pts = g.circle_circle_intersect(c_hom, c2)
    A2 = a2_pts[0] if a2_pts[0][1] < a2_pts[1][1] else a2_pts[1]
    avoid = [O, A1, R2, Op, a2_pts[0], a2_pts[1]]
    d.construct_intersection(g.pick_safe_click_on_circle(c_hom, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c2, avoid, bounds=BOUNDS))
    d.label_point(A2, "A2")

    # Line A1 A2 cuts outer chord = 2 * inner chord!
    d.construct_line(A1, A2); d.style(color="blue", pattern="solid", weight="thick")
    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch02_s50_ex06.png")
    d.drag_vertex(R2, [(1320, 820), (1240, 820), (1280, 820)], step_dur=0.55)
    d.finish_problem("sketches/ch02/s50_ex06_concentric_chords_ratio.gsp")


# §50 Ex. 7: Three concentric circles -> secant with AB = BC! (Reflect inner circle across B on middle circle n outer!)
def build_s50_07(d: GSPDriver) -> None:
    d.begin_problem("videos/ch02_s50_ex07_three_concentric_equal_segs.mp4")
    O, R1, B, R3 = (980, 820), (1120, 820), (1200, 820), (1300, 820)  # r1=140, r2=220, r3=320
    d.add_point(O, "O"); d.add_point(R1); d.add_point(B, "B"); d.add_point(R3)
    c1, c2, c3 = g.Circle(O, 140.0), g.Circle(O, 220.0), g.Circle(O, 320.0)
    d.construct_circle(O, R1); d.style(color="black", pattern="solid", weight="thick")
    d.construct_circle(O, B); d.style(color="black", pattern="solid", weight="thick")
    d.construct_circle(O, R3); d.style(color="black", pattern="solid", weight="thick")

    Op = r.reflect_point_across_point(d, O, B, label="O'")
    R1p = r.reflect_point_across_point(d, R1, B)
    d.construct_circle(Op, R1p); d.style(color="green", pattern="dashed", weight="medium")
    c1p = g.Circle(Op, 140.0)

    c_pts = g.circle_circle_intersect(c1p, c3)
    C = c_pts[0] if c_pts[0][1] < c_pts[1][1] else c_pts[1]
    avoid = [O, R1, B, R3, Op, R1p, c_pts[0], c_pts[1]]
    d.construct_intersection(g.pick_safe_click_on_circle(c1p, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c3, avoid, bounds=BOUNDS))
    d.label_point(C, "C")
    A = r.reflect_point_across_point(d, C, B, label="A")
    d.construct_line(A, C); d.style(color="blue", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch02_s50_ex07.png")
    d.drag_vertex(R3, [(1330, 820), (1270, 820), (1300, 820)], step_dur=0.55)
    d.finish_problem("sketches/ch02/s50_ex07_three_concentric_equal_segs.gsp")


# §50 Ex. 8: Variable P on circle (C, R), fixed A -> locus of M = AP n bisector(<ACP) is a homothetic circle!
def build_s50_08(d: GSPDriver) -> None:
    d.begin_problem("videos/ch02_s50_ex08_locus_bisector_circle.mp4")
    C, Rpt = (1080, 820), (1320, 820)  # R = 240
    A = (600, 820)                     # CA = 480 = 2R -> ratio AM:MP = 2:1 -> homothetic circle H(A, 2/3)(C, R)!
    d.add_point(C, "C"); d.add_point(Rpt); d.add_point(A, "A")
    c_c = g.Circle(C, 240.0)
    d.construct_circle(C, Rpt); d.style(color="black", pattern="solid", weight="thick")

    P = c_c.point_at_angle(-55)
    d.add_point(P, "P")
    d.construct_segment(A, P); d.style(color="sky", pattern="dashed", weight="thin")
    d.construct_segment(C, P); d.style(color="sky", pattern="dashed", weight="thin")
    d.construct_angle_bisector(A, C, P); d.style(color="green", pattern="dashed", weight="medium")
    bis = g.angle_bisector(A, C, P)
    M = g.line_line_intersect(bis, g.Line(A, P))
    d.construct_intersection(g.pick_safe_click_on_line(bis, [C, A, P, M], bounds=BOUNDS), g.lerp(A, M, 0.5), "M")
    d.style(color="red"); d.display("trace")

    d.deselect(); d.pause(0.25)
    d.drag_vertex(P, [c_c.point_at_angle(-135), c_c.point_at_angle(135), c_c.point_at_angle(45), c_c.point_at_angle(-55)], step_dur=0.7)
    d.deselect(); d.pause(0.25)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch02_s50_ex08.png")
    d.finish_problem("sketches/ch02/s50_ex08_locus_bisector_circle.gsp")


# §50 Ex. 9: Variable tri ABC with fixed base BC and fixed circumcircle (O) -> loci of Mb, Mc, and mid(Mb Mc)!
def build_s50_09(d: GSPDriver) -> None:
    d.begin_problem("videos/ch02_s50_ex09_locus_midpoints_circumcircle.mp4")
    O, Rpt = (980, 820), (1280, 820)  # R = 300
    d.add_point(O, "O"); d.add_point(Rpt)
    c_o = g.Circle(O, 300.0)
    d.construct_circle(O, Rpt); d.style(color="black", pattern="solid", weight="thick")

    B, C = c_o.point_at_angle(145), c_o.point_at_angle(35)
    A = c_o.point_at_angle(-75)
    d.add_point(B, "B"); d.add_point(C, "C"); d.add_point(A, "A")
    r.draw_triangle(d, A, B, C, color="black", weight="medium")

    Mc, Mb = g.midpoint(A, B), g.midpoint(A, C)
    d.construct_midpoint(Mc, "Mc"); d.style(color="blue"); d.display("trace")
    d.construct_midpoint(Mb, "Mb"); d.style(color="green"); d.display("trace")
    d.construct_segment(Mc, Mb); d.style(color="sky", pattern="dashed", weight="thin")
    N = g.midpoint(Mc, Mb)
    d.construct_midpoint(N, "N"); d.style(color="red"); d.display("trace")

    d.deselect(); d.pause(0.25)
    d.drag_vertex(A, [c_o.point_at_angle(-150), c_o.point_at_angle(90), c_o.point_at_angle(-20), c_o.point_at_angle(-75)], step_dur=0.75)
    d.deselect(); d.pause(0.25)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch02_s50_ex09.png")
    d.finish_problem("sketches/ch02/s50_ex09_locus_midpoints_circumcircle.gsp")


# §50 Ex. 10: Collinear A, B, C; perps BB', CC' onto variable line through A -> locus of M = BC' n B'C is a circle!
def build_s50_10(d: GSPDriver) -> None:
    d.begin_problem("videos/ch02_s50_ex10_locus_perp_diagonals.mp4")
    A, B, C = (620, 820), (960, 820), (1380, 820)
    d.add_point(A, "A"); d.add_point(B, "B"); d.add_point(C, "C")
    d.construct_segment(A, C); d.style(color="black", pattern="solid", weight="medium")

    # Movable direction point U on circle (A, 220) -> rotating line AU through A!
    R_u = (840, 820); d.add_point(R_u)
    d.construct_circle(A, R_u); d.style(color="sky", pattern="dashed", weight="thin")
    c_u = g.Circle(A, 220.0)
    U = c_u.point_at_angle(-38)
    d.add_point(U, "U")
    d.construct_line(A, U); d.style(color="black", pattern="solid", weight="thick")
    l_au = g.Line(A, U)

    d.construct_perp(B, g.midpoint(A, U)); d.style(color="sky", pattern="dashed", weight="thin")
    d.construct_perp(C, g.midpoint(A, U)); d.style(color="sky", pattern="dashed", weight="thin")
    Bp, Cp = g.foot_of_perp(B, l_au), g.foot_of_perp(C, l_au)
    d.construct_intersection(g.midpoint(B, Bp), g.midpoint(U, Bp), "B'")
    d.construct_intersection(g.midpoint(C, Cp), g.midpoint(Bp, Cp), "C'")

    d.construct_segment(B, Cp); d.style(color="green", pattern="solid", weight="medium")
    d.construct_segment(Bp, C); d.style(color="green", pattern="solid", weight="medium")
    M = g.line_line_intersect(g.Line(B, Cp), g.Line(Bp, C))
    d.construct_intersection(g.lerp(B, M, 0.4), g.lerp(C, M, 0.4), "M")
    d.style(color="red"); d.display("trace")

    d.deselect(); d.pause(0.25)
    d.drag_vertex(U, [c_u.point_at_angle(-75), c_u.point_at_angle(35), c_u.point_at_angle(75), c_u.point_at_angle(-38)], step_dur=0.75)
    d.deselect(); d.pause(0.25)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch02_s50_ex10.png")
    d.finish_problem("sketches/ch02/s50_ex10_locus_perp_diagonals.gsp")


# §50 Ex. 11: On base BC of tri ABC find P so AP^2 : BP*PC = 1 (i.e. AP = PQ where Q = AP n circumcircle!)
# (H(A, 2)(BC) n Circumcircle(A, B, C) -> Q -> P = AQ n BC!)
def build_s50_11(d: GSPDriver) -> None:
    d.begin_problem("videos/ch02_s50_ex11_base_pt_AP2_BP_PC.mp4")
    # Choose acute/obtuse tri so H(A, 2)(BC) crosses circumcircle cleanly!
    # Check: O=(980, 820), R=260; A at -90 (980, 560), B at 165 (729, 887), C at 15 (1231, 887) ->
    # Wait: y_A = 560, y_BC = 887 -> dist(A, BC) = 327, so H(A, 2)(BC) is at y = 560 + 654 = 1214 > 1080 (misses!).
    # Need dist(A, BC) < R! Put B at -155 (744, 710), C at -25 (1216, 710), A at -90 (980, 560) -> dist(A, BC) = 150!
    # Then H(A, 2)(BC) is at y = 560 + 300 = 860 (cleanly inside circle y:[560..1080]!!)!
    A, B, C = (960, 560), (740, 720), (1220, 720)
    d.add_point(A, "A"); d.add_point(B, "B"); d.add_point(C, "C")
    r.draw_triangle(d, A, B, C, color="black", weight="thick")

    d.invoke_tool("Circumcircle", A, B, C)
    circ = g.circumcircle(A, B, C)

    # H(A, 2)(BC): reflect A across B -> B2, parallel through B2 to BC meets circumcircle at Q1, Q2!
    B2 = r.reflect_point_across_point(d, A, B)
    d.construct_parallel(B2, g.midpoint(B, C)); d.style(color="green", pattern="dashed", weight="medium")
    l_hom = g.parallel_line(B2, g.Line(B, C))
    q_pts = g.line_circle_intersect(l_hom, circ)
    Q = q_pts[0] if q_pts[0][0] > q_pts[1][0] else q_pts[1]
    avoid = [A, B, C, circ.center, B2, q_pts[0], q_pts[1]]
    d.construct_intersection(g.pick_safe_click_on_line(l_hom, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_circle(circ, avoid, bounds=BOUNDS))
    d.label_point(Q, "Q"); d.select_objects(B2); d.hide_selected()

    d.construct_segment(A, Q); d.style(color="blue", pattern="solid", weight="thick")
    P = g.line_line_intersect(g.Line(A, Q), g.Line(B, C))
    d.construct_intersection(g.midpoint(A, P), g.lerp(B, C, 0.2), "P")
    d.style(color="red")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch02_s50_ex11.png")
    d.drag_vertex(A, [(1020, 580), (900, 570), (960, 560)], step_dur=0.55)
    d.finish_problem("sketches/ch02/s50_ex11_base_pt_AP2_BP_PC.gsp")


# §53 Ex. 1: Triangle ABC ~ equilateral (or 30-60-90) with fixed A, B on l1, C on l2! (§51 locus of C is a line!)
def build_s53_01(d: GSPDriver) -> None:
    d.begin_problem("videos/ch02_s53_ex01_sim_tri_pt_two_lines.mp4")
    # Build equilateral tri ABC (clean 60-deg spiral similarity!) with fixed A, B on l1, C on l2!
    A = (740, 820)
    L1a, L1b = (940, 560), (1080, 1020)
    L2a, L2b = (1000, 560), (1380, 940)
    d.add_point(A, "A"); d.add_point(L1a); d.add_point(L1b); d.add_point(L2a); d.add_point(L2b)
    d.construct_line(L1a, L1b); d.style(color="black", pattern="solid", weight="thick")
    d.construct_line(L2a, L2b); d.style(color="black", pattern="solid", weight="thick")
    l1, l2 = g.Line(L1a, L1b), g.Line(L2a, L2b)

    # Two trial B1, B2 on l1 -> rotate by -60 deg (up-right) around A via equilateral triangles -> line C1 C2 meets l2 at C!
    def eq_third(P: g.Pt) -> g.Pt:
        d.construct_circle(A, P); d.construct_circle(P, A)
        ca, cp = g.Circle(A, g.dist(A, P)), g.Circle(P, g.dist(A, P))
        pts = g.circle_circle_intersect(ca, cp)
        Q = pts[0] if pts[0][1] < pts[1][1] else pts[1]
        Q_low = pts[1] if Q == pts[0] else pts[0]
        ca_pt = g.pick_safe_click_on_circle(ca, [A, P, Q, Q_low], bounds=BOUNDS)
        cp_pt = g.pick_safe_click_on_circle(cp, [A, P, Q, Q_low], bounds=BOUNDS)
        d.construct_intersection(ca_pt, cp_pt)
        d.select_objects(ca_pt, cp_pt, Q_low); d.hide_selected()
        return Q

    B1, B2 = g.lerp(L1a, L1b, 0.45), g.lerp(L1a, L1b, 0.72)
    d.add_point(B1, "B1"); d.add_point(B2, "B2")
    C1 = eq_third(B1); d.label_point(C1, "C1")
    C2 = eq_third(B2); d.label_point(C2, "C2")

    # Locus line C1 C2 meets l2 at EXACT vertex C!
    d.construct_line(C1, C2); d.style(color="green", pattern="dashed", weight="medium")
    l_loc = g.Line(C1, C2)
    C = g.line_line_intersect(l_loc, l2)
    avoid = [A, L1a, L1b, L2a, L2b, B1, B2, C1, C2, C]
    d.construct_intersection(g.pick_safe_click_on_line(l_loc, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_line(l2, avoid, bounds=BOUNDS), "C")

    # Recover B on l1 (third vertex of equilateral tri on AC)!
    d.construct_circle(A, C); d.construct_circle(C, A)
    ca, cc = g.Circle(A, g.dist(A, C)), g.Circle(C, g.dist(A, C))
    b_pts = g.circle_circle_intersect(ca, cc)
    B = b_pts[0] if b_pts[0][1] > b_pts[1][1] else b_pts[1]
    B_other = b_pts[1] if B == b_pts[0] else b_pts[0]
    ca_pt = g.pick_safe_click_on_circle(ca, [A, C, B, B_other], bounds=BOUNDS)
    cc_pt = g.pick_safe_click_on_circle(cc, [A, C, B, B_other], bounds=BOUNDS)
    d.construct_intersection(ca_pt, cc_pt)
    d.label_point(B, "B"); d.select_objects(ca_pt, cc_pt, B_other); d.hide_selected()

    r.draw_triangle(d, A, B, C, color="blue", weight="thick")
    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch02_s53_ex01.png")
    d.drag_vertex(A, [(780, 860), (700, 780), (740, 820)], step_dur=0.55)
    d.finish_problem("sketches/ch02/s53_ex01_sim_tri_pt_two_lines.gsp")


# §53 Ex. 2: In tri UVW inscribe tri ABC (equilateral / similar) given vertex A on side VW!
def build_s53_02(d: GSPDriver) -> None:
    d.begin_problem("videos/ch02_s53_ex02_inscribe_sim_tri_given_A.mp4")
    U, V, W = (980, 480), (680, 960), (1320, 960)
    d.add_point(U, "U"); d.add_point(V, "V"); d.add_point(W, "W")
    r.draw_triangle(d, U, V, W, color="black", weight="thick")

    A = g.lerp(V, W, 0.42); d.add_point(A, "A")

    def eq_rot(P: g.Pt) -> g.Pt:
        d.construct_circle(A, P); d.construct_circle(P, A)
        ca, cp = g.Circle(A, g.dist(A, P)), g.Circle(P, g.dist(A, P))
        pts = g.circle_circle_intersect(ca, cp)
        # Rotate A->P (up-left) clockwise by 60 deg -> larger x!
        Q = pts[0] if pts[0][0] > pts[1][0] else pts[1]
        Q_other = pts[1] if Q == pts[0] else pts[0]
        ca_pt = g.pick_safe_click_on_circle(ca, [A, P, Q, Q_other], bounds=BOUNDS)
        cp_pt = g.pick_safe_click_on_circle(cp, [A, P, Q, Q_other], bounds=BOUNDS)
        d.construct_intersection(ca_pt, cp_pt)
        d.select_objects(ca_pt, cp_pt, Q_other); d.hide_selected()
        return Q

    B1, B2 = g.lerp(V, U, 0.35), g.lerp(V, U, 0.65)
    d.add_point(B1); d.add_point(B2)
    C1 = eq_rot(B1); C2 = eq_rot(B2)
    d.construct_line(C1, C2); d.style(color="green", pattern="dashed", weight="medium")
    l_loc = g.Line(C1, C2)
    C = g.line_line_intersect(l_loc, g.Line(U, W))
    d.construct_intersection(g.pick_safe_click_on_line(l_loc, [U, V, W, A, C1, C2, C], bounds=BOUNDS),
                             g.lerp(U, W, 0.25), "C")
    d.select_objects(B1, B2, C1, C2); d.hide_selected()

    d.construct_circle(A, C); d.construct_circle(C, A)
    ca, cc = g.Circle(A, g.dist(A, C)), g.Circle(C, g.dist(A, C))
    b_pts = g.circle_circle_intersect(ca, cc)
    B = b_pts[0] if b_pts[0][0] < b_pts[1][0] else b_pts[1]
    B_other = b_pts[1] if B == b_pts[0] else b_pts[0]
    ca_pt = g.pick_safe_click_on_circle(ca, [A, C, B, B_other], bounds=BOUNDS)
    cc_pt = g.pick_safe_click_on_circle(cc, [A, C, B, B_other], bounds=BOUNDS)
    d.construct_intersection(ca_pt, cc_pt)
    d.label_point(B, "B"); d.select_objects(ca_pt, cc_pt, B_other); d.hide_selected()

    r.draw_triangle(d, A, B, C, color="blue", weight="thick")
    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch02_s53_ex02.png")
    d.drag_vertex(A, [g.lerp(V, W, 0.25), g.lerp(V, W, 0.62), g.lerp(V, W, 0.42)], step_dur=0.6)
    d.finish_problem("sketches/ch02/s53_ex02_inscribe_sim_tri_given_A.gsp")


# §53 Ex. 3: Triangle ABC (equilateral / similar) with vertices on 3 given lines l1, l2, l3!
def build_s53_03(d: GSPDriver) -> None:
    d.begin_problem("videos/ch02_s53_ex03_sim_tri_three_lines.mp4")
    # Pick any movable A on l1, then apply §53 Ex. 1 to l2, l3 -> dynamic 1-parameter family!
    L1a, L1b = (680, 960), (1320, 930)
    L2a, L2b = (700, 880), (960, 480)
    L3a, L3b = (1020, 480), (1300, 890)
    d.add_point(L1a); d.add_point(L1b); d.add_point(L2a); d.add_point(L2b); d.add_point(L3a); d.add_point(L3b)
    d.construct_line(L1a, L1b); d.style(color="black", pattern="solid", weight="thick")
    d.construct_line(L2a, L2b); d.style(color="black", pattern="solid", weight="thick")
    d.construct_line(L3a, L3b); d.style(color="black", pattern="solid", weight="thick")
    l1, l2, l3 = g.Line(L1a, L1b), g.Line(L2a, L2b), g.Line(L3a, L3b)

    A = g.lerp(L1a, L1b, 0.45); d.add_point(A, "A")

    def eq_rot(P: g.Pt) -> g.Pt:
        d.construct_circle(A, P); d.construct_circle(P, A)
        ca, cp = g.Circle(A, g.dist(A, P)), g.Circle(P, g.dist(A, P))
        pts = g.circle_circle_intersect(ca, cp)
        Q = pts[0] if pts[0][0] > pts[1][0] else pts[1]
        Q_other = pts[1] if Q == pts[0] else pts[0]
        ca_pt = g.pick_safe_click_on_circle(ca, [A, P, Q, Q_other], bounds=BOUNDS)
        cp_pt = g.pick_safe_click_on_circle(cp, [A, P, Q, Q_other], bounds=BOUNDS)
        d.construct_intersection(ca_pt, cp_pt)
        d.select_objects(ca_pt, cp_pt, Q_other); d.hide_selected()
        return Q

    B1, B2 = g.lerp(L2a, L2b, 0.35), g.lerp(L2a, L2b, 0.65)
    d.add_point(B1); d.add_point(B2)
    C1 = eq_rot(B1); C2 = eq_rot(B2)
    d.construct_line(C1, C2); d.style(color="green", pattern="dashed", weight="medium")
    l_loc = g.Line(C1, C2)
    C = g.line_line_intersect(l_loc, l3)
    d.construct_intersection(g.pick_safe_click_on_line(l_loc, [A, C1, C2, C], bounds=BOUNDS),
                             g.lerp(L3a, L3b, 0.2), "C")
    d.select_objects(B1, B2, C1, C2); d.hide_selected()

    d.construct_circle(A, C); d.construct_circle(C, A)
    ca, cc = g.Circle(A, g.dist(A, C)), g.Circle(C, g.dist(A, C))
    b_pts = g.circle_circle_intersect(ca, cc)
    B = b_pts[0] if b_pts[0][0] < b_pts[1][0] else b_pts[1]
    B_other = b_pts[1] if B == b_pts[0] else b_pts[0]
    ca_pt = g.pick_safe_click_on_circle(ca, [A, C, B, B_other], bounds=BOUNDS)
    cc_pt = g.pick_safe_click_on_circle(cc, [A, C, B, B_other], bounds=BOUNDS)
    d.construct_intersection(ca_pt, cc_pt)
    d.label_point(B, "B"); d.select_objects(ca_pt, cc_pt, B_other); d.hide_selected()

    r.draw_triangle(d, A, B, C, color="blue", weight="thick")
    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch02_s53_ex03.png")
    d.drag_vertex(A, [g.lerp(L1a, L1b, 0.30), g.lerp(L1a, L1b, 0.60), g.lerp(L1a, L1b, 0.45)], step_dur=0.6)
    d.finish_problem("sketches/ch02/s53_ex03_sim_tri_three_lines.gsp")


# §53 Ex. 4: Fixed A, P on CD, AP meets parallel EF at R, PQ = AR, const <APQ = 90 -> locus of Q is a line!
def build_s53_04(d: GSPDriver) -> None:
    d.begin_problem("videos/ch02_s53_ex04_locus_Q_parallel_lines.mp4")
    A = (860, 440)
    C, D = (460, 820), (1560, 820)
    E = (460, 660)  # EF || CD
    d.add_point(A, "A"); d.add_point(C, "C"); d.add_point(D, "D"); d.add_point(E)
    d.construct_line(C, D); d.style(color="black", pattern="solid", weight="thick")
    d.construct_parallel(E, (700, 820)); d.style(color="black", pattern="dashed", weight="medium")

    P = (1060, 820); d.add_point(P, "P")
    d.construct_line(A, P); d.style(color="sky", pattern="dashed", weight="thin")
    l_ap = g.Line(A, P)
    R = g.line_line_intersect(l_ap, g.Line(E, (1560, 660)))
    d.construct_intersection(g.midpoint(A, R), (700, 660), "R")
    d.construct_segment(A, R)

    # PQ = AR at right angle <APQ = 90 -> Q traces a straight line!
    d.construct_perp(P, g.midpoint(A, R)); d.style(color="green", pattern="dashed", weight="medium")
    p_pq = g.perp_line(P, l_ap)
    d.construct_circle_by_radius(P, g.midpoint(A, R)); c_p = g.Circle(P, g.dist(A, R))
    q_pts = g.line_circle_intersect(p_pq, c_p)
    Q = q_pts[0] if q_pts[0][0] > q_pts[1][0] else q_pts[1]
    Q_other = q_pts[1] if Q == q_pts[0] else q_pts[0]
    avoid = [A, C, D, E, P, R, Q, Q_other]
    cp_pt = g.pick_safe_click_on_circle(c_p, avoid, bounds=BOUNDS)
    d.construct_intersection(g.pick_safe_click_on_line(p_pq, avoid, bounds=BOUNDS), cp_pt)
    d.label_point(Q, "Q"); d.style(color="red"); d.display("trace")
    d.select_objects(cp_pt, Q_other); d.hide_selected()
    d.construct_segment(P, Q); d.style(color="blue", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.25)
    d.drag_vertex(P, [(740, 820), (1260, 820), (1060, 820)], step_dur=0.7)
    d.deselect(); d.pause(0.25)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch02_s53_ex04.png")
    d.finish_problem("sketches/ch02/s53_ex04_locus_Q_parallel_lines.gsp")


# §53 Ex. 5: Variable regular hexagon with fixed vertex A whose center O moves on line l ->
# all 5 remaining vertices trace concurrent straight lines!
def build_s53_05(d: GSPDriver) -> None:
    d.begin_problem("videos/ch02_s53_ex05_regular_hexagon_loci.mp4")
    A = (740, 820)
    L1, L2 = (940, 440), (1180, 1140)
    d.add_point(A, "A"); d.add_point(L1); d.add_point(L2)
    d.construct_line(L1, L2); d.style(color="black", pattern="solid", weight="thick")

    O = g.lerp(L1, L2, 0.52); d.add_point(O, "O")  # snaps onto line l!
    # Construct regular hexagon ABCDEF centered at O with vertex A:
    # D = reflect(A, O); B, F = circle(O, A) n circle(A, O); C, E = reflect(F, O), reflect(B, O)!
    d.construct_circle(O, A); d.style(color="sky", pattern="dashed", weight="thin")
    d.construct_circle(A, O)
    co, ca = g.Circle(O, g.dist(O, A)), g.Circle(A, g.dist(O, A))
    bf = g.circle_circle_intersect(co, ca)
    B = bf[0] if bf[0][1] < bf[1][1] else bf[1]
    F = bf[1] if B == bf[0] else bf[0]
    avoid = [A, L1, L2, O, B, F]
    ca_pt = g.pick_safe_click_on_circle(ca, avoid, bounds=BOUNDS)
    d.construct_intersection(g.pick_safe_click_on_circle(co, avoid, bounds=BOUNDS), ca_pt)
    d.label_point(B, "B"); d.label_point(F, "F")
    d.select_objects(ca_pt); d.hide_selected()

    D = r.reflect_point_across_point(d, A, O, label="D")
    E = r.reflect_point_across_point(d, B, O, label="E")
    C = r.reflect_point_across_point(d, F, O, label="C")
    for u, v in [(A, B), (B, C), (C, D), (D, E), (E, F), (F, A)]:
        d.construct_segment(u, v); d.style(color="blue", pattern="solid", weight="thick")

    # Turn on trace for B, C, D, E, F -> 5 straight lines concurring on l!
    for pt, col in [(B, "red"), (C, "green"), (D, "purple"), (E, "green"), (F, "red")]:
        d.select_objects(pt); d.style(color=col); d.display("trace")

    d.deselect(); d.pause(0.25)
    d.drag_vertex(O, [g.lerp(L1, L2, 0.34), g.lerp(L1, L2, 0.72), g.lerp(L1, L2, 0.52)], step_dur=0.75)
    d.deselect(); d.pause(0.25)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch02_s53_ex05.png")
    d.finish_problem("sketches/ch02/s53_ex05_regular_hexagon_loci.gsp")


# §53 Ex. 6: Equilateral (similar) tri ABC with fixed A, B on circle (O1), C on circle (O2)!
# (§53: rotate circle (O1) by 60 deg around A -> circle (O1') meets (O2) at C!)
def build_s53_06(d: GSPDriver) -> None:
    d.begin_problem("videos/ch02_s53_ex06_sim_tri_pt_two_circles.mp4")
    A = (800, 880)
    O1, R1 = (1080, 850), (1200, 850)  # r1 = 120
    O2, R2 = (990, 680), (1130, 680)   # r2 = 140
    d.add_point(A, "A"); d.add_point(O1, "O1"); d.add_point(R1); d.add_point(O2, "O2"); d.add_point(R2)
    c1, c2 = g.Circle(O1, 120.0), g.Circle(O2, 140.0)
    d.construct_circle(O1, R1); d.style(color="black", pattern="solid", weight="thick")
    d.construct_circle(O2, R2); d.style(color="black", pattern="solid", weight="thick")
    d.construct_segment(O1, R1)

    # Rotate center O1 by -60 deg around A (equilateral tri A O1 O1') -> rotated circle (O1', r1)!
    d.construct_circle(A, O1); d.construct_circle(O1, A)
    ca, co1 = g.Circle(A, g.dist(A, O1)), g.Circle(O1, g.dist(A, O1))
    o_pts = g.circle_circle_intersect(ca, co1)
    O1p = o_pts[0] if o_pts[0][1] < o_pts[1][1] else o_pts[1]
    O1p_low = o_pts[1] if O1p == o_pts[0] else o_pts[0]
    ca_pt = g.pick_safe_click_on_circle(ca, [A, O1, O1p, O1p_low], bounds=BOUNDS)
    co1_pt = g.pick_safe_click_on_circle(co1, [A, O1, O1p, O1p_low], bounds=BOUNDS)
    d.construct_intersection(ca_pt, co1_pt)
    d.label_point(O1p, "O1'"); d.select_objects(ca_pt, co1_pt, O1p_low); d.hide_selected()

    d.construct_circle_by_radius(O1p, g.midpoint(O1, R1)); d.style(color="green", pattern="dashed", weight="medium")
    c1p = g.Circle(O1p, 120.0)
    c_pts = g.circle_circle_intersect(c1p, c2)
    C = c_pts[0] if c_pts[0][0] > c_pts[1][0] else c_pts[1]
    avoid = [A, O1, R1, O2, R2, O1p, c_pts[0], c_pts[1]]
    d.construct_intersection(g.pick_safe_click_on_circle(c1p, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c2, avoid, bounds=BOUNDS))
    d.label_point(C, "C")

    # Recover B on (O1) by rotating C by +60 deg around A!
    d.construct_circle(A, C); d.construct_circle(C, A)
    cac, cc = g.Circle(A, g.dist(A, C)), g.Circle(C, g.dist(A, C))
    b_pts = g.circle_circle_intersect(cac, cc)
    B = b_pts[0] if b_pts[0][1] > b_pts[1][1] else b_pts[1]
    B_other = b_pts[1] if B == b_pts[0] else b_pts[0]
    cac_pt = g.pick_safe_click_on_circle(cac, [A, C, B, B_other], bounds=BOUNDS)
    cc_pt = g.pick_safe_click_on_circle(cc, [A, C, B, B_other], bounds=BOUNDS)
    d.construct_intersection(cac_pt, cc_pt)
    d.label_point(B, "B"); d.select_objects(cac_pt, cc_pt, B_other); d.hide_selected()

    r.draw_triangle(d, A, B, C, color="blue", weight="thick")
    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch02_s53_ex06.png")
    d.drag_vertex(A, [(830, 860), (770, 900), (800, 880)], step_dur=0.55)
    d.finish_problem("sketches/ch02/s53_ex06_sim_tri_pt_two_circles.gsp")


# §53 Ex. 7: Equilateral (similar) tri ABC with vertices on 3 given circles (O1), (O2), (O3)!
def build_s53_07(d: GSPDriver) -> None:
    d.begin_problem("videos/ch02_s53_ex07_sim_tri_three_circles.mp4")
    O0, R0 = (680, 960), (800, 960)    # r0 = 120 (holds movable A!)
    O1, R1 = (1140, 920), (1300, 920)  # r1 = 160
    O2, R2 = (1060, 560), (1240, 560)  # r2 = 180 (dist(O1', O3) ~ 110px -> clean ~70 deg crossing!)
    d.add_point(O0, "O1"); d.add_point(R0); d.add_point(O1, "O2"); d.add_point(R1); d.add_point(O2, "O3"); d.add_point(R2)
    c0, c1, c2 = g.Circle(O0, 120.0), g.Circle(O1, 160.0), g.Circle(O2, 180.0)
    d.construct_circle(O0, R0); d.style(color="black", pattern="solid", weight="thick")
    d.construct_circle(O1, R1); d.style(color="black", pattern="solid", weight="thick")
    d.construct_circle(O2, R2); d.style(color="black", pattern="solid", weight="thick")
    d.construct_segment(O1, R1)

    A = c0.point_at_angle(-20); d.add_point(A, "A")
    d.construct_circle(A, O1); d.construct_circle(O1, A)
    ca, co1 = g.Circle(A, g.dist(A, O1)), g.Circle(O1, g.dist(A, O1))
    o_pts = g.circle_circle_intersect(ca, co1)
    O1p = o_pts[0] if o_pts[0][1] < o_pts[1][1] else o_pts[1]
    O1p_low = o_pts[1] if O1p == o_pts[0] else o_pts[0]
    ca_pt = g.pick_safe_click_on_circle(ca, [A, O1, O1p, O1p_low], bounds=BOUNDS)
    co1_pt = g.pick_safe_click_on_circle(co1, [A, O1, O1p, O1p_low], bounds=BOUNDS)
    d.construct_intersection(ca_pt, co1_pt)
    d.select_objects(ca_pt, co1_pt, O1p_low); d.hide_selected()

    d.construct_circle_by_radius(O1p, g.midpoint(O1, R1)); d.style(color="green", pattern="dashed", weight="medium")
    c1p = g.Circle(O1p, 160.0)
    c_pts = g.circle_circle_intersect(c1p, c2)
    C = c_pts[0] if c_pts[0][0] > c_pts[1][0] else c_pts[1]
    avoid = [O0, R0, O1, R1, O2, R2, A, O1p, c_pts[0], c_pts[1]]
    d.construct_intersection(g.pick_safe_click_on_circle(c1p, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c2, avoid, bounds=BOUNDS))
    d.label_point(C, "C")

    d.construct_circle(A, C); d.construct_circle(C, A)
    cac, cc = g.Circle(A, g.dist(A, C)), g.Circle(C, g.dist(A, C))
    b_pts = g.circle_circle_intersect(cac, cc)
    B = b_pts[0] if b_pts[0][1] > b_pts[1][1] else b_pts[1]
    B_other = b_pts[1] if B == b_pts[0] else b_pts[0]
    cac_pt = g.pick_safe_click_on_circle(cac, [A, C, B, B_other], bounds=BOUNDS)
    cc_pt = g.pick_safe_click_on_circle(cc, [A, C, B, B_other], bounds=BOUNDS)
    d.construct_intersection(cac_pt, cc_pt)
    d.label_point(B, "B"); d.select_objects(cac_pt, cc_pt, B_other); d.hide_selected()

    r.draw_triangle(d, A, B, C, color="blue", weight="thick")
    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch02_s53_ex07.png")
    d.drag_vertex(A, [c0.point_at_angle(25), c0.point_at_angle(-55), c0.point_at_angle(-20)], step_dur=0.6)
    d.finish_problem("sketches/ch02/s53_ex07_sim_tri_three_circles.gsp")


# §53 Ex. 8: Equilateral (similar) tri ABC with fixed A, B on circle (O1), C on line l!
def build_s53_08(d: GSPDriver) -> None:
    d.begin_problem("videos/ch02_s53_ex08_sim_tri_pt_circle_line.mp4")
    A = (740, 960)
    O1, R1 = (1120, 920), (1280, 920)  # r1 = 160
    L1, L2 = (660, 560), (1380, 680)
    d.add_point(A, "A"); d.add_point(O1, "O1"); d.add_point(R1); d.add_point(L1); d.add_point(L2)
    d.construct_circle(O1, R1); d.style(color="black", pattern="solid", weight="thick")
    d.construct_line(L1, L2); d.style(color="black", pattern="solid", weight="thick")
    d.construct_segment(O1, R1)
    l_line = g.Line(L1, L2)

    d.construct_circle(A, O1); d.construct_circle(O1, A)
    ca, co1 = g.Circle(A, g.dist(A, O1)), g.Circle(O1, g.dist(A, O1))
    o_pts = g.circle_circle_intersect(ca, co1)
    O1p = o_pts[0] if o_pts[0][1] < o_pts[1][1] else o_pts[1]
    O1p_low = o_pts[1] if O1p == o_pts[0] else o_pts[0]
    ca_pt = g.pick_safe_click_on_circle(ca, [A, O1, O1p, O1p_low], bounds=BOUNDS)
    co1_pt = g.pick_safe_click_on_circle(co1, [A, O1, O1p, O1p_low], bounds=BOUNDS)
    d.construct_intersection(ca_pt, co1_pt)
    d.label_point(O1p, "O1'"); d.select_objects(ca_pt, co1_pt, O1p_low); d.hide_selected()

    d.construct_circle_by_radius(O1p, g.midpoint(O1, R1)); d.style(color="green", pattern="dashed", weight="medium")
    c1p = g.Circle(O1p, 160.0)
    c_pts = g.line_circle_intersect(l_line, c1p)
    C = c_pts[0] if c_pts[0][0] > c_pts[1][0] else c_pts[1]
    avoid = [A, O1, R1, L1, L2, O1p, c_pts[0], c_pts[1]]
    d.construct_intersection(g.pick_safe_click_on_line(l_line, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c1p, avoid, bounds=BOUNDS))
    d.label_point(C, "C")

    d.construct_circle(A, C); d.construct_circle(C, A)
    cac, cc = g.Circle(A, g.dist(A, C)), g.Circle(C, g.dist(A, C))
    b_pts = g.circle_circle_intersect(cac, cc)
    B = b_pts[0] if b_pts[0][1] > b_pts[1][1] else b_pts[1]
    B_other = b_pts[1] if B == b_pts[0] else b_pts[0]
    cac_pt = g.pick_safe_click_on_circle(cac, [A, C, B, B_other], bounds=BOUNDS)
    cc_pt = g.pick_safe_click_on_circle(cc, [A, C, B, B_other], bounds=BOUNDS)
    d.construct_intersection(cac_pt, cc_pt)
    d.label_point(B, "B"); d.select_objects(cac_pt, cc_pt, B_other); d.hide_selected()

    r.draw_triangle(d, A, B, C, color="blue", weight="thick")
    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch02_s53_ex08.png")
    d.drag_vertex(A, [(780, 940), (700, 980), (740, 960)], step_dur=0.55)
    d.finish_problem("sketches/ch02/s53_ex08_sim_tri_pt_circle_line.gsp")


# Ch. II Supp. 1: Cevians AL, BL, CL meet sides in A', B', C'; parallels through A' to BB', CC' -> P, Q, R, S collinear!
def build_supp01(d: GSPDriver) -> None:
    d.begin_problem("videos/ch02_supp_ex01_cevian_collinear_PQRS.mp4")
    A, B, C = (940, 440), (600, 1060), (1420, 1060)
    L = (980, 820)
    d.add_point(A, "A"); d.add_point(B, "B"); d.add_point(C, "C"); d.add_point(L, "L")
    r.draw_triangle(d, A, B, C, color="black", weight="thick")

    d.construct_line(A, L); d.style(color="sky", pattern="dashed", weight="thin")
    d.construct_line(B, L); d.style(color="sky", pattern="dashed", weight="thin")
    d.construct_line(C, L); d.style(color="sky", pattern="dashed", weight="thin")
    Ap = g.line_line_intersect(g.Line(A, L), g.Line(B, C))
    Bp = g.line_line_intersect(g.Line(B, L), g.Line(A, C))
    Cp = g.line_line_intersect(g.Line(C, L), g.Line(A, B))
    d.construct_intersection(g.midpoint(L, Ap), g.lerp(B, C, 0.15), "A'")
    d.construct_intersection(g.midpoint(L, Bp), g.lerp(A, C, 0.15), "B'")
    d.construct_intersection(g.midpoint(L, Cp), g.lerp(A, B, 0.15), "C'")

    # Parallels through A' to BB' (meets AC at P), CC' (meets AB at Q), AC (meets BB' at R), AB (meets CC' at S)!
    d.construct_parallel(Ap, g.midpoint(B, L)); d.style(color="green", pattern="dashed", weight="thin")
    d.construct_parallel(Ap, g.midpoint(C, L)); d.style(color="green", pattern="dashed", weight="thin")
    d.construct_parallel(Ap, g.lerp(A, C, 0.2)); d.style(color="green", pattern="dashed", weight="thin")
    d.construct_parallel(Ap, g.lerp(A, B, 0.2)); d.style(color="green", pattern="dashed", weight="thin")

    l_p = g.parallel_line(Ap, g.Line(B, L))
    l_q = g.parallel_line(Ap, g.Line(C, L))
    l_r = g.parallel_line(Ap, g.Line(A, C))
    l_s = g.parallel_line(Ap, g.Line(A, B))
    P = g.line_line_intersect(l_p, g.Line(A, C))
    Q = g.line_line_intersect(l_q, g.Line(A, B))
    R = g.line_line_intersect(l_r, g.Line(B, L))
    S = g.line_line_intersect(l_s, g.Line(C, L))
    d.construct_intersection(g.midpoint(Ap, P), g.lerp(A, C, 0.85), "P")
    d.construct_intersection(g.midpoint(Ap, Q), g.lerp(A, B, 0.85), "Q")
    d.construct_intersection(g.midpoint(Ap, R), g.midpoint(B, L), "R")
    d.construct_intersection(g.midpoint(Ap, S), g.midpoint(C, L), "S")

    # Thick red line PQ passes dead-center through ALL FOUR points P, Q, R, S!
    d.construct_line(P, Q); d.style(color="red", pattern="solid", weight="thick")
    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch02_supp_ex01.png")
    d.drag_vertex(L, [(1060, 840), (880, 780), (980, 820)], step_dur=0.6)
    d.finish_problem("sketches/ch02/supp_ex01_cevian_collinear_PQRS.gsp")


# Ch. II Supp. 3: Construct tri ABC in circumcircle (O, R) with area OBC : OCA : OAB = p : q : r!
# (Build SSS tri PQR with sides p, q, r -> exterior angles 180-P, 180-Q, 180-R ARE the exact central angles 2A, 2B, 2C!)
def build_supp03(d: GSPDriver) -> None:
    d.begin_problem("videos/ch02_supp_ex03_inscribe_tri_area_ratios.mp4")
    p1, p2, seg_p, lp = r.add_given_segment(d, (220, 195), (460, 195))  # p = 240
    q1, q2, seg_q, lq = r.add_given_segment(d, (220, 255), (430, 255))  # q = 210
    r1, r2, seg_r, lr = r.add_given_segment(d, (220, 315), (400, 315))  # r = 180

    # Auxiliary SSS triangle PQR with QR = p, PR = q, PQ = r (top right!)
    Q0, X0 = (680, 420), (1200, 420)
    d.add_point(Q0, "Q"); d.add_point(X0)
    R0 = r.lay_off_on_ray(d, Q0, X0, seg_p, lp, label="R")
    d.construct_segment(Q0, R0)
    d.construct_circle_by_radius(Q0, seg_r); d.construct_circle_by_radius(R0, seg_q)
    cq, cr = g.Circle(Q0, lr), g.Circle(R0, lq)
    p_pts = g.circle_circle_intersect(cq, cr)
    P0 = p_pts[0] if p_pts[0][1] < p_pts[1][1] else p_pts[1]
    P0_low = p_pts[1] if P0 == p_pts[0] else p_pts[0]
    cq_pt = g.pick_safe_click_on_circle(cq, [Q0, R0, P0, P0_low], bounds=BOUNDS)
    cr_pt = g.pick_safe_click_on_circle(cr, [Q0, R0, P0, P0_low], bounds=BOUNDS)
    d.construct_intersection(cq_pt, cr_pt)
    d.label_point(P0, "P"); d.select_objects(cq_pt, cr_pt, P0_low); d.hide_selected()
    r.draw_triangle(d, P0, Q0, R0, color="green", weight="medium")

    # Exterior angles at R0 (180 - R = 2C) and Q0 (180 - Q = 2B): extend Q0-R0 past R0 and R0-Q0 past Q0!
    R_ext = r.reflect_point_across_point(d, Q0, R0)
    Q_ext = r.reflect_point_across_point(d, R0, Q0)
    d.construct_segment(R0, R_ext); d.construct_segment(Q0, Q_ext)

    # Given circumcircle (O, A) -> central angle <AOB = 180 - R0, <AOC = 180 - Q0!
    O, A = (1040, 940), (1040, 680)  # R = 260
    d.add_point(O, "O"); d.add_point(A, "A")
    c_o = g.Circle(O, 260.0)
    d.construct_circle(O, A); d.style(color="black", pattern="solid", weight="thick")
    d.construct_segment(O, A); d.style(color="sky", pattern="dashed", weight="thin")

    # Copy exterior angle <(P0 - R0 - R_ext) (= 2C) onto O->A going CCW (left -> B)!
    ray_ob = r.copy_angle_to_ray(d, R0, P0, R_ext, O, A, same_orientation=False, ray_dst_exists=True)
    ux, uy = ray_ob.direction()
    B = (O[0] + ux * 260.0, O[1] + uy * 260.0)
    d.construct_intersection((O[0] + ux * 330.0, O[1] + uy * 330.0),
                             g.pick_safe_click_on_circle(c_o, [O, A, B], bounds=BOUNDS), "B")

    # Copy exterior angle <(P0 - Q0 - Q_ext) (= 2B) onto O->A going CW (right -> C)!
    ray_oc = r.copy_angle_to_ray(d, Q0, P0, Q_ext, O, A, same_orientation=False, ray_dst_exists=True)
    vx, vy = ray_oc.direction()
    C = (O[0] + vx * 260.0, O[1] + vy * 260.0)
    d.construct_intersection((O[0] + vx * 330.0, O[1] + vy * 330.0),
                             g.pick_safe_click_on_circle(c_o, [O, A, B, C], bounds=BOUNDS), "C")

    r.draw_triangle(d, A, B, C, color="blue", weight="thick")
    d.construct_segment(O, B); d.style(color="red", pattern="dashed", weight="medium")
    d.construct_segment(O, C); d.style(color="red", pattern="dashed", weight="medium")
    d.construct_segment(O, A); d.style(color="red", pattern="dashed", weight="medium")
    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch02_supp_ex03.png")
    d.drag_vertex(p2, [(490, 195), (425, 195), (460, 195)], step_dur=0.55)
    d.finish_problem("sketches/ch02/supp_ex03_inscribe_tri_area_ratios.gsp")


# Ch. II Supp. 4: Locate D on AB, E on AC of tri ABC so AD : DE : EC = p : q : r!
# (Homothecy from A: AD0=p on AB, D0 K0=r || AC, C0 = circle(K0, q) n AC -> scale C0 -> C!)
def build_supp04(d: GSPDriver) -> None:
    d.begin_problem("videos/ch02_supp_ex04_sides_AD_DE_EC_ratio.mp4")
    p1, p2, seg_p, lp = r.add_given_segment(d, (220, 195), (400, 195))  # p = 180
    q1, q2, seg_q, lq = r.add_given_segment(d, (220, 255), (430, 255))  # q = 210
    r1, r2, seg_r, lr = r.add_given_segment(d, (220, 315), (380, 315))  # r = 160

    A, B, C = (700, 1020), (1120, 480), (1440, 1020)
    d.add_point(A, "A"); d.add_point(B, "B"); d.add_point(C, "C")
    r.draw_triangle(d, A, B, C, color="black", weight="thick")

    # Lay off AD0 = p along existing seg(A, B), D0 K0 = r parallel to AC via circle(D0, seg_r) n par(D0, AC)!
    D0 = r.lay_off_on_ray(d, A, B, seg_p, lp, label="D0", hide_ray=False, hide_dir_pt=False, ray_already_exists=True)
    d.construct_parallel(D0, g.lerp(A, C, 0.5)); d.style(color="sky", pattern="dashed", weight="thin")
    d.construct_circle_by_radius(D0, seg_r); c_dr = g.Circle(D0, lr)
    K0 = (D0[0] + lr, D0[1]); K0_l = (D0[0] - lr, D0[1])
    cdr_pt = g.pick_safe_click_on_circle(c_dr, [A, B, C, D0, K0, K0_l], bounds=BOUNDS)
    d.construct_intersection(cdr_pt, (D0[0] + lr * 0.55, D0[1]))
    d.label_point(K0, "K0"); d.select_objects(cdr_pt, K0_l); d.hide_selected()
    d.construct_circle_by_radius(K0, seg_q); d.style(color="green", pattern="dashed", weight="medium")
    c_k0 = g.Circle(K0, lq)
    c0_pts = g.line_circle_intersect(g.Line(A, C), c_k0)
    C0 = c0_pts[0] if c0_pts[0][0] > c0_pts[1][0] else c0_pts[1]
    C0_other = c0_pts[1] if C0 == c0_pts[0] else c0_pts[0]
    avoid = [A, B, C, D0, K0, C0, C0_other]
    d.construct_intersection(g.pick_safe_click_on_circle(c_k0, avoid, bounds=BOUNDS), g.lerp(A, C, 0.85))
    d.label_point(C0, "C0"); d.select_objects(C0_other); d.hide_selected()

    # Homothecy from A taking C0 -> C: ray A->K0 meets parallel through C to C0 K0 at K -> par to AC gives D -> par to CK gives E!
    d.construct_segment(C0, K0); d.style(color="sky", pattern="dashed", weight="thin")
    d.construct_ray(A, K0); d.style(color="green", pattern="dashed", weight="medium")
    d.construct_parallel(C, g.midpoint(C0, K0)); d.style(color="sky", pattern="dashed", weight="thin")
    K = g.line_line_intersect(g.Line(A, K0), g.parallel_line(C, g.Line(C0, K0)))
    d.construct_intersection(g.midpoint(K0, K), g.midpoint(C, K), "K")

    d.construct_parallel(K, g.lerp(A, C, 0.25)); d.style(color="sky", pattern="dashed", weight="thin")
    D = g.line_line_intersect(g.parallel_line(K, g.Line(A, C)), g.Line(A, B))
    d.construct_intersection(g.midpoint(K, D), g.lerp(A, B, 0.8), "D")

    d.construct_parallel(D, g.midpoint(C, K)); d.style(color="sky", pattern="dashed", weight="thin")
    E = g.line_line_intersect(g.parallel_line(D, g.Line(C, K)), g.Line(A, C))
    d.construct_intersection(g.midpoint(D, E), g.lerp(A, C, 0.7), "E")

    d.construct_segment(A, D); d.style(color="red", pattern="solid", weight="thick")
    d.construct_segment(D, E); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_segment(E, C); d.style(color="red", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch02_supp_ex04.png")
    d.drag_vertex(q2, [(465, 255), (395, 255), (430, 255)], step_dur=0.55)
    d.finish_problem("sketches/ch02/supp_ex04_sides_AD_DE_EC_ratio.gsp")


def main() -> None:
    which = sys.argv[1:] or [
        "s50_02", "s50_03", "s50_04", "s50_05", "s50_06", "s50_07", "s50_08", "s50_09", "s50_10", "s50_11",
        "s53_01", "s53_02", "s53_03", "s53_04", "s53_05", "s53_06", "s53_07", "s53_08",
        "supp01", "supp03", "supp04",
    ]
    host, port, pw = discover_vnc_endpoint()
    vnc = VNCClient(host, port, pw)
    vnc.connect()
    d = GSPDriver(vnc, speed=1.20)
    jobs = {
        "s50_02": build_s50_02, "s50_03": build_s50_03, "s50_04": build_s50_04, "s50_05": build_s50_05,
        "s50_06": build_s50_06, "s50_07": build_s50_07, "s50_08": build_s50_08, "s50_09": build_s50_09,
        "s50_10": build_s50_10, "s50_11": build_s50_11,
        "s53_01": build_s53_01, "s53_02": build_s53_02, "s53_03": build_s53_03, "s53_04": build_s53_04,
        "s53_05": build_s53_05, "s53_06": build_s53_06, "s53_07": build_s53_07, "s53_08": build_s53_08,
        "supp01": build_supp01, "supp03": build_supp03, "supp04": build_supp04,
    }
    for key in which:
        print(f"=== Running {key} ===", flush=True)
        jobs[key](d)
    vnc.close()
    print("CH2 SEC 50, 53 & SUPP COMPLETE!", flush=True)


if __name__ == "__main__":
    main()

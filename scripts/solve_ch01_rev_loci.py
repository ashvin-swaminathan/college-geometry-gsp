"""
Chapter I, Review Exercises — Loci 60-67 (pp. 32-33; #59 Olympiad locus already done!)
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


# Rev. 60: Locus of P at which two given circles (O1, r1), (O2, r2) subtend equal angles!
# (Apollonian circle {P : PO1/PO2 = r1/r2}!)
def build_r60(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_rev_ex60_locus_equal_subtended_angles.mp4")
    O1, R1 = (680, 820), (800, 820)    # r1 = 120
    O2, R2 = (1140, 820), (1380, 820)  # r2 = 240 (ratio 1:2, O1 O2 = 460 -> C_int=833, D_ext=220 -> center (527,820), R=307)
    # Shift right slightly so D_ext >= 300: O1=(820, 820), O2=(1240, 820), r1=110, r2=220 (O1O2=420 -> C=960, D=400 -> O=(680,820), R=280!)
    O1, R1 = (820, 820), (930, 820)
    O2, R2 = (1240, 820), (1460, 820)
    d.add_point(O1, "O1"); d.add_point(R1); d.add_point(O2, "O2"); d.add_point(R2)
    d.construct_circle(O1, R1); d.style(color="black", pattern="solid", weight="thick")
    d.construct_circle(O2, R2); d.style(color="black", pattern="solid", weight="thick")
    d.construct_segment(O1, R1); d.construct_segment(O2, R2)

    _, apoll = r.construct_apollonian_circle(d, O1, O2, g.midpoint(O1, R1), 110.0, g.midpoint(O2, R2), 220.0, color="blue")
    P = apoll.point_at_angle(-65)
    d.add_point(P, "P")  # snaps onto Apollonian locus circle!
    d.invoke_tool("Tangents (Pt to Circle)", O1, R1, P)
    d.invoke_tool("Tangents (Pt to Circle)", O2, R2, P)

    d.deselect(); d.pause(0.25)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch01_rev_ex60.png")
    d.drag_vertex(P, [apoll.point_at_angle(-125), apoll.point_at_angle(125), apoll.point_at_angle(-65)], step_dur=0.65)
    d.finish_problem("sketches/ch01/rev_ex60_locus_equal_subtended_angles.gsp")


# Rev. 61: A, B collinear with O of circle (O, R), variable diameter PQ -> locus of S = (APO) n (BQO) is a circle!
def build_r61(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_rev_ex61_locus_two_circles_diameter.mp4")
    O, Rpt = (980, 800), (1180, 800)  # R = 200
    A, B = (640, 800), (1260, 800)    # collinear with O!
    d.add_point(O, "O"); d.add_point(Rpt); d.add_point(A, "A"); d.add_point(B, "B")
    c_o = g.Circle(O, 200.0)
    d.construct_circle(O, Rpt); d.style(color="black", pattern="solid", weight="thick")
    d.construct_line(A, B); d.style(color="sky", pattern="dashed", weight="thin")

    # Movable P on (O, R), antipode Q = reflect(P, O)
    P = c_o.point_at_angle(-55)
    d.add_point(P, "P")
    Q = r.reflect_point_across_point(d, P, O, label="Q")
    d.construct_segment(P, Q); d.style(color="sky", pattern="dashed", weight="thin")

    # Circumcircles (A, P, O) and (B, Q, O) via Circumcircle Custom Tool!
    d.invoke_tool("Circumcircle", A, P, O)
    d.invoke_tool("Circumcircle", B, Q, O)
    c1 = g.circumcircle(A, P, O)
    c2 = g.circumcircle(B, Q, O)
    s_pts = g.circle_circle_intersect(c1, c2)
    S = s_pts[0] if g.dist(s_pts[0], O) > g.dist(s_pts[1], O) else s_pts[1]
    avoid = [O, Rpt, A, B, P, Q, S]
    d.construct_intersection(g.pick_safe_click_on_circle(c1, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c2, avoid, bounds=BOUNDS), "S")
    d.style(color="red")
    d.display("trace")

    d.deselect(); d.pause(0.25)
    d.drag_vertex(P, [c_o.point_at_angle(-120), c_o.point_at_angle(-165), c_o.point_at_angle(145), c_o.point_at_angle(-55)], step_dur=0.7)
    d.deselect(); d.pause(0.25)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch01_rev_ex61.png")
    d.finish_problem("sketches/ch01/rev_ex61_locus_two_circles_diameter.gsp")


# Rev. 62: Variable A', B' on sides OA, OB with AA':BB' = 1:1 (const) and I = mid(A'B') -> locus of I is a straight line!
def build_r62(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_rev_ex62_locus_linear_ratio.mp4")
    O, X, Y = (480, 1040), (1540, 1040), (1320, 420)
    A = g.lerp(O, X, 0.30)  # fixed A on OX
    B = g.lerp(O, Y, 0.35)  # fixed B on OY
    d.add_point(O, "O"); d.add_point(X); d.add_point(Y)
    d.construct_ray(O, X); d.style(color="black", pattern="solid", weight="thick")
    d.construct_ray(O, Y); d.style(color="black", pattern="solid", weight="thick")
    d.add_point(A, "A"); d.add_point(B, "B")

    # Movable A' on OX -> lay off BB' = AA' along B->Y -> I = midpoint(A', B') traces a straight line!
    Ap = g.lerp(O, X, 0.52)
    d.add_point(Ap, "A'")
    d.construct_segment(A, Ap); la = g.dist(A, Ap)
    Bp = r.lay_off_on_ray(d, B, Y, g.midpoint(A, Ap), la, label="B'", hide_ray=True, hide_dir_pt=False, ray_already_exists=False)
    d.construct_segment(Ap, Bp); d.style(color="green", pattern="solid", weight="medium")
    I = g.midpoint(Ap, Bp)
    d.construct_midpoint(I, "I")
    d.style(color="red")
    d.display("trace")

    # Theoretical locus line passes through mid(A, B) parallel to direction (u_x + u_y)!
    d.construct_segment(A, B); d.style(color="sky", pattern="dashed", weight="thin")
    M0 = g.midpoint(A, B); d.construct_midpoint(M0, "M0")
    d.construct_line(M0, I); d.style(color="blue", pattern="dashed", weight="medium")

    d.deselect(); d.pause(0.25)
    d.drag_vertex(Ap, [g.lerp(O, X, 0.38), g.lerp(O, X, 0.72), g.lerp(O, X, 0.52)], step_dur=0.7)
    d.deselect(); d.pause(0.25)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch01_rev_ex62.png")
    d.finish_problem("sketches/ch01/rev_ex62_locus_linear_ratio.gsp")


# Rev. 63: Variable circle through vertex O of fixed angle XOY meets sides in A, B ->
# locus of ends E1, E2 of diameter parallel to AB consists of two perpendicular straight lines through O!
def build_r63(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_rev_ex63_locus_parallel_diameter.mp4")
    O, X, Y = (620, 960), (1540, 960), (1280, 400)
    d.add_point(O, "O"); d.add_point(X); d.add_point(Y)
    d.construct_ray(O, X); d.style(color="black", pattern="solid", weight="thick")
    d.construct_ray(O, Y); d.style(color="black", pattern="solid", weight="thick")

    # Variable center C -> circle (C, O) meets OX at A and OY at B!
    C = (920, 740)
    d.add_point(C, "C")
    d.construct_circle(C, O); d.style(color="green", pattern="dashed", weight="medium")
    c_c = g.Circle(C, g.dist(C, O))
    a_pts = g.line_circle_intersect(g.Line(O, X), c_c)
    A = a_pts[0] if g.dist(a_pts[0], O) > g.dist(a_pts[1], O) else a_pts[1]
    b_pts = g.line_circle_intersect(g.Line(O, Y), c_c)
    B = b_pts[0] if g.dist(b_pts[0], O) > g.dist(b_pts[1], O) else b_pts[1]
    avoid = [O, X, Y, C, A, B]
    d.construct_intersection(g.pick_safe_click_on_circle(c_c, avoid, bounds=BOUNDS), g.lerp(O, X, 0.85), "A")
    d.construct_intersection(g.pick_safe_click_on_circle(c_c, avoid, bounds=BOUNDS), g.lerp(O, Y, 0.85), "B")
    d.construct_segment(A, B); d.style(color="sky", pattern="dashed", weight="thin")

    # Diameter through C parallel to AB meets (C, O) at E1, E2 -> both trace fixed perpendicular lines through O!
    d.construct_parallel(C, g.midpoint(A, B)); d.style(color="blue", pattern="solid", weight="medium")
    par_c = g.parallel_line(C, g.Line(A, B))
    E1, E2 = g.line_circle_intersect(par_c, c_c)
    avoid2 = avoid + [E1, E2]
    d.construct_intersection(g.pick_safe_click_on_line(par_c, avoid2, bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_c, avoid2, bounds=BOUNDS))
    d.label_point(E1, "E1"); d.style(color="red"); d.display("trace")
    d.label_point(E2, "E2"); d.style(color="red"); d.display("trace")

    d.deselect(); d.pause(0.25)
    d.drag_vertex(C, [(860, 780), (990, 700), (960, 800), (920, 740)], step_dur=0.65)
    d.deselect(); d.pause(0.25)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch01_rev_ex63.png")
    d.finish_problem("sketches/ch01/rev_ex63_locus_parallel_diameter.gsp")


# Rev. 64: Perp diameters AA', BB' of (O); secant BM meets AA' at N -> P = (tangent at M) n (perp to AA' at N)
# describes the tangent to (O) at B'!
def build_r64(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_rev_ex64_locus_tangent_perp_diameters.mp4")
    O, A = (980, 820), (1240, 820)  # R = 260
    d.add_point(O, "O"); d.add_point(A, "A")
    c_o = g.Circle(O, 260.0)
    d.construct_circle(O, A); d.style(color="black", pattern="solid", weight="thick")
    d.construct_line(O, A); d.style(color="black", pattern="dashed", weight="thin")
    d.construct_perp(O, g.midpoint(O, A)); d.style(color="black", pattern="dashed", weight="thin")

    B = (O[0], O[1] - 260.0); Bp = (O[0], O[1] + 260.0)
    d.construct_intersection((O[0], B[1] - 110), g.pick_safe_click_on_circle(c_o, [O, A, B, Bp], bounds=BOUNDS))
    d.label_point(B, "B"); d.label_point(Bp, "B'")

    # Theoretical locus: tangent to (O) at B' (horizontal line through B'!)
    d.construct_parallel(Bp, g.midpoint(O, A)); d.style(color="blue", pattern="dashed", weight="medium")

    # Movable M on (O) -> line BM meets AA' at N -> P = (tangent at M) n (perp to AA' at N)!
    M = c_o.point_at_angle(32)
    d.add_point(M, "M")
    d.construct_line(B, M); d.style(color="sky", pattern="dashed", weight="thin")
    l_bm = g.Line(B, M)
    N = g.line_line_intersect(l_bm, g.Line(O, A))
    avoid = [O, A, B, Bp, M, N]
    d.construct_intersection(g.pick_safe_click_on_line(l_bm, avoid, bounds=BOUNDS), (1600, O[1]), "N")

    d.construct_segment(O, M); d.style(color="sky", pattern="dashed", weight="thin")
    d.construct_perp(M, g.midpoint(O, M)); d.style(color="green", pattern="solid", weight="medium")
    d.construct_perp(N, (1600, O[1])); d.style(color="green", pattern="solid", weight="medium")
    tan_m = g.perp_line(M, g.Line(O, M))
    perp_n = g.perp_line(N, g.Line(O, A))
    P = g.line_line_intersect(tan_m, perp_n)
    d.construct_intersection(g.pick_safe_click_on_line(tan_m, avoid + [P], bounds=BOUNDS),
                             g.pick_safe_click_on_line(perp_n, avoid + [P], bounds=BOUNDS), "P")
    d.style(color="red"); d.display("trace")

    d.deselect(); d.pause(0.25)
    d.drag_vertex(M, [c_o.point_at_angle(65), c_o.point_at_angle(135), c_o.point_at_angle(32)], step_dur=0.7)
    d.deselect(); d.pause(0.25)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch01_rev_ex64.png")
    d.finish_problem("sketches/ch01/rev_ex64_locus_tangent_perp_diameters.gsp")


# Rev. 65: Variable circle (C) through O and fixed A on (O, R) meets (O) at D ->
# M = intersection of tangents to (C) at O, D traces straight line x = -R/2 AND MC touches fixed (O, R/2)!
def build_r65(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_rev_ex65_locus_tangents_concentric.mp4")
    O, A = (980, 820), (1260, 820)  # R = 280
    d.add_point(O, "O"); d.add_point(A, "A")
    c_o = g.Circle(O, 280.0)
    d.construct_circle(O, A); d.style(color="black", pattern="solid", weight="thick")
    d.construct_segment(O, A)
    Ma = g.midpoint(O, A); d.construct_midpoint(Ma)
    # Concentric circle (O, R/2) touched by MC!
    d.construct_circle(O, Ma); d.style(color="purple", pattern="dashed", weight="medium")

    # Line of centers C = Perp Bisector(O, A); theoretical locus of M = reflection of PB(O, A) across O!
    d.invoke_tool("Perp Bisector", O, A)
    pb_oa = g.perp_bisector(O, A)
    Ma_ref = r.reflect_point_across_point(d, Ma, O)
    d.construct_parallel(Ma_ref, (Ma[0], Ma[1] - 200)); d.style(color="blue", pattern="dashed", weight="medium")

    # Movable center C on PB(O, A) -> circle (C, O) meets (O, A) at D!
    C = (Ma[0], Ma[1] - 180.0)
    d.add_point(C, "C")  # snaps onto PB(O, A)!
    d.construct_circle(C, O); d.style(color="green", pattern="dashed", weight="medium")
    c_c = g.Circle(C, g.dist(C, O))
    d_pts = g.circle_circle_intersect(c_o, c_c)
    D = d_pts[0] if g.dist(d_pts[0], A) > g.dist(d_pts[1], A) else d_pts[1]
    avoid = [O, A, Ma, Ma_ref, C, D]
    d.construct_intersection(g.pick_safe_click_on_circle(c_o, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_c, avoid, bounds=BOUNDS), "D")

    # Tangents to (C, O) at O and D meet at M!
    d.construct_segment(C, O); d.construct_segment(C, D)
    d.construct_perp(O, g.midpoint(C, O)); d.style(color="sky", pattern="dashed", weight="thin")
    d.construct_perp(D, g.midpoint(C, D)); d.style(color="sky", pattern="dashed", weight="thin")
    t1, t2 = g.perp_line(O, g.Line(C, O)), g.perp_line(D, g.Line(C, D))
    M = g.line_line_intersect(t1, t2)
    avoid2 = avoid + [M]
    d.construct_intersection(g.pick_safe_click_on_line(t1, avoid2, bounds=BOUNDS),
                             g.pick_safe_click_on_line(t2, avoid2, bounds=BOUNDS), "M")
    d.style(color="red"); d.display("trace")
    d.construct_line(M, C); d.style(color="purple", pattern="solid", weight="medium")

    d.deselect(); d.pause(0.25)
    d.drag_vertex(C, [(Ma[0], Ma[1] - 260.0), (Ma[0], Ma[1] - 110.0), (Ma[0], Ma[1] - 180.0)], step_dur=0.7)
    d.deselect(); d.pause(0.25)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch01_rev_ex65.png")
    d.finish_problem("sketches/ch01/rev_ex65_locus_tangents_concentric.gsp")


# Rev. 66: Variable circle touches sides OB, OD of fixed angle at B, D; E = contact of 2nd tangent from fixed A on OB ->
# line DE passes through the fixed foot P of A on the angle bisector of <BOD!
def build_r66(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_rev_ex66_chord_DE_fixed_point.mp4")
    O, X, Y = (480, 1020), (1560, 1020), (1280, 420)
    A = (880, 1020)
    d.add_point(O, "O"); d.add_point(X); d.add_point(Y); d.add_point(A, "A")
    d.construct_ray(O, X); d.style(color="black", pattern="solid", weight="thick")
    d.construct_ray(O, Y); d.style(color="black", pattern="solid", weight="thick")

    # Angle bisector of <XOY and fixed point P = foot of A on bisector!
    d.construct_angle_bisector(X, O, Y); d.style(color="sky", pattern="dashed", weight="thin")
    bis = g.angle_bisector(X, O, Y)
    d.construct_perp(A, g.pick_safe_click_on_line(bis, [O, X, Y, A], bounds=BOUNDS))
    P = g.foot_of_perp(A, bis)
    d.construct_intersection(g.midpoint(A, P), g.pick_safe_click_on_line(bis, [O, X, Y, A, P], bounds=BOUNDS), "P")
    d.style(color="red")

    # Variable B on OX -> perp to OX meets bisector at center I -> circle (I, B) touches OX at B, OY at D!
    B = (1160, 1020)
    d.add_point(B, "B")
    d.construct_perp(B, (1420, 1020)); d.style(color="sky", pattern="dashed", weight="thin")
    I = g.line_line_intersect(g.perp_line(B, g.Line(O, X)), bis)
    d.construct_intersection(g.midpoint(B, I), g.pick_safe_click_on_line(bis, [O, X, Y, A, P, B, I], bounds=BOUNDS), "I")
    d.construct_circle(I, B); d.style(color="green", pattern="dashed", weight="medium")
    c_i = g.Circle(I, g.dist(I, B))

    # Tangency point D = foot of I on OY
    d.construct_perp(I, g.lerp(O, Y, 0.3)); d.style(color="sky", pattern="dashed", weight="thin")
    D = g.foot_of_perp(I, g.Line(O, Y))
    d.construct_intersection(g.midpoint(I, D), g.lerp(O, Y, 0.25), "D")

    # Second tangent from A to (I, B) -> tangency point E = reflection of B across AI!
    d.construct_line(A, I); d.style(color="sky", pattern="dashed", weight="thin")
    d.select_objects(g.midpoint(A, I)); d.transform("mark_mirror")
    d.select_objects(B); d.transform("reflect")
    d.show_labels(); d.rename_selected_label("E")
    ts = g.tangent_points_from_point(A, c_i)
    E = ts[0] if g.dist(ts[0], B) > g.dist(ts[1], B) else ts[1]

    # Line DE glides right through fixed red point P as B slides along OX!
    d.construct_line(D, E); d.style(color="blue", pattern="solid", weight="thick")
    d.display("trace")

    d.deselect(); d.pause(0.25)
    d.drag_vertex(B, [(1060, 1020), (1240, 1020), (1160, 1020)], step_dur=0.7)
    d.deselect(); d.pause(0.25)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch01_rev_ex66.png")
    d.finish_problem("sketches/ch01/rev_ex66_chord_DE_fixed_point.gsp")


# Rev. 67: Variable line PAB through fixed P meets sides OA, OB at A, B;
# A' = mid(O, A) (k1=1/2), B' = reflect(O, B) (k2=2? No, take B' = mid(O, B) or 1/2 -> k1=1/2, k2=1/4 -> line A'B' passes through fixed P'!)
def build_r67(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_rev_ex67_scaled_secant_fixed_point.mp4")
    O, X, Y = (480, 1040), (1560, 1040), (1280, 420)
    P = (940, 820)
    d.add_point(O, "O"); d.add_point(X); d.add_point(Y); d.add_point(P, "P")
    d.construct_ray(O, X); d.style(color="black", pattern="solid", weight="thick")
    d.construct_ray(O, Y); d.style(color="black", pattern="solid", weight="thick")

    # Movable A on OX -> line PA meets OY at B!
    A = (1280, 1040)
    d.add_point(A, "A")
    d.construct_line(P, A); d.style(color="green", pattern="dashed", weight="medium")
    l_pa = g.Line(P, A)
    B = g.line_line_intersect(l_pa, g.Line(O, Y))
    d.construct_intersection(g.midpoint(P, B), g.lerp(O, Y, 0.25), "B")

    # Scale OA by k1 = 1/2 (A' = mid(O, A)) and OB by k2 = 3/4 (B1 = mid(O, B), B' = mid(B1, B))!
    d.construct_segment(O, A); Ap = g.midpoint(O, A); d.construct_midpoint(Ap, "A'")
    d.construct_segment(O, B); B1 = g.midpoint(O, B); d.construct_midpoint(B1)
    d.construct_segment(B1, B); Bp = g.midpoint(B1, B); d.construct_midpoint(Bp, "B'")

    # Fixed point P' = (k1 * u, k2 * v) constructed directly via parallels through P!
    d.construct_parallel(P, g.lerp(O, Y, 0.2)); d.construct_parallel(P, g.lerp(O, X, 0.2))
    Pu = g.line_line_intersect(g.parallel_line(P, g.Line(O, Y)), g.Line(O, X))
    Pv = g.line_line_intersect(g.parallel_line(P, g.Line(O, X)), g.Line(O, Y))
    d.construct_intersection(g.midpoint(P, Pu), (620, 1040))
    d.construct_intersection(g.midpoint(P, Pv), g.lerp(O, Y, 0.15))
    d.construct_segment(O, Pu); Pu1 = g.midpoint(O, Pu); d.construct_midpoint(Pu1)
    d.construct_segment(O, Pv); Pv1 = g.midpoint(O, Pv); d.construct_midpoint(Pv1)
    d.construct_segment(Pv1, Pv); Pv2 = g.midpoint(Pv1, Pv); d.construct_midpoint(Pv2)
    d.construct_parallel(Pu1, g.lerp(O, Y, 0.15)); d.construct_parallel(Pv2, (620, 1040))
    Pp = g.line_line_intersect(g.parallel_line(Pu1, g.Line(O, Y)), g.parallel_line(Pv2, g.Line(O, X)))
    d.construct_intersection(g.midpoint(Pu1, Pp), g.midpoint(Pv2, Pp), "P'")
    d.style(color="red")

    # Line A'B' pivots dead-center around fixed red point P' as A slides along OX!
    d.construct_line(Ap, Bp); d.style(color="blue", pattern="solid", weight="thick")
    d.display("trace")

    d.deselect(); d.pause(0.25)
    d.drag_vertex(A, [(1120, 1040), (1440, 1040), (1280, 1040)], step_dur=0.7)
    d.deselect(); d.pause(0.25)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch01_rev_ex67.png")
    d.finish_problem("sketches/ch01/rev_ex67_scaled_secant_fixed_point.gsp")


def main() -> None:
    which = sys.argv[1:] or ["r60", "r61", "r62", "r63", "r64", "r65", "r66", "r67"]
    host, port, pw = discover_vnc_endpoint()
    vnc = VNCClient(host, port, pw)
    vnc.connect()
    d = GSPDriver(vnc, speed=1.20)
    jobs = {
        "r60": build_r60, "r61": build_r61, "r62": build_r62, "r63": build_r63,
        "r64": build_r64, "r65": build_r65, "r66": build_r66, "r67": build_r67,
    }
    for key in which:
        print(f"=== Running {key} ===", flush=True)
        jobs[key](d)
    vnc.close()
    print("ALL REVIEW LOCI 60-67 COMPLETE!", flush=True)


if __name__ == "__main__":
    main()

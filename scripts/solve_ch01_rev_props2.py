"""
Chapter I, Review Exercises — Propositions 43, 45, 46, 48-58 (pp. 31-32; #44 & #47 already done!)
Interactive dynamic theorem verification sketches in Geometer's Sketchpad 5.11.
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


# Rev. 43: Q, R projections of M (on int bisector AM) upon AC, AB -> perp MP to BC meets QR on median AA'!
def build_r43(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_rev_ex43_prop_bisector_projections_median.mp4")
    A, B, C = (880, 440), (620, 1080), (1400, 1080)
    d.add_point(A, "A"); d.add_point(B, "B"); d.add_point(C, "C")
    r.draw_triangle(d, A, B, C, color="black", weight="thick")

    # Median AA' (blue dashed)
    Ap = g.midpoint(B, C); d.construct_midpoint(Ap, "A'")
    d.construct_segment(A, Ap); d.style(color="blue", pattern="dashed", weight="medium")

    # Internal angle bisector of <A, movable M on it
    d.construct_angle_bisector(B, A, C); d.style(color="sky", pattern="dashed", weight="thin")
    bis = g.angle_bisector(B, A, C)
    bx, by = bis.direction()
    M = (A[0] + bx * 320.0, A[1] + by * 320.0)
    d.add_point(M, "M")  # snaps onto bisector!

    # Projections Q on AC, R on AB, and perp MP to BC!
    d.construct_perp(M, g.lerp(A, C, 0.25)); d.style(color="sky", pattern="dashed", weight="thin")
    d.construct_perp(M, g.lerp(A, B, 0.25)); d.style(color="sky", pattern="dashed", weight="thin")
    d.construct_perp(M, g.lerp(B, C, 0.25)); d.style(color="green", pattern="dashed", weight="medium")
    Q = g.foot_of_perp(M, g.Line(A, C))
    R = g.foot_of_perp(M, g.Line(A, B))
    d.construct_intersection(g.midpoint(M, Q), g.lerp(A, C, 0.75), "Q")
    d.construct_intersection(g.midpoint(M, R), g.lerp(A, B, 0.75), "R")

    d.construct_line(Q, R); d.style(color="green", pattern="solid", weight="medium")
    l_qr = g.Line(Q, R)
    p_bc = g.perp_line(M, g.Line(B, C))
    N = g.line_line_intersect(l_qr, p_bc)
    avoid = [A, B, C, Ap, M, Q, R, N]
    d.construct_intersection(g.pick_safe_click_on_line(l_qr, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_line(p_bc, avoid, bounds=BOUNDS), "N")
    d.style(color="red")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch01_rev_ex43.png")
    d.drag_vertex(M, [(A[0] + bx * 220.0, A[1] + by * 220.0), (A[0] + bx * 430.0, A[1] + by * 430.0), M], step_dur=0.6)
    d.finish_problem("sketches/ch01/rev_ex43_prop_bisector_projections_median.gsp")


# Rev. 45: Chords AB, CD with <ANC = <BND (N = mid CD) -> <CMA = <DMB (M = mid AB)!
def build_r45(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_rev_ex45_prop_symmetric_chords.mp4")
    O, Rpt = (980, 820), (1280, 820)  # R = 300
    d.add_point(O, "O"); d.add_point(Rpt)
    c_o = g.Circle(O, 300.0)
    d.construct_circle(O, Rpt); d.style(color="black", pattern="solid", weight="thick")

    # Horizontal chord CD (midpoint N on vertical line through O)
    C = c_o.point_at_angle(152)
    D = c_o.point_at_angle(28)
    d.add_point(C, "C"); d.add_point(D, "D")
    d.construct_segment(C, D); d.style(color="black", pattern="solid", weight="medium")
    N = g.midpoint(C, D); d.construct_midpoint(N, "N")
    d.construct_line(O, N); d.style(color="sky", pattern="dashed", weight="thin")

    # Pick A on (O), reflect A across ON -> B on (O) so <ANC = <BND (symmetric across ON)!
    A = c_o.point_at_angle(-125)
    d.add_point(A, "A")
    d.construct_line(N, A); d.style(color="green", pattern="dashed", weight="medium")
    d.select_objects(g.midpoint(O, N)); d.transform("mark_mirror")
    d.select_objects(A); d.transform("reflect")
    B = (2 * O[0] - A[0], A[1])
    d.show_labels(); d.rename_selected_label("B")
    d.construct_line(N, B); d.style(color="green", pattern="dashed", weight="medium")

    # Chord AB and its midpoint M -> MC, MD make equal angles with AB!
    d.construct_segment(A, B); d.style(color="blue", pattern="solid", weight="thick")
    M = g.midpoint(A, B); d.construct_midpoint(M, "M")
    d.construct_segment(M, C); d.style(color="red", pattern="solid", weight="medium")
    d.construct_segment(M, D); d.style(color="red", pattern="solid", weight="medium")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch01_rev_ex45.png")
    d.drag_vertex(A, [c_o.point_at_angle(-102), c_o.point_at_angle(-148), c_o.point_at_angle(-125)], step_dur=0.6)
    d.finish_problem("sketches/ch01/rev_ex45_prop_symmetric_chords.gsp")


# Rev. 46: Three mutually tangent circles (A), (B), (C) touching at D, E, F; DE, DF meet (A) at G, H -> GH passes through A & GH || BC!
def build_r46(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_rev_ex46_prop_three_tangent_circles.mp4")
    A, B, C = (940, 560), (700, 960), (1240, 980)
    d.add_point(A, "A"); d.add_point(B, "B"); d.add_point(C, "C")
    r.draw_triangle(d, A, B, C, color="sky", weight="thin")

    # Use Incircle(A, B, C) to obtain exact incenter I -> feet D, E, F on BC, CA, AB give 3 mutually tangent circles!
    d.invoke_tool("Incircle", A, B, C)
    inc = g.incircle(A, B, C)
    I = inc.center
    d.construct_perp(I, g.lerp(B, C, 0.25))
    d.construct_perp(I, g.lerp(C, A, 0.25))
    d.construct_perp(I, g.lerp(A, B, 0.25))
    D = g.foot_of_perp(I, g.Line(B, C))
    E = g.foot_of_perp(I, g.Line(C, A))
    F = g.foot_of_perp(I, g.Line(A, B))
    d.construct_intersection(g.midpoint(I, D), g.lerp(B, C, 0.75), "D")
    d.construct_intersection(g.midpoint(I, E), g.lerp(C, A, 0.75), "E")
    d.construct_intersection(g.midpoint(I, F), g.lerp(A, B, 0.75), "F")
    # Hide perp lines and incircle
    d.select_objects(g.midpoint(I, D), g.midpoint(I, E), g.midpoint(I, F),
                     g.pick_safe_click_on_circle(inc, [A, B, C, I, D, E, F], bounds=BOUNDS), I)
    d.hide_selected()

    # Three mutually tangent circles (A, E), (B, F), (C, D)!
    d.construct_circle(A, E); d.style(color="black", pattern="solid", weight="thick")
    d.construct_circle(B, F); d.style(color="black", pattern="solid", weight="thick")
    d.construct_circle(C, D); d.style(color="black", pattern="solid", weight="thick")
    c_a = g.Circle(A, g.dist(A, E))

    # Lines DE and DF meet circle (A) again at G and H -> GH passes through A and GH || BC!
    d.construct_line(D, E); d.style(color="green", pattern="dashed", weight="medium")
    d.construct_line(D, F); d.style(color="green", pattern="dashed", weight="medium")
    l_de, l_df = g.Line(D, E), g.Line(D, F)
    g_pts = g.line_circle_intersect(l_de, c_a)
    G = g_pts[0] if g.dist(g_pts[0], E) > g.dist(g_pts[1], E) else g_pts[1]
    h_pts = g.line_circle_intersect(l_df, c_a)
    H = h_pts[0] if g.dist(h_pts[0], F) > g.dist(h_pts[1], F) else h_pts[1]
    avoid = [A, B, C, D, E, F, G, H]
    d.construct_intersection(g.pick_safe_click_on_line(l_de, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_a, avoid, bounds=BOUNDS), "G")
    d.construct_intersection(g.pick_safe_click_on_line(l_df, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_a, avoid, bounds=BOUNDS), "H")

    d.construct_line(G, H); d.style(color="red", pattern="solid", weight="thick")
    d.construct_line(B, C); d.style(color="blue", pattern="dashed", weight="medium")
    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch01_rev_ex46.png")
    d.drag_vertex(A, [(1000, 580), (880, 540), (940, 560)], step_dur=0.55)
    d.finish_problem("sketches/ch01/rev_ex46_prop_three_tangent_circles.gsp")


# Rev. 48: Parallel tangents MNP, M'N'P' to circle (O) with perps from A, B satisfy MP:PN = M'P':P'N'!
def build_r48(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_rev_ex48_prop_parallel_tangents_ratio.mp4")
    O, P = (980, 820), (980, 620)  # R = 200
    A, B = (660, 760), (1320, 920)
    d.add_point(O, "O"); d.add_point(P, "P"); d.add_point(A, "A"); d.add_point(B, "B")
    d.construct_circle(O, P); d.style(color="black", pattern="solid", weight="thick")
    Pp = r.reflect_point_across_point(d, P, O, label="P'")
    d.construct_segment(P, Pp); d.style(color="sky", pattern="dashed", weight="thin")

    # Parallel tangents at P and P'
    d.construct_perp(P, g.midpoint(O, P)); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_perp(Pp, g.midpoint(O, Pp)); d.style(color="blue", pattern="solid", weight="thick")
    t1, t2 = g.Line(P, (1400, P[1])), g.Line(Pp, (1400, Pp[1]))

    # Drop perps from A, B onto both tangents -> M, N on t1 and M', N' on t2!
    d.construct_perp(A, (800, P[1])); d.style(color="green", pattern="dashed", weight="medium")
    d.construct_perp(B, (1180, P[1])); d.style(color="green", pattern="dashed", weight="medium")
    M, Mp = (A[0], P[1]), (A[0], Pp[1])
    N, Np = (B[0], P[1]), (B[0], Pp[1])
    d.construct_intersection((A[0], 700), (800, P[1]), "M")
    d.construct_intersection((A[0], 900), (800, Pp[1]), "M'")
    d.construct_intersection((B[0], 760), (1180, P[1]), "N")
    d.construct_intersection((B[0], 960), (1180, Pp[1]), "N'")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch01_rev_ex48.png")
    d.drag_vertex(P, [(1080, 646), (880, 646), (980, 620)], step_dur=0.55)
    d.finish_problem("sketches/ch01/rev_ex48_prop_parallel_tangents_ratio.gsp")


# Rev. 49: Tri ABC in (O), diameter DE bisecting BC at G, EK perp AB, AH perp DE -> EK is tangent to circle (GHK)!
def build_r49(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_rev_ex49_prop_diameter_tangent_GHK.mp4")
    O, Rpt = (980, 820), (1260, 820)  # R = 280
    d.add_point(O, "O"); d.add_point(Rpt)
    c_o = g.Circle(O, 280.0)
    d.construct_circle(O, Rpt); d.style(color="black", pattern="solid", weight="thick")

    A, B, C = c_o.point_at_angle(-122), c_o.point_at_angle(152), c_o.point_at_angle(28)
    d.add_point(A, "A"); d.add_point(B, "B"); d.add_point(C, "C")
    r.draw_triangle(d, A, B, C, color="black", weight="thick")

    # Diameter DE perpendicular to BC (bisects BC at G)
    G = g.midpoint(B, C); d.construct_midpoint(G, "G")
    d.construct_line(O, G); d.style(color="sky", pattern="dashed", weight="thin")
    l_og = g.Line(O, G)
    d_pts = g.line_circle_intersect(l_og, c_o)
    D = d_pts[0] if d_pts[0][1] < d_pts[1][1] else d_pts[1]
    E = d_pts[1] if D == d_pts[0] else d_pts[0]
    avoid = [O, Rpt, A, B, C, G, D, E]
    d.construct_intersection(g.pick_safe_click_on_line(l_og, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_o, avoid, bounds=BOUNDS))
    d.label_point(D, "D"); d.label_point(E, "E")

    # EK perp AB (foot K) and AH perp DE (foot H)
    d.construct_perp(E, g.lerp(A, B, 0.25)); d.style(color="red", pattern="solid", weight="thick")
    d.construct_perp(A, g.midpoint(O, D)); d.style(color="sky", pattern="dashed", weight="thin")
    K = g.foot_of_perp(E, g.Line(A, B))
    H = g.foot_of_perp(A, l_og)
    d.construct_intersection(g.midpoint(E, K), g.lerp(A, B, 0.75), "K")
    d.construct_intersection(g.midpoint(A, H), g.midpoint(O, D), "H")

    # Circle (G, H, K) via Circumcircle Custom Tool -> red line EK kisses (GHK) at K!
    d.invoke_tool("Circumcircle", G, H, K)
    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch01_rev_ex49.png")
    d.drag_vertex(A, [c_o.point_at_angle(-102), c_o.point_at_angle(-145), c_o.point_at_angle(-122)], step_dur=0.6)
    d.finish_problem("sketches/ch01/rev_ex49_prop_diameter_tangent_GHK.gsp")


# Rev. 50: Internal bisector AD == side AB -> projection E of C upon AD satisfies AE = (AB + AC) / 2!
def build_r50(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_rev_ex50_prop_bisector_equals_side.mp4")
    # Build dynamically: A=(640, 820), B=(940, 620), D=(980, 920) on circle (A, B) so AD == AB!
    A, B = (640, 820), (960, 640)  # c = dist(A, B) = 367.2
    d.add_point(A, "A"); d.add_point(B, "B")
    d.construct_circle(A, B); d.style(color="sky", pattern="dashed", weight="thin")
    c_a = g.Circle(A, g.dist(A, B))
    D = c_a.point_at_angle(12)  # bisector direction
    d.add_point(D, "D")
    d.construct_line(A, D); d.style(color="green", pattern="dashed", weight="medium")

    # Reflect B across line AD -> ray AC has AD as exact bisector of <BAC!
    d.select_objects(g.midpoint(A, D)); d.transform("mark_mirror")
    d.select_objects(B); d.transform("reflect")
    # Compute reflection of B across AD
    h_b = g.foot_of_perp(B, g.Line(A, D))
    B_ref = (2 * h_b[0] - B[0], 2 * h_b[1] - B[1])
    d.construct_ray(A, B_ref); d.style(color="sky", pattern="dashed", weight="thin")
    d.construct_line(B, D); d.style(color="sky", pattern="dashed", weight="thin")
    C = g.line_line_intersect(g.Line(B, D), g.Line(A, B_ref))
    d.construct_intersection(g.midpoint(D, C), g.midpoint(B_ref, C), "C")
    d.select_objects(B_ref); d.hide_selected()

    r.draw_triangle(d, A, B, C, color="black", weight="thick")
    d.construct_segment(A, D); d.style(color="red", pattern="solid", weight="thick")

    # Projection E of C onto line AD -> AE == (AB + AC)/2!
    d.construct_perp(C, g.midpoint(A, D)); d.style(color="blue", pattern="dashed", weight="medium")
    E = g.foot_of_perp(C, g.Line(A, D))
    d.construct_intersection(g.midpoint(C, E), g.midpoint(D, E), "E")
    d.construct_segment(A, E); d.style(color="blue", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch01_rev_ex50.png")
    d.drag_vertex(D, [c_a.point_at_angle(4), c_a.point_at_angle(20), c_a.point_at_angle(12)], step_dur=0.6)
    d.finish_problem("sketches/ch01/rev_ex50_prop_bisector_equals_side.gsp")


# Rev. 51: P on AB, Q on CD of parallelogram ABCD; lines to opp vertices meet at X, Y -> line XY passes through center O!
def build_r51(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_rev_ex51_prop_parallelogram_area_bisector.mp4")
    A, B, D = (640, 1020), (1240, 1020), (800, 600)
    d.add_point(A, "A"); d.add_point(B, "B"); d.add_point(D, "D")
    d.construct_segment(A, B); d.construct_segment(A, D)
    d.construct_parallel(D, g.midpoint(A, B)); d.construct_parallel(B, g.midpoint(A, D))
    C = (1400, 600)
    d.construct_intersection(g.midpoint(D, C), g.midpoint(B, C), "C")
    for u, v in [(A, B), (B, C), (C, D), (D, A)]:
        d.construct_segment(u, v); d.style(color="black", pattern="solid", weight="thick")

    # Center O = intersection of diagonals AC, BD
    d.construct_segment(A, C); d.style(color="sky", pattern="dashed", weight="thin")
    d.construct_segment(B, D); d.style(color="sky", pattern="dashed", weight="thin")
    O = g.midpoint(A, C)
    d.construct_intersection(g.lerp(A, C, 0.25), g.lerp(B, D, 0.25), "O")

    P = g.lerp(A, B, 0.36); Q = g.lerp(D, C, 0.68)
    d.add_point(P, "P"); d.add_point(Q, "Q")
    d.construct_segment(P, C); d.style(color="green", pattern="dashed", weight="medium")
    d.construct_segment(P, D); d.style(color="green", pattern="dashed", weight="medium")
    d.construct_segment(Q, A); d.style(color="green", pattern="dashed", weight="medium")
    d.construct_segment(Q, B); d.style(color="green", pattern="dashed", weight="medium")

    X = g.line_line_intersect(g.Line(P, C), g.Line(Q, B))
    Y = g.line_line_intersect(g.Line(P, D), g.Line(Q, A))
    d.construct_intersection(g.lerp(P, X, 0.4), g.lerp(Q, X, 0.4), "X")
    d.construct_intersection(g.lerp(P, Y, 0.4), g.lerp(Q, Y, 0.4), "Y")

    # Line XY passes dead-center through O -> bisects area of ABCD!
    d.construct_line(X, Y); d.style(color="red", pattern="solid", weight="thick")
    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch01_rev_ex51.png")
    d.drag_vertex(P, [g.lerp(A, B, 0.18), g.lerp(A, B, 0.72), g.lerp(A, B, 0.36)], step_dur=0.6)
    d.finish_problem("sketches/ch01/rev_ex51_prop_parallelogram_area_bisector.gsp")


# Rev. 52: B = mid(AC), circle (A, AB), tangent at T, perp CD from C to tangent -> <ABD = 3 <BDC!
def build_r52(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_rev_ex52_prop_triple_angle_tangent.mp4")
    A, B = (820, 820), (1080, 820)  # r = 260
    d.add_point(A, "A"); d.add_point(B, "B")
    c_a = g.Circle(A, 260.0)
    d.construct_circle(A, B); d.style(color="black", pattern="solid", weight="thick")
    C = r.reflect_point_across_point(d, A, B, label="C")
    d.construct_segment(A, C); d.style(color="black", pattern="solid", weight="medium")

    T = c_a.point_at_angle(-55)
    d.add_point(T, "T")
    d.construct_segment(A, T); d.style(color="sky", pattern="dashed", weight="thin")
    d.construct_perp(T, g.midpoint(A, T)); d.style(color="green", pattern="solid", weight="medium")
    tan_t = g.perp_line(T, g.Line(A, T))

    d.construct_perp(C, g.pick_safe_click_on_line(tan_t, [A, B, C, T], bounds=BOUNDS)); d.style(color="sky", pattern="dashed", weight="thin")
    D = g.foot_of_perp(C, tan_t)
    d.construct_intersection(g.midpoint(C, D), g.midpoint(T, D), "D")
    d.construct_segment(C, D); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_segment(B, D); d.style(color="red", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch01_rev_ex52.png")
    d.drag_vertex(T, [c_a.point_at_angle(-32), c_a.point_at_angle(-82), c_a.point_at_angle(-55)], step_dur=0.6)
    d.finish_problem("sketches/ch01/rev_ex52_prop_triple_angle_tangent.gsp")


# Rev. 53: Right tri ABC (<A=90), alt AD -> dist(I1, I2) of sub-triangle incenters equals IA!
def build_r53(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_rev_ex53_prop_three_incenters_right_tri.mp4")
    B, C = (620, 1020), (1380, 1020)
    d.add_point(B, "B"); d.add_point(C, "C")
    d.construct_segment(B, C); d.style(color="black", pattern="solid", weight="thick")
    M = g.midpoint(B, C); d.construct_midpoint(M)
    d.construct_circle(M, B); d.style(color="sky", pattern="dashed", weight="thin")
    thales = g.Circle(M, 380.0)
    A = thales.point_at_angle(-124)
    d.add_point(A, "A")
    r.draw_triangle(d, A, B, C, color="black", weight="thick")

    d.construct_perp(A, g.lerp(B, C, 0.75)); d.style(color="sky", pattern="dashed", weight="thin")
    D = (A[0], B[1])
    d.construct_intersection(g.midpoint(A, D), g.lerp(B, C, 0.15), "D")
    d.construct_segment(A, D); d.style(color="black", pattern="dashed", weight="medium")

    # Invoke Incircle Custom Tool on ABC, ABD, ACD!
    d.invoke_tool("Incircle", A, B, C)
    d.invoke_tool("Incircle", A, B, D)
    d.invoke_tool("Incircle", A, D, C)
    I = g.incircle(A, B, C).center
    I1 = g.incircle(A, B, D).center
    I2 = g.incircle(A, D, C).center
    d.label_point(I, "I"); d.label_point(I1, "I1"); d.label_point(I2, "I2")

    # Equal segments I1 I2 (red) and A I (blue) + verification circle (I1, I2)!
    d.construct_segment(I1, I2); d.style(color="red", pattern="solid", weight="thick")
    d.construct_segment(A, I); d.style(color="blue", pattern="solid", weight="thick")
    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch01_rev_ex53.png")
    d.drag_vertex(A, [thales.point_at_angle(-102), thales.point_at_angle(-140), thales.point_at_angle(-124)], step_dur=0.6)
    d.finish_problem("sketches/ch01/rev_ex53_prop_three_incenters_right_tri.gsp")


# Rev. 54: Equilateral tri ABC, D on BC with BD = 1/3 BC, E on AB with EA = ED -> CE = EB + BD!
def build_r54(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_rev_ex54_prop_equilateral_third.mp4")
    B, C = (760, 960), (1200, 960)  # side = 440 -> y:[520..1400]
    d.add_point(B, "B"); d.add_point(C, "C")
    d.construct_circle(B, C); d.construct_circle(C, B)
    cb, cc = g.Circle(B, 440.0), g.Circle(C, 440.0)
    a_pts = g.circle_circle_intersect(cb, cc)
    A = a_pts[0] if a_pts[0][1] < a_pts[1][1] else a_pts[1]
    A_low = a_pts[1] if A == a_pts[0] else a_pts[0]
    avoid = [B, C, A, A_low]
    cb_pt = g.pick_safe_click_on_circle(cb, avoid, bounds=BOUNDS)
    cc_pt = g.pick_safe_click_on_circle(cc, avoid, bounds=BOUNDS)
    d.construct_intersection(cb_pt, cc_pt)
    d.label_point(A, "A"); d.select_objects(cb_pt, cc_pt, A_low); d.hide_selected()
    r.draw_triangle(d, A, B, C, color="black", weight="thick")

    # Trisect BC at D (BD = 1/3 BC) via centroid G -> parallel to AC through G meets BC at D!
    Ma, Mb = g.midpoint(B, C), g.midpoint(C, A)
    d.construct_midpoint(Ma); d.construct_midpoint(Mb)
    d.construct_segment(A, Ma); d.construct_segment(B, Mb)
    G = g.centroid(A, B, C)
    d.construct_intersection(g.lerp(A, Ma, 0.35), g.lerp(B, Mb, 0.35))
    d.construct_parallel(G, g.lerp(C, A, 0.25))
    D = g.lerp(B, C, 1.0 / 3.0)
    d.construct_intersection(g.midpoint(G, D), g.lerp(B, C, 0.15), "D")
    d.select_objects(Ma, Mb, G, g.lerp(A, Ma, 0.35), g.lerp(B, Mb, 0.35), g.midpoint(G, D)); d.hide_selected()

    # E = Perp Bisector(A, D) n AB (so EA == ED)!
    d.invoke_tool("Perp Bisector", A, D)
    pb = g.perp_bisector(A, D)
    E = g.line_line_intersect(pb, g.Line(A, B))
    d.construct_intersection(g.pick_safe_click_on_line(pb, [A, B, C, D, E], bounds=BOUNDS),
                             g.lerp(A, B, 0.25), "E")

    d.construct_segment(C, E); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_segment(E, D); d.style(color="green", pattern="dashed", weight="medium")
    d.construct_segment(E, B); d.style(color="red", pattern="solid", weight="thick")
    d.construct_segment(B, D); d.style(color="red", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch01_rev_ex54.png")
    d.drag_vertex(C, [(1240, 960), (1160, 960), (1200, 960)], step_dur=0.55)
    d.finish_problem("sketches/ch01/rev_ex54_prop_equilateral_third.gsp")


# Rev. 55: C = mid(AB), arbitrary D on AB -> AD^2 + DB^2 = 2(AC^2 + CD^2) (geometric square visualization!)
def build_r55(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_rev_ex55_prop_midpoint_sum_squares.mp4")
    A, B = (660, 880), (1300, 880)  # AC = CB = 320
    d.add_point(A, "A"); d.add_point(B, "B")
    d.construct_line(A, B); d.style(color="sky", pattern="dashed", weight="thin")
    d.construct_segment(A, B); d.style(color="black", pattern="solid", weight="thick")
    C = g.midpoint(A, B); d.construct_midpoint(C, "C")

    # Movable D on AB; erect perp at C with CE = CD -> AE^2 = AC^2 + CD^2, while right tri with legs AD, DB has hyp^2 = AD^2+DB^2 = 2 AE^2!
    D = (1140, 880)
    d.add_point(D, "D")
    d.construct_perp(C, g.lerp(A, C, 0.5)); d.style(color="sky", pattern="dashed", weight="thin")
    d.construct_circle(C, D); d.style(color="green", pattern="dashed", weight="medium")
    c_cd = g.Circle(C, g.dist(C, D))
    E = (C[0], C[1] - g.dist(C, D)); E_low = (C[0], C[1] + g.dist(C, D))
    d.construct_intersection(g.pick_safe_click_on_circle(c_cd, [A, B, C, D, E, E_low], bounds=BOUNDS),
                             (C[0], E[1] - 90))
    d.label_point(E, "E"); d.select_objects(E_low); d.hide_selected()

    d.construct_segment(A, E); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_segment(B, E); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_segment(C, E); d.style(color="red", pattern="solid", weight="medium")
    d.construct_segment(C, D); d.style(color="red", pattern="solid", weight="medium")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch01_rev_ex55.png")
    d.drag_vertex(D, [(1060, 880), (1240, 880), (1140, 880)], step_dur=0.6)
    d.finish_problem("sketches/ch01/rev_ex55_prop_midpoint_sum_squares.gsp")


# Rev. 56: M = mid(AB) of chord AB of (O), circle on diam OM, tangent at T meets (O) at E -> AE^2 + BE^2 = 4 ET^2!
def build_r56(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_rev_ex56_prop_chord_tangent_4ET2.mp4")
    O, Rpt = (980, 820), (1280, 820)  # R = 300
    d.add_point(O, "O"); d.add_point(Rpt)
    c_o = g.Circle(O, 300.0)
    d.construct_circle(O, Rpt); d.style(color="black", pattern="solid", weight="thick")

    A, B = c_o.point_at_angle(145), c_o.point_at_angle(35)
    d.add_point(A, "A"); d.add_point(B, "B")
    d.construct_segment(A, B); d.style(color="black", pattern="solid", weight="thick")
    M = g.midpoint(A, B); d.construct_midpoint(M, "M")

    # Circle on diameter OM
    d.construct_segment(O, M); d.style(color="sky", pattern="dashed", weight="thin")
    K = g.midpoint(O, M); d.construct_midpoint(K)
    d.construct_circle(K, O); d.style(color="green", pattern="dashed", weight="medium")
    c_om = g.Circle(K, g.dist(K, O))

    # Movable T on circle (OM) -> tangent at T meets (O) at E!
    T = c_om.point_at_angle(-30)
    d.add_point(T, "T")
    d.construct_segment(K, T); d.style(color="sky", pattern="dashed", weight="thin")
    d.construct_perp(T, g.midpoint(K, T)); d.style(color="red", pattern="solid", weight="thick")
    tan_t = g.perp_line(T, g.Line(K, T))
    e_pts = g.line_circle_intersect(tan_t, c_o)
    E = e_pts[0] if e_pts[0][1] < e_pts[1][1] else e_pts[1]
    avoid = [O, Rpt, A, B, M, K, T, E]
    d.construct_intersection(g.pick_safe_click_on_line(tan_t, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_o, avoid, bounds=BOUNDS), "E")

    d.construct_segment(A, E); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_segment(B, E); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_segment(E, T); d.style(color="red", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch01_rev_ex56.png")
    d.drag_vertex(T, [c_om.point_at_angle(-120), c_om.point_at_angle(20), c_om.point_at_angle(-30)], step_dur=0.6)
    d.finish_problem("sketches/ch01/rev_ex56_prop_chord_tangent_4ET2.gsp")


# Rev. 57: Midpoints M, N, P, Q of sides of square ABCD -> lines AN, BP, CQ, DM enclose square of area 1/5!
def build_r57(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_rev_ex57_prop_one_fifth_square.mp4")
    A, B = (770, 990), (1190, 990)  # side = 420 -> C=(1190, 570), D=(770, 570)
    d.add_point(A, "A"); d.add_point(B, "B")
    d.construct_segment(A, B); d.style(color="black", pattern="solid", weight="thick")
    d.construct_perp(A, g.midpoint(A, B))
    d.construct_circle(A, B); c_a = g.Circle(A, 420.0)
    D = (770, 570); D_low = (770, 1410)
    ca_pt = g.pick_safe_click_on_circle(c_a, [A, B, D, D_low], bounds=BOUNDS)
    d.construct_intersection(ca_pt, (770, 440))
    d.label_point(D, "D"); d.select_objects(ca_pt, (770, 440), D_low); d.hide_selected()
    d.construct_parallel(D, g.midpoint(A, B)); d.construct_perp(B, g.midpoint(A, B))
    C = (1190, 570)
    d.construct_intersection((980, 570), (1190, 780), "C")
    d.select_objects((1400, 570), (1190, 440)); d.hide_selected()
    for u, v in [(B, C), (C, D), (D, A)]:
        d.construct_segment(u, v); d.style(color="black", pattern="solid", weight="thick")

    M, N, P, Q = g.midpoint(A, B), g.midpoint(B, C), g.midpoint(C, D), g.midpoint(D, A)
    d.construct_midpoint(M, "M"); d.construct_midpoint(N, "N")
    d.construct_midpoint(P, "P"); d.construct_midpoint(Q, "Q")

    for u, v in [(A, N), (B, P), (C, Q), (D, M)]:
        d.construct_segment(u, v); d.style(color="green", pattern="dashed", weight="medium")

    S1 = g.line_line_intersect(g.Line(A, N), g.Line(B, P))
    S2 = g.line_line_intersect(g.Line(B, P), g.Line(C, Q))
    S3 = g.line_line_intersect(g.Line(C, Q), g.Line(D, M))
    S4 = g.line_line_intersect(g.Line(D, M), g.Line(A, N))
    d.construct_intersection(g.lerp(A, S1, 0.25), g.lerp(B, S1, 0.25))
    d.construct_intersection(g.lerp(B, S2, 0.85), g.lerp(C, S2, 0.25))
    d.construct_intersection(g.lerp(C, S3, 0.85), g.lerp(D, S3, 0.25))
    d.construct_intersection(g.lerp(D, S4, 0.85), g.lerp(A, S4, 0.15))

    for u, v in [(S1, S2), (S2, S3), (S3, S4), (S4, S1)]:
        d.construct_segment(u, v); d.style(color="blue", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch01_rev_ex57.png")
    d.drag_vertex(B, [(1240, 990), (1140, 990), (1190, 990)], step_dur=0.55)
    d.finish_problem("sketches/ch01/rev_ex57_prop_one_fifth_square.gsp")


# Rev. 58: M on AC, N on AB with BM, CN meeting on altitude AD -> AD bisects <MDN!
def build_r58(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_rev_ex58_prop_blanchet_theorem.mp4")
    A, B, C = (900, 440), (620, 1080), (1400, 1080)
    d.add_point(A, "A"); d.add_point(B, "B"); d.add_point(C, "C")
    r.draw_triangle(d, A, B, C, color="black", weight="thick")

    d.construct_perp(A, g.lerp(B, C, 0.75)); d.style(color="red", pattern="solid", weight="thick")
    D = (A[0], B[1])
    d.construct_intersection(g.midpoint(A, D), g.lerp(B, C, 0.15), "D")

    # Movable P on altitude AD -> BP meets AC at M, CP meets AB at N -> AD bisects <MDN (Blanchet's Theorem!)
    P = g.lerp(A, D, 0.52)
    d.add_point(P, "P")
    d.construct_line(B, P); d.style(color="green", pattern="dashed", weight="medium")
    d.construct_line(C, P); d.style(color="green", pattern="dashed", weight="medium")
    M = g.line_line_intersect(g.Line(B, P), g.Line(A, C))
    N = g.line_line_intersect(g.Line(C, P), g.Line(A, B))
    d.construct_intersection(g.midpoint(P, M), g.lerp(A, C, 0.2), "M")
    d.construct_intersection(g.midpoint(P, N), g.lerp(A, B, 0.2), "N")

    d.construct_segment(D, M); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_segment(D, N); d.style(color="blue", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch01_rev_ex58.png")
    d.drag_vertex(P, [g.lerp(A, D, 0.30), g.lerp(A, D, 0.75), g.lerp(A, D, 0.52)], step_dur=0.6)
    d.finish_problem("sketches/ch01/rev_ex58_prop_blanchet_theorem.gsp")


def main() -> None:
    which = sys.argv[1:] or [
        "r43", "r45", "r46", "r48", "r49", "r50", "r51",
        "r52", "r53", "r54", "r55", "r56", "r57", "r58",
    ]
    host, port, pw = discover_vnc_endpoint()
    vnc = VNCClient(host, port, pw)
    vnc.connect()
    d = GSPDriver(vnc, speed=1.20)
    jobs = {
        "r43": build_r43, "r45": build_r45, "r46": build_r46, "r48": build_r48,
        "r49": build_r49, "r50": build_r50, "r51": build_r51, "r52": build_r52,
        "r53": build_r53, "r54": build_r54, "r55": build_r55, "r56": build_r56,
        "r57": build_r57, "r58": build_r58,
    }
    for key in which:
        print(f"=== Running {key} ===", flush=True)
        jobs[key](d)
    vnc.close()
    print("REV PROPS 43-58 COMPLETE!", flush=True)


if __name__ == "__main__":
    main()

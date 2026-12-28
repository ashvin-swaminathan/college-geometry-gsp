"""
Chapter I, Review Exercises — Propositions 28, 30-42 (pp. 30-31; #29 already done!)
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


# Rev. 28: Circle (A, B, C) of parallelogram ABCD meets DA, DC in A', C' -> A'D : A'C' = A'C : A'B (sim tri A'DC' ~ A'CB)
def build_r28(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_rev_ex28_prop_parallelogram_circle.mp4")
    A, B, C = (700, 960), (1140, 960), (1260, 680)
    d.add_point(A, "A"); d.add_point(B, "B"); d.add_point(C, "C")
    d.construct_segment(A, B); d.construct_segment(B, C)
    d.construct_parallel(A, g.midpoint(B, C)); d.construct_parallel(C, g.midpoint(A, B))
    D = (A[0] + (C[0] - B[0]), A[1] + (C[1] - B[1]))
    d.construct_intersection(g.midpoint(A, D), g.midpoint(C, D), "D")
    for u, v in [(A, B), (B, C), (C, D), (D, A)]:
        d.construct_segment(u, v); d.style(color="black", pattern="solid", weight="thick")

    # Circumcircle(A, B, C) via Custom Tool!
    d.invoke_tool("Circumcircle", A, B, C)
    circ = g.circumcircle(A, B, C)

    # Lines DA and DC meet circumcircle again at A' and C'!
    d.construct_line(D, A); d.style(color="sky", pattern="dashed", weight="thin")
    d.construct_line(D, C); d.style(color="sky", pattern="dashed", weight="thin")
    l_da, l_dc = g.Line(D, A), g.Line(D, C)
    ap_pts = g.line_circle_intersect(l_da, circ)
    Ap = ap_pts[0] if g.dist(ap_pts[0], A) > g.dist(ap_pts[1], A) else ap_pts[1]
    cp_pts = g.line_circle_intersect(l_dc, circ)
    Cp = cp_pts[0] if g.dist(cp_pts[0], C) > g.dist(cp_pts[1], C) else cp_pts[1]
    avoid = [A, B, C, D, circ.center, Ap, Cp]
    d.construct_intersection(g.pick_safe_click_on_line(l_da, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_circle(circ, avoid, bounds=BOUNDS), "A'")
    d.construct_intersection(g.pick_safe_click_on_line(l_dc, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_circle(circ, avoid, bounds=BOUNDS), "C'")

    # Highlight similar triangles A' D C' (blue) and A' C B (red)!
    d.construct_segment(Ap, Cp); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_segment(Ap, D); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_segment(Ap, C); d.style(color="red", pattern="dashed", weight="medium")
    d.construct_segment(Ap, B); d.style(color="red", pattern="dashed", weight="medium")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch01_rev_ex28.png")
    d.drag_vertex(C, [(1310, 710), (1210, 650), (1260, 680)], step_dur=0.55)
    d.finish_problem("sketches/ch01/rev_ex28_prop_parallelogram_circle.gsp")


# Rev. 30: Three parallel lines through A, B, C meet opposite sides in X, Y, Z -> area(XYZ) = 2 * area(ABC)!
def build_r30(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_rev_ex30_prop_three_parallels_area.mp4")
    D1, D2 = (260, 260), (260, 480)  # vertical direction keeps X, Y, Z compact inside canvas!
    d.add_point(D1); d.add_point(D2)
    d.construct_line(D1, D2); d.style(color="red", pattern="solid", weight="medium")
    l_dir = g.Line(D1, D2)

    A, B, C = (960, 640), (740, 960), (1220, 920)
    d.add_point(A, "A"); d.add_point(B, "B"); d.add_point(C, "C")
    r.draw_triangle(d, A, B, C, color="black", weight="thick")
    for u, v in [(B, C), (C, A), (A, B)]:
        d.construct_line(u, v); d.style(color="sky", pattern="dashed", weight="thin")

    d.construct_parallel(A, g.midpoint(D1, D2)); d.style(color="green", pattern="dashed", weight="thin")
    d.construct_parallel(B, g.midpoint(D1, D2)); d.style(color="green", pattern="dashed", weight="thin")
    d.construct_parallel(C, g.midpoint(D1, D2)); d.style(color="green", pattern="dashed", weight="thin")
    pa, pb, pc = g.parallel_line(A, l_dir), g.parallel_line(B, l_dir), g.parallel_line(C, l_dir)
    X = g.line_line_intersect(pa, g.Line(B, C))
    Y = g.line_line_intersect(pb, g.Line(C, A))
    Z = g.line_line_intersect(pc, g.Line(A, B))
    avoid = [A, B, C, X, Y, Z]
    d.construct_intersection(g.pick_safe_click_on_line(pa, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_line(g.Line(B, C), avoid, bounds=BOUNDS), "X")
    d.construct_intersection(g.pick_safe_click_on_line(pb, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_line(g.Line(C, A), avoid, bounds=BOUNDS), "Y")
    d.construct_intersection(g.pick_safe_click_on_line(pc, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_line(g.Line(A, B), avoid, bounds=BOUNDS), "Z")

    r.draw_triangle(d, X, Y, Z, color="blue", weight="thick")
    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch01_rev_ex30.png")
    d.drag_vertex(D2, [(295, 480), (235, 480), (260, 480)], step_dur=0.55)
    d.finish_problem("sketches/ch01/rev_ex30_prop_three_parallels_area.gsp")


# Rev. 31: If AB = t_A + t_B (tangents from A, B to (O)), then AB is tangent to (O)!
def build_r31(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_rev_ex31_prop_sum_tangents_line.mp4")
    O, T = (980, 860), (980, 620)  # R = 240
    d.add_point(O, "O"); d.add_point(T, "T")
    c_o = g.Circle(O, 240.0)
    d.construct_circle(O, T); d.style(color="black", pattern="solid", weight="thick")
    d.construct_segment(O, T); d.style(color="sky", pattern="dashed", weight="thin")
    d.construct_perp(T, g.midpoint(O, T)); d.style(color="blue", pattern="solid", weight="thick")

    # Two movable points A, B on tangent line at T -> second tangents AT1, BT2 satisfy AT1 + BT2 = AT + TB = AB!
    A, B = (640, 620), (1380, 620)
    d.add_point(A, "A"); d.add_point(B, "B")
    d.invoke_tool("Tangents (Pt to Circle)", O, T, A)
    d.invoke_tool("Tangents (Pt to Circle)", O, T, B)
    d.construct_circle(A, T); d.style(color="green", pattern="dashed", weight="medium")
    d.construct_circle(B, T); d.style(color="purple", pattern="dashed", weight="medium")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch01_rev_ex31.png")
    d.drag_vertex(A, [(720, 620), (580, 620), (640, 620)], step_dur=0.55)
    d.finish_problem("sketches/ch01/rev_ex31_prop_sum_tangents_line.gsp")


# Rev. 32: Parallels AE, BD through A, B of tri ABC meet line through C in E, D; EF || BC meets AB in F -> DF || AC!
def build_r32(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_rev_ex32_prop_parallel_DF_AC.mp4")
    A, B, C = (760, 560), (620, 1020), (1260, 1020)
    P = (1040, 660)  # defines variable line CP through C
    Q = (920, 440)   # defines parallel direction AQ
    d.add_point(A, "A"); d.add_point(B, "B"); d.add_point(C, "C"); d.add_point(P); d.add_point(Q)
    r.draw_triangle(d, A, B, C, color="black", weight="thick")
    d.construct_line(C, P); d.style(color="sky", pattern="dashed", weight="medium")
    d.construct_line(A, Q); d.style(color="green", pattern="dashed", weight="thin")
    d.construct_parallel(B, g.midpoint(A, Q)); d.style(color="green", pattern="dashed", weight="thin")

    l_cp, l_ae = g.Line(C, P), g.Line(A, Q)
    l_bd = g.parallel_line(B, l_ae)
    E = g.line_line_intersect(l_ae, l_cp)
    D = g.line_line_intersect(l_bd, l_cp)
    avoid = [A, B, C, P, Q, E, D]
    d.construct_intersection(g.pick_safe_click_on_line(l_ae, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_line(l_cp, avoid, bounds=BOUNDS), "E")
    d.construct_intersection(g.pick_safe_click_on_line(l_bd, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_line(l_cp, avoid, bounds=BOUNDS), "D")

    d.construct_parallel(E, g.midpoint(B, C)); d.style(color="sky", pattern="dashed", weight="medium")
    par_e = g.parallel_line(E, g.Line(B, C))
    F = g.line_line_intersect(par_e, g.Line(A, B))
    d.construct_intersection(g.pick_safe_click_on_line(par_e, avoid + [F], bounds=BOUNDS),
                             g.lerp(A, B, 0.25), "F")

    # Highlight DF (blue) and AC (blue) -> always strictly parallel!
    d.construct_line(D, F); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_segment(A, C); d.style(color="blue", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch01_rev_ex32.png")
    d.drag_vertex(P, [(1120, 620), (960, 720), (1040, 660)], step_dur=0.55)
    d.finish_problem("sketches/ch01/rev_ex32_prop_parallel_DF_AC.gsp")


# Rev. 33: Variable chord AB parallel to fixed diameter through P -> PA^2 + PB^2 = 2 PM^2 (M = mid of arc AB)!
def build_r33(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_rev_ex33_prop_chord_sum_squares.mp4")
    O, Rpt = (980, 820), (1280, 820)  # R = 300
    P = (1140, 820)  # fixed P on horizontal diameter!
    d.add_point(O, "O"); d.add_point(Rpt); d.add_point(P, "P")
    c_o = g.Circle(O, 300.0)
    d.construct_circle(O, Rpt); d.style(color="black", pattern="solid", weight="thick")
    d.construct_line(O, Rpt); d.style(color="sky", pattern="dashed", weight="thin")

    # Arc midpoint M = top of vertical diameter!
    d.construct_perp(O, g.midpoint(O, P)); d.style(color="sky", pattern="dashed", weight="thin")
    M = (O[0], O[1] - 300.0); M_low = (O[0], O[1] + 300.0)
    d.construct_intersection((O[0], M[1] - 90), g.pick_safe_click_on_circle(c_o, [O, Rpt, P, M, M_low], bounds=BOUNDS))
    d.label_point(M, "M")

    # Movable A on (O) -> parallel through A to diameter OP meets (O) at B!
    A = c_o.point_at_angle(-145)
    d.add_point(A, "A")
    d.construct_parallel(A, g.midpoint(O, P)); d.style(color="green", pattern="solid", weight="medium")
    B = (2 * O[0] - A[0], A[1])
    d.construct_intersection(g.midpoint(A, B), g.pick_safe_click_on_circle(c_o, [O, Rpt, P, M, M_low, A, B], bounds=BOUNDS), "B")

    d.construct_segment(P, A); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_segment(P, B); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_segment(P, M); d.style(color="red", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch01_rev_ex33.png")
    d.drag_vertex(A, [c_o.point_at_angle(-118), c_o.point_at_angle(-165), c_o.point_at_angle(-145)], step_dur=0.65)
    d.finish_problem("sketches/ch01/rev_ex33_prop_chord_sum_squares.gsp")


# Rev. 34: A', B', C' divide sides BC, CA, AB in same ratio k=1/3 -> corner triangles equal area, Area(A'B'C') = 1/3 Area(ABC)!
def build_r34(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_rev_ex34_prop_routh_division.mp4")
    A, B, C = (940, 440), (620, 1080), (1400, 1040)
    d.add_point(A, "A"); d.add_point(B, "B"); d.add_point(C, "C")
    r.draw_triangle(d, A, B, C, color="black", weight="thick")

    # Construct 1:2 division on each side via centroid of sub-triangle (medians intersect at 1/3!):
    # Cleanest 2-step 1/3 point on segment XY: midpoint M of XY, pick any Z (the 3rd vertex!),
    # centroid G = (mid(X,Z) -> Y) n (mid(Y,Z) -> X), then parallel through G to XZ meets XY at 1/3 from X!!
    # EVEN CLEANER: ONE centroid G of tri ABC! Parallels through G to all 3 sides trisect EVERY side!!
    # CHECK THAT!!
    # G = (A+B+C)/3!
    # Parallel through G to AC meets BC at A' = (2/3)B + (1/3)C (1/3 from B toward C!)!
    # Parallel through G to AB meets CA at B' = (2/3)C + (1/3)A (1/3 from C toward A!)!
    # Parallel through G to BC meets AB at C' = (2/3)A + (1/3)B (1/3 from A toward B!)!
    # THREE PARALLELS THROUGH CENTROID G GIVE EXACT 1:2 DIVISION ON ALL THREE SIDES!!
    Ma, Mb = g.midpoint(B, C), g.midpoint(C, A)
    d.construct_midpoint(Ma); d.construct_midpoint(Mb)
    d.construct_segment(A, Ma); d.style(color="sky", pattern="dashed", weight="thin")
    d.construct_segment(B, Mb); d.style(color="sky", pattern="dashed", weight="thin")
    G = g.centroid(A, B, C)
    d.construct_intersection(g.lerp(A, Ma, 0.35), g.lerp(B, Mb, 0.35), "G")

    d.construct_parallel(G, g.lerp(C, A, 0.25)); d.style(color="green", pattern="dashed", weight="thin")
    d.construct_parallel(G, g.lerp(A, B, 0.25)); d.style(color="green", pattern="dashed", weight="thin")
    d.construct_parallel(G, g.lerp(B, C, 0.25)); d.style(color="green", pattern="dashed", weight="thin")
    Ap = g.lerp(B, C, 1.0 / 3.0)
    Bp = g.lerp(C, A, 1.0 / 3.0)
    Cp = g.lerp(A, B, 1.0 / 3.0)
    d.construct_intersection(g.midpoint(G, Ap), g.lerp(B, C, 0.15), "A'")
    d.construct_intersection(g.midpoint(G, Bp), g.lerp(C, A, 0.15), "B'")
    d.construct_intersection(g.midpoint(G, Cp), g.lerp(A, B, 0.15), "C'")

    r.draw_triangle(d, Ap, Bp, Cp, color="blue", weight="thick")
    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch01_rev_ex34.png")
    d.drag_vertex(A, [(1040, 480), (840, 420), (940, 440)], step_dur=0.55)
    d.finish_problem("sketches/ch01/rev_ex34_prop_routh_division.gsp")


# Rev. 35: Sides BA, CD meet in O; DA, CB meet in O'; lay off OE=AB, OF=DC, O'E'=AD, O'F'=BC -> EF || E'F'!
def build_r35(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_rev_ex35_prop_quad_parallel_EF.mp4")
    # Build from O and O' so both intersections stay cleanly inside bounds!
    O, Op = (580, 960), (1460, 960)
    # Ray O->B->A up-right, O->C->D right-up; O'->C->B up-left, O'->D->A up-left
    A, B, C, D = (940, 560), (800, 715), (1040, 740), (1140, 695)
    # Better: pick O=(580, 920), Op=(1480, 920), and 4 rays from O and Op -> A, B, C, D are their intersections!
    # Line 1 from O: slope -0.6 -> (1080, 620); Line 2 from O: slope -0.2 -> (1080, 820)
    # Line 3 from Op: slope +0.7 -> (980, 570); Line 4 from Op: slope +0.25 -> (980, 795)
    L1, L2 = (1080, 580), (1180, 780)
    M1, M2 = (920, 520), (880, 760)
    d.add_point(O, "O"); d.add_point(Op, "O'")
    d.add_point(L1); d.add_point(L2); d.add_point(M1); d.add_point(M2)
    d.construct_line(O, L1); d.style(color="sky", pattern="dashed", weight="thin")
    d.construct_line(O, L2); d.style(color="sky", pattern="dashed", weight="thin")
    d.construct_line(Op, M1); d.style(color="sky", pattern="dashed", weight="thin")
    d.construct_line(Op, M2); d.style(color="sky", pattern="dashed", weight="thin")
    lo1, lo2 = g.Line(O, L1), g.Line(O, L2)
    lm1, lm2 = g.Line(Op, M1), g.Line(Op, M2)

    A = g.line_line_intersect(lo1, lm1)
    B = g.line_line_intersect(lo1, lm2)
    C = g.line_line_intersect(lo2, lm2)
    D = g.line_line_intersect(lo2, lm1)
    avoid = [O, Op, L1, L2, M1, M2, A, B, C, D]
    d.construct_intersection(g.pick_safe_click_on_line(lo1, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_line(lm1, avoid, bounds=BOUNDS), "A")
    d.construct_intersection(g.pick_safe_click_on_line(lo1, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_line(lm2, avoid, bounds=BOUNDS), "B")
    d.construct_intersection(g.pick_safe_click_on_line(lo2, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_line(lm2, avoid, bounds=BOUNDS), "C")
    d.construct_intersection(g.pick_safe_click_on_line(lo2, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_line(lm1, avoid, bounds=BOUNDS), "D")
    d.select_objects(L1, L2, M1, M2); d.hide_selected()

    for u, v in [(A, B), (B, C), (C, D), (D, A)]:
        d.construct_segment(u, v); d.style(color="black", pattern="solid", weight="thick")

    E = r.lay_off_on_ray(d, O, A, g.midpoint(A, B), g.dist(A, B), label="E", hide_ray=True, hide_dir_pt=False, ray_already_exists=False)
    F = r.lay_off_on_ray(d, O, C, g.midpoint(D, C), g.dist(D, C), label="F", hide_ray=True, hide_dir_pt=False, ray_already_exists=False)
    Ep = r.lay_off_on_ray(d, Op, A, g.midpoint(A, D), g.dist(A, D), label="E'", hide_ray=True, hide_dir_pt=False, ray_already_exists=False)
    Fp = r.lay_off_on_ray(d, Op, C, g.midpoint(B, C), g.dist(B, C), label="F'", hide_ray=True, hide_dir_pt=False, ray_already_exists=False)

    d.construct_line(E, F); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_line(Ep, Fp); d.style(color="red", pattern="solid", weight="thick")
    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch01_rev_ex35.png")
    d.drag_vertex(Op, [(1530, 900), (1430, 950), (1480, 920)], step_dur=0.55)
    d.finish_problem("sketches/ch01/rev_ex35_prop_quad_parallel_EF.gsp")


# Rev. 36: P on (O, R) projected to N on diameter AOB; along PO lay off PQ = 2 AN; AQ meets (O) at R -> <AOR = 3 <AOP!
def build_r36(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_rev_ex36_prop_triple_angle.mp4")
    O, A = (980, 820), (1260, 820)  # R = 280
    d.add_point(O, "O"); d.add_point(A, "A")
    c_o = g.Circle(O, 280.0)
    d.construct_circle(O, A); d.style(color="black", pattern="solid", weight="thick")
    d.construct_line(O, A); d.style(color="sky", pattern="dashed", weight="thin")

    # P on (O) at -42 deg -> AN = 72px (clean separation!), <AOP = 42 deg -> <AOR = 126 deg!
    P = c_o.point_at_angle(-42)
    d.add_point(P, "P")
    d.construct_perp(P, g.midpoint(O, A)); d.style(color="sky", pattern="dashed", weight="thin")
    N = (P[0], O[1])
    d.construct_intersection(g.midpoint(P, N), (820, O[1]), "N")
    d.construct_segment(A, N)

    # Along ray P -> O lay off PQ = 2 AN (lay off AN twice!)
    d.construct_ray(P, O); d.style(color="sky", pattern="dashed", weight="thin")
    lan = g.dist(A, N)
    Q1 = r.lay_off_on_ray(d, P, O, g.midpoint(A, N), lan, hide_ray=False, hide_dir_pt=False, ray_already_exists=True)
    Q = r.lay_off_on_ray(d, Q1, O, g.midpoint(A, N), lan, label="Q", hide_ray=True, hide_dir_pt=False, ray_already_exists=False)
    d.select_objects(Q1); d.hide_selected()

    # Line AQ meets (O) again at R -> <AOR = 3 <AOP!
    d.construct_line(A, Q); d.style(color="green", pattern="dashed", weight="medium")
    l_aq = g.Line(A, Q)
    r_pts = g.line_circle_intersect(l_aq, c_o)
    R = r_pts[0] if g.dist(r_pts[0], A) > g.dist(r_pts[1], A) else r_pts[1]
    avoid = [O, A, P, N, Q, R]
    d.construct_intersection(g.pick_safe_click_on_line(l_aq, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_o, avoid, bounds=BOUNDS), "R")

    d.construct_segment(O, P); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_segment(O, R); d.style(color="red", pattern="solid", weight="thick")
    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch01_rev_ex36.png")
    d.drag_vertex(P, [c_o.point_at_angle(-34), c_o.point_at_angle(-50), c_o.point_at_angle(-42)], step_dur=0.6)
    d.finish_problem("sketches/ch01/rev_ex36_prop_triple_angle.gsp")


# Rev. 37: P on semicircle (AB), equal arcs BC = CD; E = CA n PB, F = AD n PC -> AD perp EF!
def build_r37(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_rev_ex37_prop_semicircle_orthocenter.mp4")
    O, B = (980, 940), (1280, 940)  # R = 300, A = (680, 940)
    d.add_point(O, "O"); d.add_point(B, "B")
    c_o = g.Circle(O, 300.0)
    d.construct_circle(O, B); d.style(color="black", pattern="solid", weight="thick")
    A = r.reflect_point_across_point(d, B, O, label="A")
    d.construct_segment(A, B); d.style(color="black", pattern="solid", weight="medium")

    # C on upper semicircle, D = reflect(B, OC) so arc BC == arc CD!
    C = c_o.point_at_angle(-42)
    d.add_point(C, "C")
    d.construct_line(O, C); d.style(color="sky", pattern="dashed", weight="thin")
    d.select_objects(g.midpoint(O, C)); d.transform("mark_mirror")
    d.select_objects(B); d.transform("reflect")
    d.show_labels(); d.rename_selected_label("D")
    D = c_o.point_at_angle(-84)

    P = c_o.point_at_angle(-140)
    d.add_point(P, "P")

    d.construct_line(C, A); d.style(color="sky", pattern="dashed", weight="thin")
    d.construct_line(P, B); d.style(color="sky", pattern="dashed", weight="thin")
    d.construct_line(A, D); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_line(P, C); d.style(color="sky", pattern="dashed", weight="thin")
    E = g.line_line_intersect(g.Line(C, A), g.Line(P, B))
    F = g.line_line_intersect(g.Line(A, D), g.Line(P, C))
    avoid = [O, A, B, C, D, P, E, F]
    d.construct_intersection(g.pick_safe_click_on_line(g.Line(C, A), avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_line(g.Line(P, B), avoid, bounds=BOUNDS), "E")
    d.construct_intersection(g.pick_safe_click_on_line(g.Line(A, D), avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_line(g.Line(P, C), avoid, bounds=BOUNDS), "F")

    # Line EF is ALWAYS perpendicular to AD!
    d.construct_line(E, F); d.style(color="red", pattern="solid", weight="thick")
    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch01_rev_ex37.png")
    d.drag_vertex(P, [c_o.point_at_angle(-115), c_o.point_at_angle(-160), c_o.point_at_angle(-140)], step_dur=0.6)
    d.finish_problem("sketches/ch01/rev_ex37_prop_semicircle_orthocenter.gsp")


# Rev. 38: Right tri ODE (<O=90, OD < OE), A, B on hyp DE with <AOD = <BOD = 45 (int & ext bisectors of <O!) ->
# MO (M = mid DE) is tangent to circumcircle (O, A, B)!
def build_r38(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_rev_ex38_prop_median_tangent_OAB.mp4")
    # Build right tri ODE with <O = 90 at O = (960, 780), OD = 240 up-left, OE = 400 up-right?
    # Simpler: O=(1060, 1020), D=(1060, 740) (OD=280), E=(1480, 1020) (OE=420)!
    # Check: int bisector at -45 deg meets DE at A = (1228, 852); ext bisector at -135 deg meets DE at B = (556, 404)!
    # Check circle (O, A, B) (diameter AB): center = (892, 628), R = 404 -> y:[224..1032], x:[488..1296] — 100% INSIDE BOUNDS!!
    O, E = (1060, 1020), (1480, 1020)
    d.add_point(O, "O"); d.add_point(E, "E")
    d.construct_segment(O, E); d.style(color="black", pattern="solid", weight="thick")
    d.construct_perp(O, g.midpoint(O, E)); d.style(color="sky", pattern="dashed", weight="thin")
    D = (1060, 740)
    d.add_point(D, "D")  # snaps onto perp at O!
    d.construct_segment(O, D); d.style(color="black", pattern="solid", weight="thick")
    d.construct_line(D, E); d.style(color="black", pattern="solid", weight="medium")

    M = g.midpoint(D, E)
    d.construct_segment(D, E); d.construct_midpoint(M, "M")

    # Internal bisector OA and external bisector OB (perp to OA at O) meet line DE at A, B!
    d.construct_angle_bisector(D, O, E); d.style(color="sky", pattern="dashed", weight="thin")
    bis = g.angle_bisector(D, O, E)
    d.construct_perp(O, g.pick_safe_click_on_line(bis, [O, D, E, M], bounds=BOUNDS)); d.style(color="sky", pattern="dashed", weight="thin")
    ext_bis = g.perp_line(O, bis)

    l_de = g.Line(D, E)
    A = g.line_line_intersect(bis, l_de)
    B = g.line_line_intersect(ext_bis, l_de)
    avoid = [O, D, E, M, A, B]
    d.construct_intersection(g.pick_safe_click_on_line(bis, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_line(l_de, avoid, bounds=BOUNDS), "A")
    d.construct_intersection(g.pick_safe_click_on_line(ext_bis, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_line(l_de, avoid, bounds=BOUNDS), "B")

    # Circle (O, A, B) via Circumcircle tool (diameter AB) and tangent line MO (thick red)!
    d.invoke_tool("Circumcircle", O, A, B)
    d.construct_line(M, O); d.style(color="red", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch01_rev_ex38.png")
    d.drag_vertex(D, [(1060, 700), (1060, 780), (1060, 740)], step_dur=0.55)
    d.finish_problem("sketches/ch01/rev_ex38_prop_median_tangent_OAB.gsp")


# Rev. 39: Tangents SA, SB and secant SPQ to circle (O) -> harmonic quadrilateral APBQ (AP:AQ = BP:BQ)!
def build_r39(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_rev_ex39_prop_harmonic_quad.mp4")
    O, Rpt = (1060, 820), (1300, 820)  # R = 240
    S = (560, 820)
    d.add_point(O, "O"); d.add_point(Rpt); d.add_point(S, "S")
    c_o = g.Circle(O, 240.0)
    d.construct_circle(O, Rpt); d.style(color="black", pattern="solid", weight="thick")

    # Tangents SA, SB via Custom Tool!
    d.invoke_tool("Tangents (Pt to Circle)", O, Rpt, S)
    A, B = g.tangent_points_from_point(S, c_o)
    d.label_point(A, "A"); d.label_point(B, "B")

    # Variable secant SPQ through S
    P = c_o.point_at_angle(-148)
    d.add_point(P, "P")
    d.construct_line(S, P); d.style(color="green", pattern="dashed", weight="medium")
    l_sp = g.Line(S, P)
    q_pts = g.line_circle_intersect(l_sp, c_o)
    Q = q_pts[0] if g.dist(q_pts[0], P) > g.dist(q_pts[1], P) else q_pts[1]
    avoid = [O, Rpt, S, A, B, P, Q]
    d.construct_intersection(g.pick_safe_click_on_line(l_sp, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_o, avoid, bounds=BOUNDS), "Q")

    for u, v in [(A, P), (P, B), (B, Q), (Q, A)]:
        d.construct_segment(u, v); d.style(color="blue", pattern="solid", weight="thick")
    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch01_rev_ex39.png")
    d.drag_vertex(P, [c_o.point_at_angle(-125), c_o.point_at_angle(155), c_o.point_at_angle(-148)], step_dur=0.6)
    d.finish_problem("sketches/ch01/rev_ex39_prop_harmonic_quad.gsp")


# Rev. 40: P on OA produced, tangent PT, Q on OP produced with PQ=PT, tangent QV, VR perp OA -> PR = PQ = PT!
def build_r40(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_rev_ex40_prop_two_tangents_PR_eq_PQ.mp4")
    O, A = (680, 820), (880, 820)  # R = 200
    P = (1020, 820)                # OP = 340 -> PT = sqrt(340^2 - 200^2) = 275.0 -> OQ = 615 (x=1295)
    d.add_point(O, "O"); d.add_point(A, "A")
    c_o = g.Circle(O, 200.0)
    d.construct_circle(O, A); d.style(color="black", pattern="solid", weight="thick")
    d.construct_ray(O, A); d.style(color="black", pattern="solid", weight="medium")
    d.add_point(P, "P")

    d.invoke_tool("Tangents (Pt to Circle)", O, A, P)
    t_pts = g.tangent_points_from_point(P, c_o)
    T = t_pts[0] if t_pts[0][1] < t_pts[1][1] else t_pts[1]
    d.label_point(T, "T")

    # Circle (P, T) meets ray OP at Q (right of P) AND at R (left of P)!
    d.construct_circle(P, T); d.style(color="green", pattern="dashed", weight="medium")
    c_pt = g.Circle(P, g.dist(P, T))
    Q = (P[0] + g.dist(P, T), P[1])
    R = (P[0] - g.dist(P, T), P[1])
    avoid = [O, A, P, T, Q, R]
    d.construct_intersection(g.pick_safe_click_on_circle(c_pt, avoid, bounds=BOUNDS), (1540, 820))
    d.label_point(Q, "Q"); d.label_point(R, "R")

    # Tangent QV from Q -> perpendicular VR to OA lands DEAD-CENTER on R (so PR = PQ = PT)!
    d.invoke_tool("Tangents (Pt to Circle)", O, A, Q)
    v_pts = g.tangent_points_from_point(Q, c_o)
    V = v_pts[0] if v_pts[0][1] < v_pts[1][1] else v_pts[1]
    d.label_point(V, "V")
    d.construct_segment(V, R); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_segment(P, T); d.style(color="blue", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch01_rev_ex40.png")
    d.drag_vertex(P, [(1060, 820), (960, 820), (1020, 820)], step_dur=0.55)
    d.finish_problem("sketches/ch01/rev_ex40_prop_two_tangents_PR_eq_PQ.gsp")


# Rev. 41: Parallel through B to AC meets tangent at C in B'; parallel through C to AB meets tangent at B in C' -> BC^2 = BC' * B'C!
def build_r41(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_rev_ex41_prop_tangents_parallels_BC2.mp4")
    A, B, C = (940, 560), (760, 940), (1180, 940)
    d.add_point(A, "A"); d.add_point(B, "B"); d.add_point(C, "C")
    r.draw_triangle(d, A, B, C, color="black", weight="thick")
    d.invoke_tool("Circumcircle", A, B, C)
    circ = g.circumcircle(A, B, C)
    O = circ.center

    # Tangents at B and C to circumcircle (O)
    d.construct_segment(O, B); d.construct_segment(O, C)
    d.construct_perp(B, g.midpoint(O, B)); d.style(color="green", pattern="dashed", weight="medium")
    d.construct_perp(C, g.midpoint(O, C)); d.style(color="green", pattern="dashed", weight="medium")
    tan_b, tan_c = g.perp_line(B, g.Line(O, B)), g.perp_line(C, g.Line(O, C))

    # Parallel through B to AC meets tan_c at B'; parallel through C to AB meets tan_b at C'!
    d.construct_parallel(B, g.midpoint(A, C)); d.style(color="sky", pattern="dashed", weight="thin")
    d.construct_parallel(C, g.midpoint(A, B)); d.style(color="sky", pattern="dashed", weight="thin")
    par_b, par_c = g.parallel_line(B, g.Line(A, C)), g.parallel_line(C, g.Line(A, B))
    Bp = g.line_line_intersect(par_b, tan_c)
    Cp = g.line_line_intersect(par_c, tan_b)
    avoid = [A, B, C, O, Bp, Cp]
    d.construct_intersection(g.pick_safe_click_on_line(par_b, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_line(tan_c, avoid, bounds=BOUNDS), "B'")
    d.construct_intersection(g.pick_safe_click_on_line(par_c, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_line(tan_b, avoid, bounds=BOUNDS), "C'")

    d.construct_segment(B, Cp); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_segment(C, Bp); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_segment(B, C); d.style(color="red", pattern="solid", weight="thick")
    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch01_rev_ex41.png")
    d.drag_vertex(A, [(1020, 580), (880, 560), (940, 560)], step_dur=0.55)
    d.finish_problem("sketches/ch01/rev_ex41_prop_tangents_parallels_BC2.gsp")


# Rev. 42: Fixed lengths PP' on OP and QQ' on OQ; L = mid(PQ), M = mid(P'Q') -> vector LM is constant!
def build_r42(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_rev_ex42_prop_constant_vector_LM.mp4")
    a1, a2, seg_a, la = r.add_given_segment(d, (220, 200), (420, 200))  # PP' = 200
    b1, b2, seg_b, lb = r.add_given_segment(d, (220, 260), (460, 260))  # QQ' = 240

    O, X, Y = (520, 1020), (1560, 1020), (1300, 420)
    d.add_point(O, "O"); d.add_point(X); d.add_point(Y)
    d.construct_ray(O, X); d.style(color="black", pattern="solid", weight="thick")
    d.construct_ray(O, Y); d.style(color="black", pattern="solid", weight="thick")

    # Movable P on OX, movable Q on OY -> lay off PP' = la, QQ' = lb -> midpoints L, M have FIXED vector LM!
    P = (860, 1020)
    Q = g.lerp(O, Y, 0.38)
    d.add_point(P, "P"); d.add_point(Q, "Q")
    Pp = r.lay_off_on_ray(d, P, X, seg_a, la, label="P'", hide_ray=True, hide_dir_pt=False, ray_already_exists=False)
    Qp = r.lay_off_on_ray(d, Q, Y, seg_b, lb, label="Q'", hide_ray=True, hide_dir_pt=False, ray_already_exists=False)

    d.construct_segment(P, Q); d.style(color="green", pattern="dashed", weight="medium")
    d.construct_segment(Pp, Qp); d.style(color="green", pattern="dashed", weight="medium")
    L, M = g.midpoint(P, Q), g.midpoint(Pp, Qp)
    d.construct_midpoint(L, "L"); d.construct_midpoint(M, "M")
    d.construct_segment(L, M); d.style(color="blue", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch01_rev_ex42.png")
    d.drag_vertex(P, [(740, 1020), (1040, 1020), (860, 1020)], step_dur=0.6)
    d.finish_problem("sketches/ch01/rev_ex42_prop_constant_vector_LM.gsp")


def main() -> None:
    which = sys.argv[1:] or [
        "r28", "r30", "r31", "r32", "r33", "r34", "r35",
        "r36", "r37", "r38", "r39", "r40", "r41", "r42",
    ]
    host, port, pw = discover_vnc_endpoint()
    vnc = VNCClient(host, port, pw)
    vnc.connect()
    d = GSPDriver(vnc, speed=1.20)
    jobs = {
        "r28": build_r28, "r30": build_r30, "r31": build_r31, "r32": build_r32,
        "r33": build_r33, "r34": build_r34, "r35": build_r35, "r36": build_r36,
        "r37": build_r37, "r38": build_r38, "r39": build_r39, "r40": build_r40,
        "r41": build_r41, "r42": build_r42,
    }
    for key in which:
        print(f"=== Running {key} ===", flush=True)
        jobs[key](d)
    vnc.close()
    print("REV PROPS 28-42 COMPLETE!", flush=True)


if __name__ == "__main__":
    main()

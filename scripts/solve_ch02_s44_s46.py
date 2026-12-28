"""
Chapter II, Section B — Homothecy: §44 Exercises (1-4, 6-12; Ex. 5 done) &
§46 Exercises (1-2, 4-11; Ex. 3 done) in Geometer's Sketchpad 5.11.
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


# §44 Ex. 1: Homothecy determined by two pairs (A, A') and (B, B') with AB || A'B' -> S = AA' n BB', map C -> C'!
def build_s44_01(d: GSPDriver) -> None:
    d.begin_problem("videos/ch02_s44_ex01_homothecy_determination.mp4")
    S = (560, 820)
    A, B, C = (940, 620), (1040, 960), (880, 1020)
    d.add_point(S, "S"); d.add_point(A, "A"); d.add_point(B, "B"); d.add_point(C, "C")
    r.draw_triangle(d, A, B, C, color="black", weight="thick")

    # Homologous A' on ray SA (scale ~ 1.5), then B' = (ray SB) n (par through A' to AB), C' = (ray SC) n (par through A' to AC)!
    d.construct_ray(S, A); d.style(color="sky", pattern="dashed", weight="thin")
    d.construct_ray(S, B); d.style(color="sky", pattern="dashed", weight="thin")
    d.construct_ray(S, C); d.style(color="sky", pattern="dashed", weight="thin")
    Ap = g.lerp(S, A, 1.55)
    d.add_point(Ap, "A'")
    d.construct_parallel(Ap, g.midpoint(A, B)); d.style(color="green", pattern="dashed", weight="thin")
    d.construct_parallel(Ap, g.midpoint(A, C)); d.style(color="green", pattern="dashed", weight="thin")
    Bp = g.lerp(S, B, 1.55); Cp = g.lerp(S, C, 1.55)
    d.construct_intersection(g.midpoint(Ap, Bp), g.lerp(B, Bp, 0.5), "B'")
    d.construct_intersection(g.midpoint(Ap, Cp), g.lerp(C, Cp, 0.5), "C'")

    r.draw_triangle(d, Ap, Bp, Cp, color="blue", weight="thick")
    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch02_s44_ex01.png")
    d.drag_vertex(Ap, [g.lerp(S, A, 1.25), g.lerp(S, A, 1.75), g.lerp(S, A, 1.55)], step_dur=0.6)
    d.finish_problem("sketches/ch02/s44_ex01_homothecy_determination.gsp")


# §44 Ex. 2: Homothetic image of a parallelogram / rectangle / square preserves shape!
def build_s44_02(d: GSPDriver) -> None:
    d.begin_problem("videos/ch02_s44_ex02_homothetic_parallelogram.mp4")
    S = (500, 820)
    A, B, D = (880, 960), (1160, 960), (960, 680)
    d.add_point(S, "S"); d.add_point(A, "A"); d.add_point(B, "B"); d.add_point(D, "D")
    d.construct_segment(A, B); d.construct_segment(A, D)
    d.construct_parallel(D, g.midpoint(A, B)); d.construct_parallel(B, g.midpoint(A, D))
    C = (1240, 680)
    d.construct_intersection(g.midpoint(D, C), g.midpoint(B, C), "C")
    for u, v in [(A, B), (B, C), (C, D), (D, A)]:
        d.construct_segment(u, v); d.style(color="black", pattern="solid", weight="thick")

    # Homothecy (S, 1/2) via midpoints of SA, SB, SC, SD!
    for pt, lbl in [(A, "A'"), (B, "B'"), (C, "C'"), (D, "D'")]:
        d.construct_segment(S, pt); d.style(color="sky", pattern="dashed", weight="thin")
        d.construct_midpoint(g.midpoint(S, pt), lbl)
    Ap, Bp, Cp, Dp = g.midpoint(S, A), g.midpoint(S, B), g.midpoint(S, C), g.midpoint(S, D)
    for u, v in [(Ap, Bp), (Bp, Cp), (Cp, Dp), (Dp, Ap)]:
        d.construct_segment(u, v); d.style(color="blue", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch02_s44_ex02.png")
    d.drag_vertex(S, [(560, 680), (460, 960), (500, 820)], step_dur=0.55)
    d.finish_problem("sketches/ch02/s44_ex02_homothetic_parallelogram.gsp")


# §44 Ex. 3: Parallels through A', B' to AM, BM meet at homologous point M' (M, M', S collinear!)
def build_s44_03(d: GSPDriver) -> None:
    d.begin_problem("videos/ch02_s44_ex03_homologous_point_parallels.mp4")
    S = (540, 840)
    A, B, M = (900, 640), (960, 960), (1120, 740)
    d.add_point(S, "S"); d.add_point(A, "A"); d.add_point(B, "B"); d.add_point(M, "M")
    d.construct_ray(S, A); d.style(color="sky", pattern="dashed", weight="thin")
    d.construct_ray(S, B); d.style(color="sky", pattern="dashed", weight="thin")
    d.construct_segment(A, B); d.construct_segment(A, M); d.construct_segment(B, M)

    Ap = g.lerp(S, A, 1.55)
    d.add_point(Ap, "A'")
    d.construct_parallel(Ap, g.midpoint(A, B))
    Bp = g.lerp(S, B, 1.55)
    d.construct_intersection(g.midpoint(Ap, Bp), g.lerp(B, Bp, 0.5), "B'")

    d.construct_parallel(Ap, g.midpoint(A, M)); d.style(color="green", pattern="dashed", weight="medium")
    d.construct_parallel(Bp, g.midpoint(B, M)); d.style(color="green", pattern="dashed", weight="medium")
    Mp = g.lerp(S, M, 1.55)
    d.construct_intersection(g.midpoint(Ap, Mp), g.midpoint(Bp, Mp), "M'")

    # Verify collinearity: line S M passes dead-center through M'!
    d.construct_line(S, M); d.style(color="red", pattern="solid", weight="thick")
    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch02_s44_ex03.png")
    d.drag_vertex(M, [(1180, 680), (1060, 860), (1120, 740)], step_dur=0.55)
    d.finish_problem("sketches/ch02/s44_ex03_homologous_point_parallels.gsp")


# §44 Ex. 4: Homothetic triangles have homologous circumcenters O, O' & orthocenters H, H'!
def build_s44_04(d: GSPDriver) -> None:
    d.begin_problem("videos/ch02_s44_ex04_homothetic_centers.mp4")
    S = (460, 860)
    A, B, C = (1040, 560), (880, 1020), (1440, 960)
    d.add_point(S, "S"); d.add_point(A, "A"); d.add_point(B, "B"); d.add_point(C, "C")
    r.draw_triangle(d, A, B, C, color="black", weight="thick")

    # Homothecy (S, 1/2) via midpoints A', B', C'
    Ap, Bp, Cp = g.midpoint(S, A), g.midpoint(S, B), g.midpoint(S, C)
    for pt, mpt, lbl in [(A, Ap, "A'"), (B, Bp, "B'"), (C, Cp, "C'")]:
        d.construct_segment(S, pt); d.style(color="sky", pattern="dashed", weight="thin")
        d.construct_midpoint(mpt, lbl)
    r.draw_triangle(d, Ap, Bp, Cp, color="blue", weight="thick")

    # Circumcircles & Orthocenters of BOTH triangles via Custom Tools!
    d.invoke_tool("Circumcircle", A, B, C)
    d.invoke_tool("Circumcircle", Ap, Bp, Cp)
    d.invoke_tool("Orthocenter", A, B, C)
    d.invoke_tool("Orthocenter", Ap, Bp, Cp)
    O = g.circumcircle(A, B, C).center
    H = g.orthocenter(A, B, C)

    # Rays S-O and S-H pass dead-center through O' and H'!
    d.construct_line(S, O); d.style(color="red", pattern="solid", weight="medium")
    d.construct_line(S, H); d.style(color="green", pattern="solid", weight="medium")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch02_s44_ex04.png")
    d.drag_vertex(A, [(1120, 580), (980, 540), (1040, 560)], step_dur=0.55)
    d.finish_problem("sketches/ch02/s44_ex04_homothetic_centers.gsp")


# §44 Ex. 6: Triangle ABC given A, a - b, a - c (Twin of §44 Problem using §43 homothecy!)
def build_s44_06(d: GSPDriver) -> None:
    d.begin_problem("videos/ch02_s44_ex06_tri_A_diffs.mp4")
    # Put D on ray BA past A (AD = a - c = 110) and E on ray CA past A (AE = a - b = 150) -> <DAE = A = 68 deg!
    # Wait: in tri ABC, a > b and a > c (so <A is largest, say A = 84 deg!).
    # Build tri DAE: AD = 110, AE = 150, <DAE = 84 deg; we want B on ray D->A past A and C on ray E->A past A
    # such that DB = BC = CE (= a)!
    # By §43 homothecy from D: build quad D A F G with DA = AF = FG (F on (A, D), G on ray D->E? Wait: F || BC, G || EC):
    # Specifically on ray D->A lay off A; on ray E->D? Let's apply §43 directly to angle <A with D, E:
    # Let D' = D, E' = E. On line E->A lay off L with EL = DA (so L is past A if needed, or between E and A: EL = AD = 110!).
    # Parallel through L to DE meets circle (A, AD) at F (so AF = AD = FG || AE? Check: in §43, B=D, C=E, A=A!
    # Wait: in §43 Fig. 29: we want B in segment AD? No, here A is BETWEEN D and B, and A is BETWEEN E and C!
    # Let's verify algebraically! B = D + t*(A-D) (t > 1), C = E + s*(A-E) (s > 1) with DB = BC = CE!
    # Let F = D + (1/t)*(C - D)? Wait: scale quad D B C E from D by 1/t (mapping B -> A)!
    # Then: D -> D, B -> A, C -> F (with AF || BC and AF = DA!), E -> G (on ray D->E with FG || EC and FG = DA!!)!
    # Wait: G is on ray D->E, and F = G + (E->C direction) * DA! Since E->C is ray E->A, vector G->F is PARALLEL TO E->A of length DA!
    # So construct L on ray E->A (from E toward A) with EL = DA (= 110), draw parallel through L to DE ->
    # it is the locus of F with vector(G->F) = vector(E->L) (length DA, parallel to E->A)!
    # Intersect that parallel with circle (A, D) to get F (with AF = DA and F on the B-C side past A)!
    # Then ray D->F meets ray E->A (past A!) at EXACT vertex C!! And parallel through C to AF meets ray D->A at EXACT vertex B!!
    # CHECK THAT!!
    # Scale (D, A, F, G) from D by t = DC/DF: D->D, A->B (on ray DA), F->C (on ray DF n ray EA), G->E (since GF || EA and C is on EA)!
    # Since DA = AF = FG, scaling gives DB = BC = CE!! AND A lies between D, B and between E, C so DB - AB = DA = a-c, CE - AC = EA = a-b!!
    d1, d2, seg_dc, ldc = r.add_given_segment(d, (220, 200), (330, 200))  # a-c = 110
    e1, e2, seg_db, ldb = r.add_given_segment(d, (220, 260), (370, 260))  # a-b = 150
    vA, ap1, ap2 = r.add_given_angle(d, (880, 320), len_ray=110, deg1=0, deg2=-84, label="A0")

    A, X = (920, 680), (500, 680)  # ray A->D goes LEFT so B goes RIGHT (past A)!
    d.add_point(A, "A"); d.add_point(X)
    D = r.lay_off_on_ray(d, A, X, seg_dc, ldc, label="D", hide_ray=True, hide_dir_pt=True)
    d.construct_line(D, A); d.style(color="sky", pattern="dashed", weight="thin")
    ray_ae = r.copy_angle_to_ray(d, vA, ap1, ap2, A, D, same_orientation=False, ray_dst_exists=True)
    ux, uy = ray_ae.direction()
    E = r.lay_off_on_ray(d, A, (A[0] + ux * 200, A[1] + uy * 200), seg_db, ldb, label="E",
                         hide_ray=True, hide_dir_pt=False, ray_already_exists=True)
    d.construct_line(E, A); d.style(color="sky", pattern="dashed", weight="thin")
    d.construct_segment(D, E); d.style(color="sky", pattern="dashed", weight="thin")

    # L on line E -> A with EL = DA (= ldc) via circle(E, seg_dc) n line(E, A)!
    d.construct_circle_by_radius(E, seg_dc)
    c_el = g.Circle(E, ldc)
    l_pts = g.line_circle_intersect(g.Line(E, A), c_el)
    L = l_pts[0] if g.dist(l_pts[0], A) < g.dist(l_pts[1], A) else l_pts[1]
    L_other = l_pts[1] if L == l_pts[0] else l_pts[0]
    cel_pt = g.pick_safe_click_on_circle(c_el, [A, D, E, L, L_other], bounds=BOUNDS)
    d.construct_intersection(cel_pt, g.pick_safe_click_on_line(g.Line(E, A), [A, D, E, L, L_other], bounds=BOUNDS))
    d.label_point(L, "L"); d.select_objects(cel_pt, L_other); d.hide_selected()
    d.construct_parallel(L, g.midpoint(D, E)); d.style(color="green", pattern="dashed", weight="medium")
    par_l = g.parallel_line(L, g.Line(D, E))
    d.construct_circle(A, D); d.style(color="green", pattern="dashed", weight="medium")
    c_ad = g.Circle(A, ldc)
    f_pts = g.line_circle_intersect(par_l, c_ad)
    # Pick F so ray D -> F meets ray E -> A PAST A (larger x/y)!
    F = f_pts[0] if f_pts[0][0] > f_pts[1][0] else f_pts[1]
    F_other = f_pts[1] if F == f_pts[0] else f_pts[0]
    avoid = [A, D, E, L, F, F_other]
    d.construct_intersection(g.pick_safe_click_on_line(par_l, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_ad, avoid, bounds=BOUNDS))
    d.label_point(F, "F"); d.select_objects(F_other); d.hide_selected()

    # Line DF meets line EA at C; parallel through C to AF meets line DA at B!
    d.construct_line(D, F); d.style(color="sky", pattern="dashed", weight="thin")
    l_df = g.Line(D, F)
    C = g.line_line_intersect(l_df, g.Line(E, A))
    d.construct_intersection(g.pick_safe_click_on_line(l_df, avoid + [C], bounds=BOUNDS),
                             g.pick_safe_click_on_line(g.Line(E, A), avoid + [C], bounds=BOUNDS), "C")
    d.construct_segment(A, F)
    d.construct_parallel(C, g.midpoint(A, F)); d.style(color="sky", pattern="dashed", weight="thin")
    par_c = g.parallel_line(C, g.Line(A, F))
    B = g.line_line_intersect(par_c, g.Line(D, A))
    d.construct_intersection(g.midpoint(C, B), (B[0] + 100, B[1]), "B")

    r.draw_triangle(d, A, B, C, color="blue", weight="thick")
    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch02_s44_ex06.png")
    d.drag_vertex(d2, [(355, 200), (305, 200), (330, 200)], step_dur=0.55)
    d.finish_problem("sketches/ch02/s44_ex06_tri_A_diffs.gsp")


# §44 Ex. 7: Triangle ABC given A, a + b, a - c (Homothecy from D: AD = a-c, AE = a+b, <DAE = 180 - A!)
def build_s44_07(d: GSPDriver) -> None:
    d.begin_problem("videos/ch02_s44_ex07_tri_A_sum_diff.mp4")
    # In tri ABC with b < a < ... wait: a > c (so a-c > 0):
    # D on ray BA past A with AD = a - c (= 110); E on ray AC past C with AE = a + b (= 420), <DAE = 180 - A!
    # Wait: B lies on ray D->A past A (DB = a), C lies on segment AE (CE = a), so DB = BC = CE = a!
    # Scale (D, B, C, E) from D so B -> A: A -> A, C -> F (AF = DA = 110), E -> G (on DE, vector G->F = parallel to E->A of len DA)!
    # EXACT SAME 4-STEP CONSTRUCTION AS §44 Ex. 6, just with L on segment E->A (from E toward A, len DA)!
    d1, d2, seg_dc, ldc = r.add_given_segment(d, (220, 200), (330, 200))  # a-c = 110
    s1, s2, seg_sb, lsb = r.add_given_segment(d, (220, 260), (620, 260))  # a+b = 400
    vA, ap1, ap2 = r.add_given_angle(d, (880, 320), len_ray=110, deg1=0, deg2=-58, label="A0")

    A, Xr = (860, 880), (1560, 880)
    d.add_point(A, "A"); d.add_point(Xr)
    d.construct_line(A, Xr); d.style(color="sky", pattern="dashed", weight="thin")
    # D on LEFT of A (AD = a - c) -> B will lie on RIGHT of A!
    D = r.lay_off_on_ray(d, A, (500, 880), seg_dc, ldc, label="D", hide_ray=True, hide_dir_pt=True)
    # Ray AE at angle A above A->Xr (so <DAE = 180 - A, and C will lie on segment AE!)
    ray_ae = r.copy_angle_to_ray(d, vA, ap1, ap2, A, Xr, same_orientation=True, ray_dst_exists=True)
    ux, uy = ray_ae.direction()
    E = r.lay_off_on_ray(d, A, (A[0] + ux * 200, A[1] + uy * 200), seg_sb, lsb, label="E",
                         hide_ray=False, hide_dir_pt=False, ray_already_exists=True)
    d.construct_segment(D, E); d.style(color="sky", pattern="dashed", weight="thin")

    # L on ray A -> E with EL = DA (= 110) via circle(E, seg_dc) n ray_ae!
    d.construct_circle_by_radius(E, seg_dc)
    c_el = g.Circle(E, ldc)
    l_pts = g.line_circle_intersect(g.Line(A, E), c_el)
    L = l_pts[0] if g.dist(l_pts[0], A) < g.dist(l_pts[1], A) else l_pts[1]
    L_other = l_pts[1] if L == l_pts[0] else l_pts[0]
    cel_pt = g.pick_safe_click_on_circle(c_el, [A, D, E, L, L_other], bounds=BOUNDS)
    d.construct_intersection(cel_pt, g.lerp(A, E, 0.25))
    d.label_point(L, "L"); d.select_objects(cel_pt, L_other); d.hide_selected()
    d.construct_parallel(L, g.midpoint(D, E)); d.style(color="green", pattern="dashed", weight="medium")
    par_l = g.parallel_line(L, g.Line(D, E))
    d.construct_circle(A, D); d.style(color="green", pattern="dashed", weight="medium")
    c_ad = g.Circle(A, ldc)
    f_pts = g.line_circle_intersect(par_l, c_ad)
    # Pick F to the right/above A so line DF meets segment AE at C!
    F = f_pts[0] if f_pts[0][0] > f_pts[1][0] else f_pts[1]
    F_other = f_pts[1] if F == f_pts[0] else f_pts[0]
    avoid = [A, Xr, D, E, L, F, F_other]
    d.construct_intersection(g.pick_safe_click_on_line(par_l, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_ad, avoid, bounds=BOUNDS))
    d.label_point(F, "F"); d.select_objects(F_other, Xr); d.hide_selected()

    d.construct_line(D, F); d.style(color="sky", pattern="dashed", weight="thin")
    l_df = g.Line(D, F)
    C = g.line_line_intersect(l_df, g.Line(A, E))
    d.construct_intersection(g.pick_safe_click_on_line(l_df, avoid + [C], bounds=BOUNDS),
                             g.lerp(A, E, 0.25), "C")
    d.construct_segment(A, F)
    d.construct_parallel(C, g.midpoint(A, F)); d.style(color="sky", pattern="dashed", weight="thin")
    par_c = g.parallel_line(C, g.Line(A, F))
    B = g.line_line_intersect(par_c, g.Line(A, D))
    d.construct_intersection(g.midpoint(C, B), (B[0] + 100, B[1]), "B")

    r.draw_triangle(d, A, B, C, color="blue", weight="thick")
    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch02_s44_ex07.png")
    d.drag_vertex(d2, [(355, 200), (305, 200), (330, 200)], step_dur=0.55)
    d.finish_problem("sketches/ch02/s44_ex07_tri_A_sum_diff.gsp")


# §44 Ex. 8: Parallel to base of trapezoid trisected by diagonals! (AP : PB = 2 AD : BC!)
def build_s44_08(d: GSPDriver) -> None:
    d.begin_problem("videos/ch02_s44_ex08_trapezoid_trisected_parallel.mp4")
    B, C, A = (600, 1020), (1400, 1020), (800, 580)
    d.add_point(A, "A"); d.add_point(B, "B"); d.add_point(C, "C")
    d.construct_segment(B, C); d.construct_segment(A, B)
    d.construct_parallel(A, g.midpoint(B, C))
    D = (1120, 580)  # AD = 320, BC = 800
    d.add_point(D, "D")  # snaps onto parallel!
    d.construct_segment(A, D); d.construct_segment(C, D)
    for u, v in [(A, B), (B, C), (C, D), (D, A)]:
        d.construct_segment(u, v); d.style(color="black", pattern="solid", weight="thick")
    d.construct_segment(A, C); d.style(color="green", pattern="dashed", weight="medium")
    d.construct_segment(B, D); d.style(color="green", pattern="dashed", weight="medium")

    # Divide AB at P in ratio AP : PB = AD : (BC/2) (wait: 2 AD : BC = AD : (BC/2) -> lower solution,
    # and AD : 2 BC = (AD/2) : BC -> upper solution! Using AD : (BC/2) keeps all circles <= 400!)
    Mbc = g.midpoint(B, C); d.construct_midpoint(Mbc)
    d.construct_segment(B, Mbc); half_bc = g.midpoint(B, Mbc)
    lad, lhbc = g.dist(A, D), g.dist(B, Mbc)

    # Auxiliary ray from A going left-down? Better: along AD produced to right: A-D = AD, D-K = BC/2 -> join K-B, par through D!
    X = (1760, 580); d.add_point(X)
    K = r.lay_off_on_ray(d, D, X, half_bc, lhbc, label="K", hide_ray=True, hide_dir_pt=True)
    d.construct_segment(K, B); d.style(color="sky", pattern="dashed", weight="thin")
    d.construct_parallel(D, g.midpoint(K, B)); d.style(color="sky", pattern="dashed", weight="thin")
    par_d = g.parallel_line(D, g.Line(K, B))
    P = g.line_line_intersect(par_d, g.Line(A, B))
    d.construct_intersection(g.midpoint(D, P), g.lerp(A, B, 0.2), "P")

    # Parallel through P to BC meets BD, AC, CD at V, U, Q with PV == VU == UQ!
    d.construct_parallel(P, g.lerp(B, C, 0.75)); d.style(color="blue", pattern="solid", weight="thick")
    par_p = g.parallel_line(P, g.Line(B, C))
    V = g.line_line_intersect(par_p, g.Line(B, D))
    U = g.line_line_intersect(par_p, g.Line(A, C))
    Q = g.line_line_intersect(par_p, g.Line(C, D))
    d.construct_intersection(g.lerp(P, V, 0.5), g.lerp(B, D, 0.85), "V")
    d.construct_intersection(g.lerp(V, U, 0.5), g.lerp(A, C, 0.85), "U")
    d.construct_intersection(g.lerp(U, Q, 0.5), g.lerp(C, D, 0.85), "Q")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch02_s44_ex08.png")
    d.drag_vertex(D, [(1200, 580), (1040, 580), (1120, 580)], step_dur=0.55)
    d.finish_problem("sketches/ch02/s44_ex08_trapezoid_trisected_parallel.gsp")


# §44 Ex. 9: In circle (O, R) draw chord MN trisected by two given radii OA, OB!
def build_s44_09(d: GSPDriver) -> None:
    d.begin_problem("videos/ch02_s44_ex09_chord_trisected_radii.mp4")
    O = (980, 880)
    A = (980 + 280 * math.cos(math.radians(-115)), 880 + 280 * math.sin(math.radians(-115)))
    B = (980 + 280 * math.cos(math.radians(-65)), 880 + 280 * math.sin(math.radians(-65)))
    d.add_point(O, "O"); d.add_point(A, "A"); d.add_point(B, "B")
    c_o = g.Circle(O, 280.0)
    d.construct_circle(O, A); d.style(color="black", pattern="solid", weight="thick")
    d.construct_segment(O, A); d.style(color="black", pattern="solid", weight="medium")
    d.construct_segment(O, B); d.style(color="black", pattern="solid", weight="medium")

    # Trial segment U'V' = AB (perp to angle bisector of <AOB); reflect V' across U' -> M' and U' across V' -> N'!
    d.construct_segment(A, B); d.style(color="sky", pattern="dashed", weight="thin")
    Mp = r.reflect_point_across_point(d, B, A, label="M'")
    Np = r.reflect_point_across_point(d, A, B, label="N'")

    # Rays O->M' and O->N' meet (O) at EXACT chord endpoints M, N (homothecy from O)!
    d.construct_line(O, Mp); d.style(color="green", pattern="dashed", weight="medium")
    d.construct_line(O, Np); d.style(color="green", pattern="dashed", weight="medium")
    l_om, l_on = g.Line(O, Mp), g.Line(O, Np)
    m_pts = g.line_circle_intersect(l_om, c_o)
    M = m_pts[0] if m_pts[0][1] < m_pts[1][1] else m_pts[1]
    n_pts = g.line_circle_intersect(l_on, c_o)
    N = n_pts[0] if n_pts[0][1] < n_pts[1][1] else n_pts[1]
    avoid = [O, A, B, Mp, Np, M, N]
    d.construct_intersection(g.pick_safe_click_on_line(l_om, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_o, avoid, bounds=BOUNDS), "M")
    d.construct_intersection(g.pick_safe_click_on_line(l_on, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_o, avoid, bounds=BOUNDS), "N")

    d.construct_segment(M, N); d.style(color="blue", pattern="solid", weight="thick")
    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch02_s44_ex09.png")
    d.drag_vertex(B, [c_o.point_at_angle(-55), c_o.point_at_angle(-75), B], step_dur=0.55)
    d.finish_problem("sketches/ch02/s44_ex09_chord_trisected_radii.gsp")


# §44 Ex. 10: Triangle ABC given median ma and angles alpha, beta it makes with AB, AC!
# (Double median A-Ma to A' -> ASA tri A B A' with <BAA'=alpha, <BA'A=beta -> C = reflect(B, Ma)!)
def build_s44_10(d: GSPDriver) -> None:
    d.begin_problem("videos/ch02_s44_ex10_tri_median_two_angles.mp4")
    m1, m2, seg_m, lm = r.add_given_segment(d, (220, 200), (440, 200))  # ma = 220 -> 2 ma = 440
    v1, a1, a2 = r.add_given_angle(d, (720, 310), len_ray=110, deg1=0, deg2=-34, label="a0")
    v2, b1, b2 = r.add_given_angle(d, (1080, 310), len_ray=110, deg1=0, deg2=-28, label="b0")

    A, X = (740, 960), (1560, 960)
    d.add_point(A, "A"); d.add_point(X)
    Ma = r.lay_off_on_ray(d, A, X, seg_m, lm, label="Ma", hide_ray=True, hide_dir_pt=True)
    Ap = r.reflect_point_across_point(d, A, Ma, label="A'")
    d.construct_segment(A, Ap); d.style(color="red", pattern="dashed", weight="medium")

    ray_ab = r.copy_angle_to_ray(d, v1, a1, a2, A, Ap, same_orientation=True, ray_dst_exists=True)
    ray_apb = r.copy_angle_to_ray(d, v2, b1, b2, Ap, A, same_orientation=False, ray_dst_exists=True)
    B = g.line_line_intersect(ray_ab, ray_apb)
    d.construct_intersection(g.midpoint(A, B), g.midpoint(Ap, B), "B")
    C = r.reflect_point_across_point(d, B, Ma, label="C")

    r.draw_triangle(d, A, B, C, color="blue", weight="thick")
    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch02_s44_ex10.png")
    d.drag_vertex(m2, [(475, 200), (400, 200), (440, 200)], step_dur=0.55)
    d.finish_problem("sketches/ch02/s44_ex10_tri_median_two_angles.gsp")


# §44 Ex. 11: Through P draw line so segments AB, BC cut by 3 concurrent lines have given ratio p : q!
def build_s44_11(d: GSPDriver) -> None:
    d.begin_problem("videos/ch02_s44_ex11_line_three_concurrent_ratio.mp4")
    # Ratio p:q = 1:2 (homothecy H(B0, -2) of l1 meets l3 at C0 -> parallel through P!)
    O = (680, 440)
    L1, L2, L3 = (460, 1140), (960, 1140), (1460, 1140)
    P = (1180, 860)
    d.add_point(O, "O"); d.add_point(L1); d.add_point(L2); d.add_point(L3); d.add_point(P, "P")
    d.construct_ray(O, L1); d.style(color="black", pattern="solid", weight="thick")
    d.construct_ray(O, L2); d.style(color="black", pattern="solid", weight="thick")
    d.construct_ray(O, L3); d.style(color="black", pattern="solid", weight="thick")
    l1, l2, l3 = g.Line(O, L1), g.Line(O, L2), g.Line(O, L3)

    # Pick trial B0 on l2; map l1 by H(B0, -1) (1:1 ratio? Let's do 1:2: reflect O across B0 -> O1, reflect B0 across O1?
    # Better: O' = B0 + (-2)*(O - B0) = reflect(reflect(O, B0), ...): O1 = reflect(O, B0), O2 = reflect(B0, O1) -> B0 O2 = -2 B0 O!)
    B0 = g.lerp(O, L2, 0.42)
    d.add_point(B0, "B0")
    O1 = r.reflect_point_across_point(d, O, B0)
    O2 = r.reflect_point_across_point(d, B0, O1)
    d.construct_parallel(O2, g.lerp(O, L1, 0.5)); d.style(color="green", pattern="dashed", weight="medium")
    l1_hom = g.parallel_line(O2, l1)
    C0 = g.line_line_intersect(l1_hom, l3)
    d.construct_intersection(g.pick_safe_click_on_line(l1_hom, [O, B0, O1, O2, C0], bounds=BOUNDS),
                             g.lerp(O, L3, 0.85), "C0")
    d.construct_line(B0, C0); d.style(color="green", pattern="dashed", weight="medium")
    d.select_objects(O1, O2); d.hide_selected()

    # Parallel through P to B0 C0 is the exact required line!
    d.construct_parallel(P, g.midpoint(B0, C0)); d.style(color="blue", pattern="solid", weight="thick")
    l_ans = g.parallel_line(P, g.Line(B0, C0))
    A = g.line_line_intersect(l_ans, l1)
    B = g.line_line_intersect(l_ans, l2)
    C = g.line_line_intersect(l_ans, l3)
    d.construct_intersection(g.midpoint(A, B), g.lerp(O, L1, 0.3), "A")
    d.construct_intersection(g.midpoint(B, C), g.lerp(O, L2, 0.85), "B")
    d.construct_intersection(g.midpoint(P, C), g.lerp(O, L3, 0.3), "C")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch02_s44_ex11.png")
    d.drag_vertex(P, [(1240, 800), (1100, 920), (1180, 860)], step_dur=0.55)
    d.finish_problem("sketches/ch02/s44_ex11_line_three_concurrent_ratio.gsp")


# §44 Ex. 12: Three concurrent lines + 4th line l4 -> secant with segments AB:BC:CD = 1:2:1!
def build_s44_12(d: GSPDriver) -> None:
    d.begin_problem("videos/ch02_s44_ex12_secant_four_lines_ratios.mp4")
    O = (680, 400)
    L1, L2, L3 = (480, 1140), (880, 1140), (1280, 1140)
    U4, V4 = (1520, 480), (1440, 1140)
    d.add_point(O, "O"); d.add_point(L1); d.add_point(L2); d.add_point(L3); d.add_point(U4); d.add_point(V4)
    for pt in [L1, L2, L3]:
        d.construct_ray(O, pt); d.style(color="black", pattern="solid", weight="thick")
    d.construct_line(U4, V4); d.style(color="red", pattern="solid", weight="thick")
    l1, l2, l3, l4 = g.Line(O, L1), g.Line(O, L2), g.Line(O, L3), g.Line(U4, V4)

    # Step 1: Trial line with A0 B0 : B0 C0 = 1 : 2 via H(B0, -2)(l1) n l3 = C0!
    B0 = g.lerp(O, L2, 0.42); d.add_point(B0, "B0")
    O1 = r.reflect_point_across_point(d, O, B0)
    O2 = r.reflect_point_across_point(d, B0, O1)
    d.construct_parallel(O2, g.lerp(O, L1, 0.5))
    l1_hom = g.parallel_line(O2, l1)
    C0 = g.line_line_intersect(l1_hom, l3)
    d.construct_intersection(g.pick_safe_click_on_line(l1_hom, [O, B0, O1, O2, C0], bounds=BOUNDS),
                             g.lerp(O, L3, 0.85), "C0")
    d.construct_line(B0, C0); d.style(color="green", pattern="dashed", weight="medium")
    l_tr = g.Line(B0, C0)
    A0 = g.line_line_intersect(l_tr, l1)
    d.construct_intersection(g.pick_safe_click_on_line(l_tr, [B0, C0, A0], bounds=BOUNDS), g.lerp(O, L1, 0.3), "A0")
    d.select_objects(O1, O2); d.hide_selected()

    # Step 2: D0 on ray B0->C0 with C0 D0 = A0 B0 (so A0B0 : B0C0 : C0D0 = 1:2:1)!
    d.construct_segment(A0, B0)
    D0 = r.lay_off_on_ray(d, C0, (C0[0] + (C0[0] - B0[0]), C0[1] + (C0[1] - B0[1])), g.midpoint(A0, B0), g.dist(A0, B0),
                          label="D0", hide_ray=True, hide_dir_pt=False, ray_already_exists=False)
    # Step 3: Ray O->D0 meets l4 at EXACT D -> parallel through D to B0 C0!
    d.construct_line(O, D0); d.style(color="sky", pattern="dashed", weight="thin")
    l_od = g.Line(O, D0)
    D = g.line_line_intersect(l_od, l4)
    d.construct_intersection(g.pick_safe_click_on_line(l_od, [O, D0, D], bounds=BOUNDS),
                             g.pick_safe_click_on_line(l4, [U4, V4, D], bounds=BOUNDS), "D")
    d.construct_parallel(D, g.midpoint(B0, C0)); d.style(color="blue", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch02_s44_ex12.png")
    d.drag_vertex(U4, [(1580, 480), (1460, 480), (1520, 480)], step_dur=0.55)
    d.finish_problem("sketches/ch02/s44_ex12_secant_four_lines_ratios.gsp")


# §46 Ex. 1: In tri ABC inscribe tri DEF with sides parallel to internal angle bisectors of ABC!
def build_s46_01(d: GSPDriver) -> None:
    d.begin_problem("videos/ch02_s46_ex01_inscribe_tri_bisectors.mp4")
    A, B, C = (940, 440), (620, 1080), (1420, 1080)
    d.add_point(A, "A"); d.add_point(B, "B"); d.add_point(C, "C")
    r.draw_triangle(d, A, B, C, color="black", weight="thick")

    d.construct_angle_bisector(B, A, C); d.style(color="sky", pattern="dashed", weight="thin")
    d.construct_angle_bisector(A, B, C); d.style(color="sky", pattern="dashed", weight="thin")
    d.construct_angle_bisector(A, C, B); d.style(color="sky", pattern="dashed", weight="thin")
    ba, bb, bc = g.angle_bisector(B, A, C), g.angle_bisector(A, B, C), g.angle_bisector(A, C, B)

    # Trial tri D'E'F' with E' on AC, F' on AB: E'F' || bb, E'D' || ba, F'D' || bc (interior solution!)
    Fp = g.lerp(A, B, 0.42); d.add_point(Fp, "F'")
    d.construct_parallel(Fp, g.pick_safe_click_on_line(bb, [A, B, C], bounds=BOUNDS))
    par_ef = g.parallel_line(Fp, bb)
    Ep = g.line_line_intersect(par_ef, g.Line(A, C))
    d.construct_intersection(g.midpoint(Fp, Ep), g.lerp(A, C, 0.2), "E'")
    d.construct_parallel(Ep, g.pick_safe_click_on_line(ba, [A, B, C], bounds=BOUNDS))
    d.construct_parallel(Fp, g.pick_safe_click_on_line(bc, [A, B, C], bounds=BOUNDS))
    par_ed, par_fd = g.parallel_line(Ep, ba), g.parallel_line(Fp, bc)
    Dp = g.line_line_intersect(par_ed, par_fd)
    avoid = [A, B, C, Fp, Ep, Dp]
    d.construct_intersection(g.pick_safe_click_on_line(par_ed, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_line(par_fd, avoid, bounds=BOUNDS), "D'")
    r.draw_triangle(d, Dp, Ep, Fp, color="green", weight="medium")

    # Ray A -> D' meets BC at D -> parallels complete exact inscribed tri DEF!
    d.construct_line(A, Dp); d.style(color="red", pattern="dashed", weight="medium")
    l_ad = g.Line(A, Dp)
    D = g.line_line_intersect(l_ad, g.Line(B, C))
    d.construct_intersection(g.pick_safe_click_on_line(l_ad, avoid + [D], bounds=BOUNDS), g.lerp(B, C, 0.8), "D")
    d.construct_parallel(D, g.midpoint(Dp, Ep)); d.construct_parallel(D, g.midpoint(Dp, Fp))
    E = g.line_line_intersect(g.parallel_line(D, g.Line(Dp, Ep)), g.Line(A, C))
    F = g.line_line_intersect(g.parallel_line(D, g.Line(Dp, Fp)), g.Line(A, B))
    d.construct_intersection(g.midpoint(D, E), g.lerp(A, C, 0.8), "E")
    d.construct_intersection(g.midpoint(D, F), g.lerp(A, B, 0.8), "F")

    r.draw_triangle(d, D, E, F, color="blue", weight="thick")
    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch02_s46_ex01.png")
    d.drag_vertex(A, [(1020, 480), (860, 440), (940, 440)], step_dur=0.55)
    d.finish_problem("sketches/ch02/s46_ex01_inscribe_tri_bisectors.gsp")


# §46 Ex. 2: In tri ABC inscribe tri DEF with sides perpendicular to sides of ABC!
def build_s46_02(d: GSPDriver) -> None:
    d.begin_problem("videos/ch02_s46_ex02_inscribe_tri_perps.mp4")
    A, B, C = (940, 440), (620, 1080), (1420, 1080)
    d.add_point(A, "A"); d.add_point(B, "B"); d.add_point(C, "C")
    r.draw_triangle(d, A, B, C, color="black", weight="thick")

    # Trial tri D'E'F': F' on AB, E'F' perp AB, E'D' perp AC, F'D' perp BC (interior solution!)
    Fp = g.lerp(A, B, 0.45); d.add_point(Fp, "F'")
    d.construct_perp(Fp, g.lerp(A, B, 0.8))
    p_ef = g.perp_line(Fp, g.Line(A, B))
    Ep = g.line_line_intersect(p_ef, g.Line(A, C))
    d.construct_intersection(g.midpoint(Fp, Ep), g.lerp(A, C, 0.2), "E'")
    d.construct_perp(Ep, g.lerp(A, C, 0.8))
    d.construct_perp(Fp, g.lerp(B, C, 0.5))
    p_ed, p_fd = g.perp_line(Ep, g.Line(A, C)), g.perp_line(Fp, g.Line(B, C))
    Dp = g.line_line_intersect(p_ed, p_fd)
    avoid = [A, B, C, Fp, Ep, Dp]
    d.construct_intersection(g.pick_safe_click_on_line(p_ed, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_line(p_fd, avoid, bounds=BOUNDS), "D'")
    r.draw_triangle(d, Dp, Ep, Fp, color="green", weight="medium")

    d.construct_line(A, Dp); d.style(color="red", pattern="dashed", weight="medium")
    l_ad = g.Line(A, Dp)
    D = g.line_line_intersect(l_ad, g.Line(B, C))
    d.construct_intersection(g.pick_safe_click_on_line(l_ad, avoid + [D], bounds=BOUNDS), g.lerp(B, C, 0.85), "D")
    d.construct_parallel(D, g.midpoint(Dp, Ep)); d.construct_parallel(D, g.midpoint(Dp, Fp))
    E = g.line_line_intersect(g.parallel_line(D, g.Line(Dp, Ep)), g.Line(A, C))
    F = g.line_line_intersect(g.parallel_line(D, g.Line(Dp, Fp)), g.Line(A, B))
    d.construct_intersection(g.midpoint(D, E), g.lerp(A, C, 0.85), "E")
    d.construct_intersection(g.midpoint(D, F), g.lerp(A, B, 0.85), "F")

    r.draw_triangle(d, D, E, F, color="blue", weight="thick")
    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch02_s46_ex02.png")
    d.drag_vertex(A, [(1020, 480), (860, 440), (940, 440)], step_dur=0.55)
    d.finish_problem("sketches/ch02/s46_ex02_inscribe_tri_perps.gsp")


# §46 Ex. 4: In tri ABC inscribe a rectangle similar to a given rectangle (width p : height q)!
def build_s46_04(d: GSPDriver) -> None:
    d.begin_problem("videos/ch02_s46_ex04_inscribe_rectangle_similar.mp4")
    p1, p2, seg_p, lp = r.add_given_segment(d, (220, 200), (460, 200))  # width p = 240
    q1, q2, seg_q, lq = r.add_given_segment(d, (220, 260), (360, 260))  # height q = 140

    A, B, C = (940, 440), (620, 1080), (1440, 1080)
    d.add_point(A, "A"); d.add_point(B, "B"); d.add_point(C, "C")
    r.draw_triangle(d, A, B, C, color="black", weight="thick")

    # Trial rectangle D'E'F'G' with D' on AB, G' on BC, width p (horizontal), height q (vertical)!
    Dp = g.lerp(A, B, 0.55); d.add_point(Dp, "D'")
    Ep = r.lay_off_on_ray(d, Dp, (Dp[0] + 400, Dp[1]), seg_p, lp, label="E'", hide_ray=True, hide_dir_pt=True)
    # Wait: even cleaner: put trial rectangle on base BC starting at D' on AB -> drop perp to G' on BC, lay off q up?
    # Better: D' on AB, drop perp to G' on BC? No, if D' is fixed on AB, height D'G' is fixed; we need width/height = p/q!
    # Easiest: start with F' on BC! Lay off F'G' = p along BC, erect perps of height q to E', D' -> move via homothecy from B!
    # Put G' = B! Wait: G' = B, F' on BC with BF' = p, erect perps of height q -> D' above B, E' above F' -> NO, D' isn't on AB!
    # Start on AB: pick D' on AB, drop perp to G' on BC? No: start with D' = B? Wait — use §46 Fig. 32!!
    # In §46 Fig. 32: draw ANY horizontal segment D'E' (D' on AB, E' on AC) -> height = (q/p) * D'E' downward!
    # EVEN BETTER: pick G' on BC, erect perp to AB at D' (height h'), lay off width (p/q) * h'? No, start with height = q!
    # Draw parallel to BC at height q above BC -> meets AB at D'!! Lay off D'E' = p parallel to BC -> drop perps to G', F' on BC!
    # THEN D' IS ON AB, G', F' ARE ON BC, AND ONLY E' NEEDS TO HIT AC -> HOMOTHECY FROM B MAPS E' TO E ON AC!!
    # OH!! MY!! GOD!! ONE PARALLEL AT HEIGHT q + ONE RAY B -> E'!!
    d.select_objects(Dp, Ep); d.hide_selected()
    _, par_q = r.construct_parallel_at_distance(d, B, C, seg_q, lq, above=True, line_exists=True, color="sky")
    Dp = g.line_line_intersect(par_q, g.Line(A, B))
    d.construct_intersection(g.pick_safe_click_on_line(par_q, [A, B, C, Dp], bounds=BOUNDS), g.lerp(A, B, 0.25), "D'")
    Ep = r.lay_off_on_ray(d, Dp, (Dp[0] + 400, Dp[1]), seg_p, lp, label="E'", hide_ray=True, hide_dir_pt=True)
    d.construct_segment(Dp, Ep); d.style(color="green", pattern="dashed", weight="medium")

    # Ray B -> E' meets AC at EXACT vertex E! Parallel through E to BC meets AB at D! Drop perps to BC for F, G!
    d.construct_ray(B, Ep); d.style(color="red", pattern="dashed", weight="medium")
    l_be = g.Line(B, Ep)
    E = g.line_line_intersect(l_be, g.Line(A, C))
    d.construct_intersection(g.midpoint(Ep, E), g.lerp(A, C, 0.25), "E")
    d.construct_parallel(E, g.lerp(B, C, 0.5))
    D = g.line_line_intersect(g.parallel_line(E, g.Line(B, C)), g.Line(A, B))
    d.construct_intersection(g.midpoint(D, E), g.lerp(A, B, 0.25), "D")
    d.construct_perp(D, g.lerp(B, C, 0.5)); d.construct_perp(E, g.lerp(B, C, 0.5))
    G, F = (D[0], B[1]), (E[0], B[1])
    d.construct_intersection(g.midpoint(D, G), g.lerp(B, C, 0.12), "G")
    d.construct_intersection(g.midpoint(E, F), g.lerp(B, C, 0.88), "F")

    for u, v in [(D, E), (E, F), (F, G), (G, D)]:
        d.construct_segment(u, v); d.style(color="blue", pattern="solid", weight="thick")
    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch02_s46_ex04.png")
    d.drag_vertex(p2, [(520, 200), (400, 200), (460, 200)], step_dur=0.55)
    d.finish_problem("sketches/ch02/s46_ex04_inscribe_rectangle_similar.gsp")


# §46 Ex. 5: In tri ABC inscribe a parallelogram given ratio of sides p:q and angle omega between diagonals!
def build_s46_05(d: GSPDriver) -> None:
    d.begin_problem("videos/ch02_s46_ex05_inscribe_parallelogram_diagang.mp4")
    # Build trial parallelogram P' Q' R' S' with P'Q' = p on BC, side Q'R' = q, diag angle = omega via Locus 7,
    # Wait: given ratio of sides p:q and angle omega between diagonals!
    # Note: in parallelogram with sides p, q and angle omega between diagonals:
    # Actually simpler: build trial parallelogram from half-diags? No, we know sides p, q and angle omega between diagonals!
    # Wait: if diagonals meet at O' with <P' O' Q' = omega, then O' lies on Locus 7(P', Q', omega) AND in tri O' P' Q' with
    # side Q' R' = q: reflect P' across O' -> R', so O' is midpoint of P' R' and Q' R' = q!
    # By median theorem / homothecy from Q': since O' = mid(P', R'), as R' moves on circle (Q', q), O' moves on circle (mid(P', Q'), q/2)!!
    # WHOA!! CHECK THAT!! O' = mid(P', R') and dist(Q', R') = q => dist(mid(P', Q'), O') = q/2!!
    # So O' = Locus 7(P', Q', omega) n circle(mid(P', Q'), q/2)!! THEN R' = reflect(P', O'), S' = reflect(Q', O')!!
    # Translate trial parallelogram so S' is on AB (just build P'Q' on BC, shift or build at B -> homothecy from B/A)!
    p1, p2, seg_p, lp = r.add_given_segment(d, (220, 200), (420, 200))  # p = 200
    q1, q2, seg_q, lq = r.add_given_segment(d, (220, 260), (620, 260))  # q = 400 -> q/2 = 200
    mq = g.midpoint(q1, q2); d.construct_midpoint(mq)
    d.select_objects(g.lerp(mq, q2, 0.5)); d.hide_selected()
    d.construct_segment(q1, mq)
    vW, wp1, wp2 = r.add_given_angle(d, (880, 310), len_ray=110, deg1=0, deg2=-50, label="w0")

    A, B, C = (940, 440), (620, 1080), (1440, 1080)
    d.add_point(A, "A"); d.add_point(B, "B"); d.add_point(C, "C")
    r.draw_triangle(d, A, B, C, color="black", weight="thick")

    # Build trial parallelogram B Q' R' S' on base BC starting at P' = B!
    Qp = r.lay_off_on_ray(d, B, C, seg_p, lp, label="Q'", hide_ray=False, hide_dir_pt=False, ray_already_exists=True)
    O_loc7, c_loc7 = r.construct_locus7_circle(d, B, Qp, vW, wp1, wp2, above=True, seg_ab_exists=True, color="sky")
    d.invoke_tool("Perp Bisector", B, Qp)
    M0 = g.midpoint(B, Qp)
    # Hide Perp Bisector line well below BC at y=1320 (pure white space, never near AB!)
    d.select_objects((M0[0], M0[1] + 240.0)); d.hide_selected()
    d.construct_circle_by_radius(M0, g.midpoint(q1, mq)); c_q2 = g.Circle(M0, lq / 2.0)
    o_pts = g.circle_circle_intersect(c_loc7, c_q2)
    Op = o_pts[0] if o_pts[0][0] < o_pts[1][0] else o_pts[1]  # LEFT Op puts P=1066, Q=1315 strictly inside B..C!
    Op_other = o_pts[1] if Op == o_pts[0] else o_pts[0]
    # Click TOP-RIGHT of c_loc7 and BOTTOM-RIGHT of c_q2 (100% pure white space!)
    cloc_pt = c_loc7.point_at_angle(-65)
    cq2_pt = c_q2.point_at_angle(45)
    d.construct_intersection(cloc_pt, cq2_pt)
    d.select_objects(cq2_pt); d.hide_selected()
    # Snap Op to exact red-dot center in GSP (eliminates shallow circle-circle intersection drift!)
    if hasattr(d.vnc, "get_frame"):
        import numpy as _np
        d.deselect(); d.pause(0.15)
        fr = d.vnc.get_frame()
        x0, y0 = max(0, int(Op[0]) - 55), max(0, int(Op[1]) - 55)
        x1, y1 = min(fr.shape[1], int(Op[0]) + 55), min(fr.shape[0], int(Op[1]) + 55)
        box = fr[y0:y1, x0:x1]
        m = (box[:, :, 0] > 190) & (box[:, :, 1] < 45) & (box[:, :, 2] < 45)
        ys, xs = _np.where(m)
        if len(xs) >= 15:
            Op = (float(x0 + xs.mean()), float(y0 + ys.mean()))

    # Pure compass R' = other intersection of line(B, Op) and circle(Op, B); S' = par(R', BC) n line(Qp, Op)!
    d.construct_line(B, Op); d.style(color="sky", pattern="dashed", weight="thin")
    d.construct_circle(Op, B); c_ob = g.Circle(Op, g.dist(Op, B))
    Rp = (2 * Op[0] - B[0], 2 * Op[1] - B[1])
    cob_pt = c_ob.point_at_angle(180)  # LEFT side of c_ob -> 100% pure white space!
    d.construct_intersection(cob_pt, g.lerp(Op, Rp, 0.55))
    d.label_point(Rp, "R'"); d.select_objects(cob_pt, g.lerp(Op, Rp, 0.55)); d.hide_selected()

    d.construct_parallel(Rp, g.lerp(B, C, 0.75)); d.style(color="sky", pattern="dashed", weight="thin")
    par_r = g.parallel_line(Rp, g.Line(B, C))
    d.construct_line(Qp, Op); d.style(color="sky", pattern="dashed", weight="thin")
    Sp = (2 * Op[0] - Qp[0], 2 * Op[1] - Qp[1])
    d.construct_intersection(g.midpoint(Rp, Sp), g.midpoint(Op, Sp), "S'")
    # S'' = par_r n AB -> R'' = S'' + p along par_r!
    Spp = g.line_line_intersect(par_r, g.Line(A, B))
    d.construct_intersection(g.midpoint(Sp, Spp), g.lerp(A, B, 0.25), "S''")
    Rpp = r.lay_off_on_ray(d, Spp, (Spp[0] + 400.0, Spp[1]), seg_p, lp, label="R''", hide_ray=False, hide_dir_pt=False, ray_already_exists=True)
    d.construct_segment(Spp, Rpp); d.style(color="green", pattern="dashed", weight="medium")

    # Homothecy from B maps R'' -> R on AC!
    d.construct_ray(B, Rpp); d.style(color="red", pattern="dashed", weight="medium")
    R = g.line_line_intersect(g.Line(B, Rpp), g.Line(A, C))
    d.construct_intersection(g.midpoint(Rpp, R), g.lerp(A, C, 0.25), "R")
    d.construct_parallel(R, g.lerp(B, C, 0.75))
    S = g.line_line_intersect(g.parallel_line(R, g.Line(B, C)), g.Line(A, B))
    d.construct_intersection(g.midpoint(R, S), g.lerp(A, B, 0.18), "S")
    d.construct_segment(B, Sp); d.style(color="sky", pattern="dashed", weight="thin")
    d.construct_parallel(S, g.midpoint(B, Sp)); d.construct_parallel(R, g.midpoint(B, Sp))
    P = g.line_line_intersect(g.parallel_line(S, g.Line(B, Sp)), g.Line(B, C))
    Q = g.line_line_intersect(g.parallel_line(R, g.Line(B, Sp)), g.Line(B, C))
    d.construct_intersection(g.midpoint(S, P), g.lerp(B, C, 0.50), "P")
    d.construct_intersection(g.midpoint(R, Q), g.lerp(B, C, 0.92), "Q")

    for u, v in [(P, Q), (Q, R), (R, S), (S, P)]:
        d.construct_segment(u, v); d.style(color="blue", pattern="solid", weight="thick")
    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch02_s46_ex05.png")
    d.drag_vertex(p2, [(455, 200), (385, 200), (420, 200)], step_dur=0.55)
    d.finish_problem("sketches/ch02/s46_ex05_inscribe_parallelogram_diagang.gsp")


# §46 Ex. 6: Escribed square with two vertices on BA, CA produced (past A) and two on BC!
# (Inverse homothecy from A: erect square BC E' D' UPWARD on BC -> rays D'A, E'A meet BC at D, E!)
def build_s46_06(d: GSPDriver) -> None:
    d.begin_problem("videos/ch02_s46_ex06_escribed_square_produced_sides.mp4")
    # Choose a > h so a - h > 0 cleanly: B=(840, 960), C=(1160, 960) (a=320), A=(980, 790) (h=170)!
    # m = a*h/(a-h) = 320*170/150 = 362.7 -> top of square at y = 960 - 362.7 = 597.3! Fits 100% inside viewport!
    B, C, A = (840, 960), (1160, 960), (980, 790)
    d.add_point(A, "A"); d.add_point(B, "B"); d.add_point(C, "C")
    r.draw_triangle(d, A, B, C, color="black", weight="thick")
    d.construct_line(B, A); d.style(color="sky", pattern="dashed", weight="thin")
    d.construct_line(C, A); d.style(color="sky", pattern="dashed", weight="thin")
    d.construct_line(B, C); d.style(color="sky", pattern="dashed", weight="thin")

    # Trial square B C E' D' erected UPWARD on BC!
    d.construct_perp(B, g.midpoint(B, C))
    d.construct_circle(B, C); cb = g.Circle(B, 320.0)
    Dp = (840, 640); Dp_low = (840, 1280)
    cb_pt = g.pick_safe_click_on_circle(cb, [A, B, C, Dp, Dp_low], bounds=BOUNDS)
    d.construct_intersection(cb_pt, (840, 500))
    d.label_point(Dp, "D'"); d.select_objects(cb_pt, Dp_low); d.hide_selected()
    d.construct_parallel(Dp, g.midpoint(B, C)); d.construct_perp(C, g.midpoint(B, C))
    Ep = (1160, 640)
    d.construct_intersection((1000, 640), (1160, 800), "E'")
    for u, v in [(B, Dp), (Dp, Ep), (Ep, C)]:
        d.construct_segment(u, v); d.style(color="green", pattern="dashed", weight="medium")

    # Inverse homothecy through A: lines D'A and E'A meet line BC at D and E!
    d.construct_line(Dp, A); d.style(color="red", pattern="dashed", weight="medium")
    d.construct_line(Ep, A); d.style(color="red", pattern="dashed", weight="medium")
    l_da, l_ea = g.Line(Dp, A), g.Line(Ep, A)
    D = g.line_line_intersect(l_da, g.Line(B, C))
    E = g.line_line_intersect(l_ea, g.Line(B, C))
    avoid = [A, B, C, Dp, Ep, D, E]
    d.construct_intersection(g.pick_safe_click_on_line(l_da, avoid, bounds=BOUNDS), (1440, 960), "D")
    d.construct_intersection(g.pick_safe_click_on_line(l_ea, avoid, bounds=BOUNDS), (620, 960), "E")

    # Perps at D, E to BC meet lines BA, CA produced past A at G, F!
    d.construct_perp(D, (1440, 960)); d.construct_perp(E, (620, 960))
    G = g.line_line_intersect(g.perp_line(D, g.Line(B, C)), g.Line(B, A))
    F = g.line_line_intersect(g.perp_line(E, g.Line(B, C)), g.Line(C, A))
    d.construct_intersection(g.midpoint(D, G), g.pick_safe_click_on_line(g.Line(B, A), avoid + [G, F], bounds=BOUNDS), "G")
    d.construct_intersection(g.midpoint(E, F), g.pick_safe_click_on_line(g.Line(C, A), avoid + [G, F], bounds=BOUNDS), "F")

    for u, v in [(D, E), (E, F), (F, G), (G, D)]:
        d.construct_segment(u, v); d.style(color="blue", pattern="solid", weight="thick")
    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch02_s46_ex06.png")
    d.drag_vertex(A, [(1010, 810), (950, 775), (980, 790)], step_dur=0.55)
    d.finish_problem("sketches/ch02/s46_ex06_escribed_square_produced_sides.gsp")


# §46 Ex. 7: In semicircle (O, R) inscribe a rectangle similar to given rectangle (width p : height q)!
def build_s46_07(d: GSPDriver) -> None:
    d.begin_problem("videos/ch02_s46_ex07_inscribe_rect_semicircle.mp4")
    p1, p2, seg_p, lp = r.add_given_segment(d, (220, 200), (480, 200))  # p = 260 -> p/2 = 130
    q1, q2, seg_q, lq = r.add_given_segment(d, (220, 260), (380, 260))  # q = 160
    mp = g.midpoint(p1, p2); d.construct_midpoint(mp)
    d.select_objects(g.lerp(mp, p2, 0.5)); d.hide_selected()
    d.construct_segment(p1, mp)

    O, B = (980, 1020), (1300, 1020)  # R = 320
    d.add_point(O, "O"); d.add_point(B, "B")
    c_o = g.Circle(O, 320.0)
    d.construct_circle(O, B); d.style(color="black", pattern="solid", weight="thick")
    A = r.reflect_point_across_point(d, B, O, label="A")
    d.construct_segment(A, B); d.style(color="black", pattern="solid", weight="thick")

    # Trial half-rectangle at O: P' on OB at dist p/2, perp up of height q -> R'; ray O->R' meets semicircle at R!
    Pp = r.lay_off_on_ray(d, O, B, g.midpoint(p1, mp), lp / 2.0, label="P'", hide_ray=False, hide_dir_pt=False, ray_already_exists=True)
    d.construct_perp(Pp, g.lerp(O, B, 0.85))
    d.construct_circle_by_radius(Pp, seg_q); c_q = g.Circle(Pp, lq)
    Rp = (Pp[0], Pp[1] - lq); Rp_low = (Pp[0], Pp[1] + lq)
    cq_pt = g.pick_safe_click_on_circle(c_q, [O, A, B, Pp, Rp, Rp_low], bounds=BOUNDS)
    d.construct_intersection(cq_pt, (Pp[0], Pp[1] - lq * 0.55))
    d.label_point(Rp, "R'"); d.select_objects(cq_pt, Rp_low); d.hide_selected()
    d.construct_ray(O, Rp); d.style(color="green", pattern="dashed", weight="medium")
    l_or = g.Line(O, Rp)
    r_pts = g.line_circle_intersect(l_or, c_o)
    R = r_pts[0] if r_pts[0][1] < r_pts[1][1] else r_pts[1]
    d.construct_intersection(g.pick_safe_click_on_line(l_or, [O, Pp, Rp, R], bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_o, [O, A, B, R], bounds=BOUNDS), "R")

    # Drop perp from R to AB (foot Q); reflect R, Q across vertical perp at O -> S, P!
    d.construct_perp(R, g.lerp(O, B, 0.85))
    Q = (R[0], O[1])
    d.construct_intersection(g.midpoint(R, Q), g.lerp(O, B, 0.85), "Q")
    d.construct_perp(O, g.lerp(O, B, 0.85)); d.style(color="sky", pattern="dashed", weight="thin")
    d.select_objects((O[0], O[1] - 180)); d.transform("mark_mirror")
    d.select_objects(R); d.transform("reflect"); d.show_labels(); d.rename_selected_label("S")
    d.select_objects(Q); d.transform("reflect"); d.show_labels(); d.rename_selected_label("P")
    S, P = (2 * O[0] - R[0], R[1]), (2 * O[0] - Q[0], Q[1])

    for u, v in [(P, Q), (Q, R), (R, S), (S, P)]:
        d.construct_segment(u, v); d.style(color="blue", pattern="solid", weight="thick")
    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch02_s46_ex07.png")
    d.drag_vertex(p2, [(540, 200), (420, 200), (480, 200)], step_dur=0.55)
    d.finish_problem("sketches/ch02/s46_ex07_inscribe_rect_semicircle.gsp")


# §46 Ex. 8: In circular sector OAB inscribe a square (Case (i): two vertices on arc AB, one on each radius)!
def build_s46_08(d: GSPDriver) -> None:
    d.begin_problem("videos/ch02_s46_ex08_inscribe_square_sector.mp4")
    O = (680, 820)
    A = (680 + 480 * math.cos(math.radians(-32)), 820 + 480 * math.sin(math.radians(-32)))
    B = (680 + 480 * math.cos(math.radians(32)), 820 + 480 * math.sin(math.radians(32)))
    d.add_point(O, "O"); d.add_point(A, "A"); d.add_point(B, "B")
    c_o = g.Circle(O, 480.0)
    d.construct_circle(O, A); d.style(color="black", pattern="solid", weight="thick")
    d.construct_segment(O, A); d.style(color="black", pattern="solid", weight="thick")
    d.construct_segment(O, B); d.style(color="black", pattern="solid", weight="thick")

    # Trial square P'Q'R'S' with P' on OA, Q' on OB symmetric across bisector, R', S' going right!
    Pp = g.lerp(O, A, 0.42); d.add_point(Pp, "P'")
    d.construct_angle_bisector(A, O, B); d.style(color="sky", pattern="dashed", weight="thin")
    d.select_objects((O[0] + 220, O[1])); d.transform("mark_mirror")
    d.select_objects(Pp); d.transform("reflect"); d.show_labels(); d.rename_selected_label("Q'")
    Qp = (Pp[0], 2 * O[1] - Pp[1])
    d.construct_segment(Pp, Qp); side = g.dist(Pp, Qp)
    # Click seg(Pp, Qp) at 0.25 (53px above bisector y=820!) and use circle(Pp, Qp) n perp(Pp) (never touches c_o!)
    d.construct_perp(Pp, g.lerp(Pp, Qp, 0.25))
    d.construct_circle(Pp, Qp); c_pq = g.Circle(Pp, side)
    Rp = (Pp[0] + side, Pp[1]); Rp_l = (Pp[0] - side, Pp[1])
    cpq_pt = g.pick_safe_click_on_circle(c_pq, [O, A, B, Pp, Qp, Rp, Rp_l], bounds=BOUNDS)
    d.construct_intersection(cpq_pt, (Pp[0] + side * 0.50, Pp[1]))
    d.label_point(Rp, "R'"); d.select_objects(cpq_pt, Rp_l); d.hide_selected()
    d.construct_parallel(Qp, g.midpoint(Pp, Rp)); d.construct_parallel(Rp, g.lerp(Pp, Qp, 0.25))
    Sp = (Rp[0], Qp[1])
    d.construct_intersection(g.midpoint(Qp, Sp), g.midpoint(Rp, Sp), "S'")

    # Homothecy from O: rays O->R' and O->S' meet arc AB at R, S -> parallels give P on OA, Q on OB!
    d.construct_ray(O, Rp); d.style(color="green", pattern="dashed", weight="medium")
    d.construct_ray(O, Sp); d.style(color="green", pattern="dashed", weight="medium")
    l_or, l_os = g.Line(O, Rp), g.Line(O, Sp)
    r_pts = g.line_circle_intersect(l_or, c_o)
    R = r_pts[0] if r_pts[0][0] > r_pts[1][0] else r_pts[1]
    s_pts = g.line_circle_intersect(l_os, c_o)
    S = s_pts[0] if s_pts[0][0] > s_pts[1][0] else s_pts[1]
    avoid = [O, A, B, Pp, Qp, Rp, Sp, R, S]
    d.construct_intersection(g.pick_safe_click_on_line(l_or, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_o, avoid, bounds=BOUNDS), "R")
    d.construct_intersection(g.pick_safe_click_on_line(l_os, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_o, avoid, bounds=BOUNDS), "S")

    d.construct_parallel(R, g.midpoint(Pp, Rp)); d.construct_parallel(S, g.midpoint(Pp, Rp))
    P = g.line_line_intersect(g.parallel_line(R, g.Line(Pp, Rp)), g.Line(O, A))
    Q = g.line_line_intersect(g.parallel_line(S, g.Line(Pp, Rp)), g.Line(O, B))
    d.construct_intersection(g.midpoint(R, P), g.lerp(O, A, 0.8), "P")
    d.construct_intersection(g.midpoint(S, Q), g.lerp(O, B, 0.8), "Q")

    for u, v in [(P, Q), (Q, S), (S, R), (R, P)]:
        d.construct_segment(u, v); d.style(color="blue", pattern="solid", weight="thick")
    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch02_s46_ex08.png")
    d.drag_vertex(A, [(680 + 480 * math.cos(math.radians(-26)), 820 + 480 * math.sin(math.radians(-26))), A], step_dur=0.55)
    d.finish_problem("sketches/ch02/s46_ex08_inscribe_square_sector.gsp")


# §46 Ex. 9: Square with two vertices on line l and two on circle (O, R)! (Homothecy from foot M of O on l!)
def build_s46_09(d: GSPDriver) -> None:
    d.begin_problem("videos/ch02_s46_ex09_square_line_and_circle.mp4")
    L1, L2 = (440, 1040), (1560, 1040)
    O, Rpt = (980, 720), (1240, 720)  # R = 260, dist(O, l) = 320
    d.add_point(L1); d.add_point(L2); d.add_point(O, "O"); d.add_point(Rpt)
    c_o = g.Circle(O, 260.0)
    d.construct_line(L1, L2); d.style(color="black", pattern="solid", weight="thick")
    d.construct_circle(O, Rpt); d.style(color="black", pattern="solid", weight="thick")

    # Axis of symmetry OM perp to l -> foot M on l!
    d.construct_perp(O, (660, 1040)); d.style(color="sky", pattern="dashed", weight="thin")
    M = (O[0], L1[1])
    d.construct_intersection((O[0], 880), (660, 1040), "M")

    # Trial square symmetric about OM: V on l at M + (100, 0), circle(V, M) n perp(V) -> U1, reflect V across U1 -> U (height 200)!
    V = (M[0] + 100.0, M[1]); d.add_point(V)
    d.construct_perp(V, (660, 1040))
    d.construct_circle(V, M); c_vm = g.Circle(V, 100.0)
    U1 = (V[0], V[1] - 100.0); U1_low = (V[0], V[1] + 100.0)
    cvm_pt = g.pick_safe_click_on_circle(c_vm, [M, V, U1, U1_low], bounds=BOUNDS)
    d.construct_intersection(cvm_pt, (V[0], V[1] - 55.0))
    d.select_objects(cvm_pt, U1_low); d.hide_selected()
    U = r.reflect_point_across_point(d, V, U1, label="U")
    d.select_objects(U1); d.hide_selected()

    d.construct_ray(M, U); d.style(color="green", pattern="dashed", weight="medium")
    l_mu = g.Line(M, U)
    c_pts = g.line_circle_intersect(l_mu, c_o)
    C = c_pts[0] if c_pts[0][1] < c_pts[1][1] else c_pts[1]
    C_low = c_pts[1] if C == c_pts[0] else c_pts[0]
    avoid = [L1, L2, O, Rpt, M, V, U, C, C_low]
    d.construct_intersection(g.pick_safe_click_on_line(l_mu, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_o, avoid, bounds=BOUNDS))
    d.label_point(C, "C")

    # Drop perp from C to l (foot B), reflect C, B across OM -> D, A!
    d.construct_perp(C, (660, 1040)); B = (C[0], L1[1])
    d.construct_intersection(g.midpoint(C, B), (1440, 1040), "B")
    d.select_objects((O[0], 880)); d.transform("mark_mirror")
    d.select_objects(C); d.transform("reflect"); d.show_labels(); d.rename_selected_label("D")
    d.select_objects(B); d.transform("reflect"); d.show_labels(); d.rename_selected_label("A")
    D, A = (2 * O[0] - C[0], C[1]), (2 * O[0] - B[0], B[1])

    for u, v in [(A, B), (B, C), (C, D), (D, A)]:
        d.construct_segment(u, v); d.style(color="blue", pattern="solid", weight="thick")
    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch02_s46_ex09.png")
    d.drag_vertex(Rpt, [(1280, 720), (1200, 720), (1240, 720)], step_dur=0.55)
    d.finish_problem("sketches/ch02/s46_ex09_square_line_and_circle.gsp")


# §46 Ex. 10: Parallel B'C' to base BC subtending given angle theta at given point P on BC!
# (Homothecy from A: P'' = (line AP) n Locus 7(B, C, theta) -> par through P to P''B meets AB at B'!)
def build_s46_10(d: GSPDriver) -> None:
    d.begin_problem("videos/ch02_s46_ex10_parallel_subtends_angle_P.mp4")
    vT, tp1, tp2 = r.add_given_angle(d, (260, 310), len_ray=115, deg1=0, deg2=-74, label="t0")

    A, B, C = (960, 460), (720, 960), (1240, 960)
    P = (920, 960)
    d.add_point(A, "A"); d.add_point(B, "B"); d.add_point(C, "C")
    r.draw_triangle(d, A, B, C, color="black", weight="thick")
    d.add_point(P, "P")

    _, c_loc7 = r.construct_locus7_circle(d, B, C, vT, tp1, tp2, above=False, seg_ab_exists=True, color="green")
    d.construct_line(A, P); d.style(color="sky", pattern="dashed", weight="thin")
    l_ap = g.Line(A, P)
    p_pts = g.line_circle_intersect(l_ap, c_loc7)
    Ppp = p_pts[0] if p_pts[0][1] > p_pts[1][1] else p_pts[1]
    Ppp_top = p_pts[1] if Ppp == p_pts[0] else p_pts[0]
    avoid = [A, B, C, P, Ppp, Ppp_top]
    d.construct_intersection(g.pick_safe_click_on_line(l_ap, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_loc7, avoid, bounds=BOUNDS))
    d.label_point(Ppp, "P''"); d.select_objects(Ppp_top); d.hide_selected()

    # Parallel through P to P'' B meets AB at B'; parallel through B' to BC meets AC at C'!
    d.construct_segment(Ppp, B); d.style(color="sky", pattern="dashed", weight="thin")
    d.construct_parallel(P, g.midpoint(Ppp, B)); d.style(color="red", pattern="dashed", weight="medium")
    par_p = g.parallel_line(P, g.Line(Ppp, B))
    Bp = g.line_line_intersect(par_p, g.Line(A, B))
    d.construct_intersection(g.midpoint(P, Bp), g.lerp(A, B, 0.2), "B'")

    d.construct_parallel(Bp, g.lerp(B, C, 0.8)); d.style(color="blue", pattern="solid", weight="thick")
    Cp = g.line_line_intersect(g.parallel_line(Bp, g.Line(B, C)), g.Line(A, C))
    d.construct_intersection(g.midpoint(Bp, Cp), g.lerp(A, C, 0.2), "C'")
    d.construct_segment(Bp, Cp); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_segment(P, Bp); d.style(color="red", pattern="solid", weight="medium")
    d.construct_segment(P, Cp); d.style(color="red", pattern="solid", weight="medium")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch02_s46_ex10.png")
    d.drag_vertex(P, [(860, 960), (1040, 960), (920, 960)], step_dur=0.55)
    d.finish_problem("sketches/ch02/s46_ex10_parallel_subtends_angle_P.gsp")


# §46 Ex. 11: Prop — inscribed square side m in tri ABC (base a, alt h) satisfies m(a + h) = ah!
def build_s46_11(d: GSPDriver) -> None:
    d.begin_problem("videos/ch02_s46_ex11_prop_inscribed_square_formula.mp4")
    A, B, C = (900, 480), (620, 1020), (1380, 1020)
    d.add_point(A, "A"); d.add_point(B, "B"); d.add_point(C, "C")
    r.draw_triangle(d, A, B, C, color="black", weight="thick")

    # Altitude AH (red dashed)
    d.construct_perp(A, g.lerp(B, C, 0.8)); d.style(color="red", pattern="dashed", weight="medium")
    H = (A[0], B[1])
    d.construct_intersection(g.midpoint(A, H), g.lerp(B, C, 0.12), "H")

    # Trial square on AB/BC (width = 240, height = 240) -> homothecy from B!
    D0 = g.lerp(B, C, 0.35); d.add_point(D0)
    d.construct_segment(B, D0); l0 = g.dist(B, D0)
    d.construct_perp(D0, g.lerp(B, C, 0.8))
    E0 = r.lay_off_on_ray(d, D0, (D0[0], D0[1] - 400), g.midpoint(B, D0), l0, hide_ray=True, hide_dir_pt=True, ray_already_exists=False)
    # Wait: put left edge on perp at B, top on AB! Even simpler: pick D' on AB -> drop perp to G' on BC -> square G'F'E'D'!
    d.select_objects(D0, E0); d.hide_selected()
    Dp = g.lerp(A, B, 0.52); d.add_point(Dp, "D'")
    d.construct_perp(Dp, g.lerp(B, C, 0.8))
    Gp = (Dp[0], B[1])
    d.construct_intersection(g.midpoint(Dp, Gp), g.lerp(B, C, 0.08), "G'")
    d.construct_segment(Dp, Gp); lsq = g.dist(Dp, Gp)
    Ep = r.lay_off_on_ray(d, Dp, (Dp[0] + 400, Dp[1]), g.midpoint(Dp, Gp), lsq, label="E'", hide_ray=True, hide_dir_pt=True)
    d.construct_ray(B, Ep); d.style(color="green", pattern="dashed", weight="medium")
    E = g.line_line_intersect(g.Line(B, Ep), g.Line(A, C))
    d.construct_intersection(g.midpoint(Ep, E), g.lerp(A, C, 0.2), "E")
    d.construct_parallel(E, g.lerp(B, C, 0.8))
    D = g.line_line_intersect(g.parallel_line(E, g.Line(B, C)), g.Line(A, B))
    d.construct_intersection(g.midpoint(D, E), g.lerp(A, B, 0.2), "D")
    d.construct_perp(D, g.lerp(B, C, 0.8)); d.construct_perp(E, g.lerp(B, C, 0.8))
    G, F = (D[0], B[1]), (E[0], B[1])
    d.construct_intersection(g.midpoint(D, G), g.lerp(B, C, 0.15), "G")
    d.construct_intersection(g.midpoint(E, F), g.lerp(B, C, 0.85), "F")

    for u, v in [(D, E), (E, F), (F, G), (G, D)]:
        d.construct_segment(u, v); d.style(color="blue", pattern="solid", weight="thick")
    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch02_s46_ex11.png")
    d.drag_vertex(A, [(1020, 480), (800, 520), (900, 480)], step_dur=0.55)
    d.finish_problem("sketches/ch02/s46_ex11_prop_inscribed_square_formula.gsp")


def main() -> None:
    which = sys.argv[1:] or [
        "s44_01", "s44_02", "s44_03", "s44_04", "s44_06", "s44_07", "s44_08",
        "s44_09", "s44_10", "s44_11", "s44_12",
        "s46_01", "s46_02", "s46_04", "s46_05", "s46_06", "s46_07", "s46_08",
        "s46_09", "s46_10", "s46_11",
    ]
    host, port, pw = discover_vnc_endpoint()
    vnc = VNCClient(host, port, pw)
    vnc.connect()
    d = GSPDriver(vnc, speed=1.20)
    jobs = {
        "s44_01": build_s44_01, "s44_02": build_s44_02, "s44_03": build_s44_03, "s44_04": build_s44_04,
        "s44_06": build_s44_06, "s44_07": build_s44_07, "s44_08": build_s44_08, "s44_09": build_s44_09,
        "s44_10": build_s44_10, "s44_11": build_s44_11, "s44_12": build_s44_12,
        "s46_01": build_s46_01, "s46_02": build_s46_02, "s46_04": build_s46_04, "s46_05": build_s46_05,
        "s46_06": build_s46_06, "s46_07": build_s46_07, "s46_08": build_s46_08, "s46_09": build_s46_09,
        "s46_10": build_s46_10, "s46_11": build_s46_11,
    }
    for key in which:
        print(f"=== Running {key} ===", flush=True)
        jobs[key](d)
    vnc.close()
    print("CH2 SEC 44 & 46 COMPLETE!", flush=True)


if __name__ == "__main__":
    main()

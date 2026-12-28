"""
Chapter I, Section A — Basic Constructions (§2, pp. 1-2) in Geometer's Sketchpad 5.11.
(bc08 is already complete in sketches/ch01/secA_bc08_tangents_and_polar.gsp.)

Constructions built & recorded here:
  - bc01: Divide a given segment into n (= 5) equal parts
  - bc02: Divide a given segment in a given ratio p:q (i) internally & (ii) externally
  - bc03: Construct the fourth proportional x = bc/a to three given segments a, b, c
  - bc04: Construct the mean proportional x = sqrt(ab) to two given segments a, b
  - bc05: Construct a square equivalent to a given (i) rectangle & (ii) triangle
  - bc06: Construct a square equivalent to the sum of three given squares
  - bc07: Construct two segments given their sum s and difference d
  - bc09: Construct the external and internal common tangents of two given circles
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


# ---------------------------------------------------------------------------
# BC-01: Divide segment AB into 5 equal parts
# ---------------------------------------------------------------------------
def build_bc01(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_secA_bc01_divide_equal_parts.mp4")
    A, B = (440, 1020), (1540, 1020)
    d.add_point(A, "A")
    d.add_point(B, "B")
    d.construct_segment(A, B)
    d.style(color="blue", pattern="solid", weight="thick")

    # Auxiliary ray from A at -38 degrees with 5 equal steps of length 150
    ang = math.radians(-38)
    step = 150.0
    P1 = (A[0] + step * math.cos(ang), A[1] + step * math.sin(ang))
    d.add_point(P1)
    d.construct_ray(A, P1)
    d.style(color="sky", pattern="dashed", weight="thin")

    pts = [A, P1]
    for k in range(2, 6):
        pk = r.reflect_point_across_point(d, pts[k - 2], pts[k - 1])
        pts.append(pk)

    P5 = pts[5]
    d.label_point(P5, "P5")
    d.construct_segment(P5, B)
    d.style(color="green", pattern="dashed", weight="thin")
    seg_p5b_pt = g.midpoint(P5, B)
    ab_pt = g.lerp(A, B, 0.92)

    # Parallels through P1..P4 to P5 B intersect AB at the 4 division points!
    div_pts = []
    for k in range(1, 5):
        pk = pts[k]
        d.construct_parallel(pk, seg_p5b_pt)
        d.style(color="green", pattern="dashed", weight="thin")
        par = g.parallel_line(pk, g.Line(P5, B))
        dk = g.line_line_intersect(par, g.Line(A, B))
        par_pt = g.lerp(pk, dk, 0.5)
        d.construct_intersection(par_pt, ab_pt)
        d.style(color="red")
        div_pts.append(dk)

    d.deselect()
    d.pause(0.25)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/bc01_equal_parts.png")
    d.drag_vertex(B, [(1680, 920), (1380, 1120), (1540, 1020)], step_dur=0.6)
    d.finish_problem("sketches/ch01/secA_bc01_divide_equal_parts.gsp")


# ---------------------------------------------------------------------------
# BC-02: Divide segment AB in ratio p:q (i) internally & (ii) externally
# ---------------------------------------------------------------------------
def build_bc02(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_secA_bc02_divide_ratio_int_ext.mp4")
    # Given ratio segments p = 240, q = 130 (placed cleanly at x=220..460, well left of A!)
    p1, p2, seg_p, len_p = r.add_given_segment(d, (220, 220), (460, 220))
    q1, q2, seg_q, len_q = r.add_given_segment(d, (220, 290), (350, 290))

    A, B = (560, 960), (1020, 960)
    d.add_point(A, "A")
    d.add_point(B, "B")
    d.construct_line(A, B)
    d.style(color="sky", pattern="dashed", weight="thin")
    d.construct_segment(A, B)
    d.style(color="blue", pattern="solid", weight="thick")

    # Parallel rays through A (up) and B (up and down): AP = p, BQ_int = q (down), BQ_ext = q (up)
    U = (560, 560)
    d.add_point(U)
    d.construct_ray(A, U)
    d.style(color="sky", pattern="dashed", weight="thin")
    P = r.lay_off_on_ray(d, A, U, seg_p, len_p, label="P", hide_ray=False, hide_dir_pt=True, ray_already_exists=True)

    # Parallel line through B to AU
    d.construct_parallel(B, g.lerp(A, P, 0.5))
    d.style(color="sky", pattern="dashed", weight="thin")
    par_b = g.Line(B, (B[0], B[1] - 300))
    d.construct_circle_by_radius(B, seg_q)
    c_q = g.Circle(B, len_q)
    Q_ext = (B[0], B[1] - len_q)
    Q_int = (B[0], B[1] + len_q)
    c_q_pt = g.pick_safe_click_on_circle(c_q, [B, Q_ext, Q_int], bounds=BOUNDS)
    par_b_pt = (B[0], B[1] - len_q - 110)
    d.construct_intersection(c_q_pt, par_b_pt)
    d.select_objects(c_q_pt); d.hide_selected()

    # Internal division point M = (P Q_int, line AB); External division point N = (P Q_ext, line AB)!
    l_ab = g.Line(A, B)
    l_int = g.Line(P, Q_int)
    l_ext = g.Line(P, Q_ext)
    M = g.line_line_intersect(l_int, l_ab)
    N = g.line_line_intersect(l_ext, l_ab)

    d.construct_line(P, Q_int)
    d.style(color="green", pattern="solid", weight="medium")
    d.construct_line(P, Q_ext)
    d.style(color="purple", pattern="solid", weight="medium")

    avoid = [A, B, P, Q_int, Q_ext, M, N]
    ab_pt = g.pick_safe_click_on_line(l_ab, avoid, bounds=BOUNDS)
    d.construct_intersection(g.midpoint(P, M), ab_pt, "M")
    d.style(color="green")
    d.construct_intersection(g.midpoint(Q_ext, N), ab_pt, "N")
    d.style(color="purple")

    d.deselect()
    d.pause(0.25)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/bc02_divide_ratio.png")
    d.drag_vertex(q2, [(390, 290), (310, 290), (350, 290)], step_dur=0.6)
    d.finish_problem("sketches/ch01/secA_bc02_divide_ratio_int_ext.gsp")


# ---------------------------------------------------------------------------
# BC-03: Fourth proportional x = bc/a to three given segments a, b, c
# ---------------------------------------------------------------------------
def build_bc03(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_secA_bc03_fourth_proportional.mp4")
    a1, a2, seg_a, la = r.add_given_segment(d, (220, 200), (480, 200))  # a = 260
    b1, b2, seg_b, lb = r.add_given_segment(d, (220, 265), (580, 265))  # b = 360
    c1, c2, seg_c, lc = r.add_given_segment(d, (220, 330), (500, 330))  # c = 280

    # O=(620, 980) -> all circles (O, 260/360/280) fit 100% inside x=[260..980], y=[620..1340]!
    O = (620, 980)
    U1 = (1620, 980)
    U2 = (1460, 420)
    d.add_point(O, "O")
    d.add_point(U1)
    d.add_point(U2)
    d.construct_ray(O, U1); d.style(color="sky", pattern="dashed", weight="thin")
    d.construct_ray(O, U2); d.style(color="sky", pattern="dashed", weight="thin")

    # On ray 1: OA = a, OB = b; on ray 2: OC = c
    A = r.lay_off_on_ray(d, O, U1, seg_a, la, label="A", hide_ray=False, hide_dir_pt=False, ray_already_exists=True)
    B = r.lay_off_on_ray(d, O, U1, seg_b, lb, label="B", hide_ray=False, hide_dir_pt=True, ray_already_exists=True)
    C = r.lay_off_on_ray(d, O, U2, seg_c, lc, label="C", hide_ray=False, hide_dir_pt=False, ray_already_exists=True)

    d.construct_segment(A, C); d.style(color="green", pattern="dashed", weight="medium")
    d.construct_parallel(B, g.midpoint(A, C))
    d.style(color="green", pattern="dashed", weight="medium")

    l_r2 = g.Line(O, U2)
    par_b = g.parallel_line(B, g.Line(A, C))
    D = g.line_line_intersect(par_b, l_r2)
    d.construct_intersection(g.midpoint(B, D), g.lerp(C, D, 0.5), "D")
    d.select_objects(U2); d.hide_selected()

    # Highlight x = OD in thick blue!
    d.construct_segment(O, D)
    d.style(color="blue", pattern="solid", weight="thick")

    d.deselect()
    d.pause(0.25)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/bc03_fourth_prop.png")
    d.drag_vertex(b2, [(650, 265), (520, 265), (580, 265)], step_dur=0.6)
    d.finish_problem("sketches/ch01/secA_bc03_fourth_proportional.gsp")


# ---------------------------------------------------------------------------
# BC-04: Mean proportional x = sqrt(ab) to two given segments a, b
# ---------------------------------------------------------------------------
def build_bc04(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_secA_bc04_mean_proportional.mp4")
    a1, a2, seg_a, la = r.add_given_segment(d, (240, 220), (620, 220))  # a = 380
    b1, b2, seg_b, lb = r.add_given_segment(d, (240, 290), (480, 290))  # b = 240

    A = (560, 960)
    X = (1580, 960)
    d.add_point(A, "A")
    d.add_point(X)
    d.construct_ray(A, X); d.style(color="sky", pattern="dashed", weight="thin")
    B = r.lay_off_on_ray(d, A, X, seg_a, la, label="B", hide_ray=True, hide_dir_pt=False, ray_already_exists=True)
    C = r.lay_off_on_ray(d, B, X, seg_b, lb, label="C", hide_ray=True, hide_dir_pt=True, ray_already_exists=False)

    d.construct_segment(A, C); d.style(color="black", pattern="solid", weight="medium")
    M = g.midpoint(A, C)
    d.construct_midpoint(M, "M")
    d.construct_circle(M, A); d.style(color="sky", pattern="dashed", weight="thin")
    c_ac = g.Circle(M, (la + lb) / 2.0)

    d.construct_perp(B, g.lerp(A, B, 0.35))
    d.style(color="sky", pattern="dashed", weight="thin")
    D = (B[0], B[1] - math.sqrt(la * lb))
    D_low = (B[0], B[1] + math.sqrt(la * lb))
    avoid = [A, B, C, M, D, D_low]
    c_pt = g.pick_safe_click_on_circle(c_ac, avoid, bounds=BOUNDS)
    perp_pt = (B[0], B[1] - math.sqrt(la * lb) - 110)
    d.construct_intersection(c_pt, perp_pt)
    d.label_point(D, "D")
    d.select_objects(D_low); d.hide_selected()

    # Highlight mean proportional BD = sqrt(ab) in thick blue, plus right triangle ADC!
    d.construct_segment(B, D); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_segment(A, D); d.style(color="green", pattern="dashed", weight="thin")
    d.construct_segment(C, D); d.style(color="green", pattern="dashed", weight="thin")

    d.deselect()
    d.pause(0.25)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/bc04_mean_prop.png")
    d.drag_vertex(b2, [(580, 290), (400, 290), (480, 290)], step_dur=0.6)
    d.finish_problem("sketches/ch01/secA_bc04_mean_proportional.gsp")


# ---------------------------------------------------------------------------
# BC-05: Square equivalent to a given rectangle (side s = sqrt(w*h))
#        (and triangle reduces identically via w = base, h = half-altitude)
# ---------------------------------------------------------------------------
def build_bc05(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_secA_bc05_square_equiv_rect.mp4")
    # Given rectangle ABCD with width w = 360, height h = 210
    A = (460, 960)
    B = (820, 960)
    d.add_point(A, "A")
    d.add_point(B, "B")
    d.construct_segment(A, B); d.style(color="black", pattern="solid", weight="thick")
    d.construct_perp(B, g.midpoint(A, B)); d.style(color="sky", pattern="dashed", weight="thin")
    C = (820, 750)
    d.add_point(C, "C")  # Point on perp at B -> draggable height h!
    d.construct_perp(A, g.midpoint(A, B)); d.style(color="sky", pattern="dashed", weight="thin")
    d.construct_parallel(C, g.midpoint(A, B)); d.style(color="sky", pattern="dashed", weight="thin")
    D = (460, 750)
    d.construct_intersection((460, 620), (620, 750), "D")
    for u, v in [(B, C), (C, D), (D, A)]:
        d.construct_segment(u, v); d.style(color="black", pattern="solid", weight="thick")

    # Extend AB past B by BC -> E = (B.x + h, B.y) via circle (B, C) intersecting line AB!
    d.construct_line(A, B); d.style(color="sky", pattern="dashed", weight="thin")
    d.construct_circle(B, C); d.style(color="sky", pattern="dashed", weight="thin")
    w, h = 360.0, 210.0
    c_bc = g.Circle(B, h)
    E = (B[0] + h, B[1])
    E_left = (B[0] - h, B[1])
    c_bc_pt = g.pick_safe_click_on_circle(c_bc, [A, B, C, E, E_left], bounds=BOUNDS)
    d.construct_intersection(c_bc_pt, (1240, 960))
    d.label_point(E, "E")
    d.select_objects(c_bc_pt, E_left); d.hide_selected()

    # Semicircle on AE meets BC extended at F -> BF = sqrt(w*h) is the side of the equivalent square!
    d.construct_segment(A, E)
    M = g.midpoint(A, E)
    d.construct_midpoint(M, "M")
    d.construct_circle(M, A); d.style(color="sky", pattern="dashed", weight="thin")
    c_ae = g.Circle(M, (w + h) / 2.0)
    s = math.sqrt(w * h)
    F = (B[0], B[1] - s)
    F_low = (B[0], B[1] + s)
    c_ae_pt = g.pick_safe_click_on_circle(c_ae, [A, B, C, E, M, F, F_low], bounds=BOUNDS)
    d.construct_intersection(c_ae_pt, (B[0], B[1] - s - 90))
    d.label_point(F, "F")
    d.select_objects(F_low); d.hide_selected()

    # Construct the equivalent square BFGH on side BF to the right!
    d.construct_circle(B, F); d.style(color="sky", pattern="dashed", weight="thin")
    c_bf = g.Circle(B, s)
    G = (B[0] + s, B[1])
    G_left = (B[0] - s, B[1])
    c_bf_pt = g.pick_safe_click_on_circle(c_bf, [A, B, C, E, F, G, G_left], bounds=BOUNDS)
    d.construct_intersection(c_bf_pt, (1320, 960))
    d.label_point(G, "G")
    d.select_objects(c_bf_pt, G_left); d.hide_selected()

    d.construct_perp(G, (1320, 960)); d.style(color="sky", pattern="dashed", weight="thin")
    d.construct_parallel(F, (1320, 960)); d.style(color="sky", pattern="dashed", weight="thin")
    H = (B[0] + s, B[1] - s)
    d.construct_intersection((G[0], H[1] - 110), (H[0] + 110, H[1]), "H")

    for u, v in [(B, F), (F, H), (H, G), (G, B)]:
        d.construct_segment(u, v); d.style(color="blue", pattern="solid", weight="thick")

    d.deselect()
    d.pause(0.25)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/bc05_square_equiv_rect.png")
    d.drag_vertex(C, [(820, 680), (820, 820), (820, 750)], step_dur=0.6)
    d.finish_problem("sketches/ch01/secA_bc05_square_equiv_rect.gsp")


# ---------------------------------------------------------------------------
# BC-06: Square equivalent to the sum of three given squares (a^2 + b^2 + c^2)
# ---------------------------------------------------------------------------
def build_bc06(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_secA_bc06_sum_of_squares.mp4")
    a1, a2, seg_a, la = r.add_given_segment(d, (240, 210), (480, 210))  # a = 240
    b1, b2, seg_b, lb = r.add_given_segment(d, (240, 275), (430, 275))  # b = 190
    c1, c2, seg_c, lc = r.add_given_segment(d, (240, 340), (400, 340))  # c = 160

    O = (640, 1040)
    X = (1300, 1040)
    d.add_point(O, "O")
    d.add_point(X)
    A = r.lay_off_on_ray(d, O, X, seg_a, la, label="A", hide_ray=True, hide_dir_pt=True)
    d.construct_segment(O, A); d.style(color="black", pattern="solid", weight="thick")

    # Perpendicular at A of length b -> B, so OB = sqrt(a^2 + b^2)
    d.construct_perp(A, g.midpoint(O, A)); d.style(color="sky", pattern="dashed", weight="thin")
    d.construct_circle_by_radius(A, seg_b)
    c_b = g.Circle(A, lb)
    B = (A[0], A[1] - lb)
    B_low = (A[0], A[1] + lb)
    c_b_pt = g.pick_safe_click_on_circle(c_b, [O, A, B, B_low], bounds=BOUNDS)
    d.construct_intersection(c_b_pt, (A[0], B[1] - 110))
    d.label_point(B, "B")
    d.select_objects(c_b_pt, (A[0], B[1] - 110), B_low); d.hide_selected()

    d.construct_segment(A, B); d.style(color="black", pattern="solid", weight="thick")
    d.construct_segment(O, B); d.style(color="green", pattern="dashed", weight="medium")

    # Perpendicular to OB at B of length c -> C, so OC = sqrt(a^2 + b^2 + c^2)!
    l_ob = g.Line(O, B)
    perp_b = g.perp_line(B, l_ob)
    d.construct_perp(B, g.midpoint(O, B)); d.style(color="sky", pattern="dashed", weight="thin")
    d.construct_circle_by_radius(B, seg_c)
    c_c = g.Circle(B, lc)
    c_pts = g.line_circle_intersect(perp_b, c_c)
    C = c_pts[0] if c_pts[0][1] < c_pts[1][1] else c_pts[1]
    C_low = c_pts[1] if C == c_pts[0] else c_pts[0]
    avoid = [O, A, B, C, C_low]
    c_c_pt = g.pick_safe_click_on_circle(c_c, avoid, bounds=BOUNDS)
    perp_b_pt = g.pick_safe_click_on_line(perp_b, avoid, bounds=BOUNDS)
    d.construct_intersection(c_c_pt, perp_b_pt)
    d.label_point(C, "C")
    d.select_objects(c_c_pt, perp_b_pt, C_low); d.hide_selected()

    d.construct_segment(B, C); d.style(color="black", pattern="solid", weight="thick")
    d.construct_segment(O, C); d.style(color="blue", pattern="solid", weight="thick")

    # Construct the resulting square OCDE on side OC!
    l_oc = g.Line(O, C)
    s_len = g.dist(O, C)
    perp_o = g.perp_line(O, l_oc)
    d.construct_perp(O, g.midpoint(O, C)); d.style(color="sky", pattern="dashed", weight="thin")
    d.construct_circle(O, C); d.style(color="sky", pattern="dashed", weight="thin")
    c_oc = g.Circle(O, s_len)
    e_pts = g.line_circle_intersect(perp_o, c_oc)
    # Pick E going upper-left (away from A)
    E = e_pts[0] if e_pts[0][0] < e_pts[1][0] else e_pts[1]
    E_other = e_pts[1] if E == e_pts[0] else e_pts[0]
    avoid2 = [O, A, B, C, E, E_other]
    c_oc_pt = g.pick_safe_click_on_circle(c_oc, avoid2, bounds=BOUNDS)
    perp_o_pt = g.pick_safe_click_on_line(perp_o, avoid2, bounds=BOUNDS)
    d.construct_intersection(c_oc_pt, perp_o_pt)
    d.label_point(E, "E")
    d.select_objects(c_oc_pt, E_other); d.hide_selected()

    d.construct_parallel(E, g.midpoint(O, C)); d.style(color="sky", pattern="dashed", weight="thin")
    d.construct_parallel(C, g.midpoint(O, E)); d.style(color="sky", pattern="dashed", weight="thin")
    D = (C[0] + (E[0] - O[0]), C[1] + (E[1] - O[1]))
    d.construct_intersection(g.midpoint(E, D), g.midpoint(C, D), "D")
    for u, v in [(O, E), (E, D), (D, C)]:
        d.construct_segment(u, v); d.style(color="blue", pattern="solid", weight="thick")

    d.deselect()
    d.pause(0.25)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/bc06_sum_of_squares.png")
    d.drag_vertex(c2, [(470, 340), (340, 340), (400, 340)], step_dur=0.6)
    d.finish_problem("sketches/ch01/secA_bc06_sum_of_squares.gsp")


# ---------------------------------------------------------------------------
# BC-07: Construct two segments x, y given their sum s = x+y and difference d = x-y
# ---------------------------------------------------------------------------
def build_bc07(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_secA_bc07_sum_and_difference.mp4")
    s1, s2, seg_s, ls = r.add_given_segment(d, (220, 210), (680, 210))  # s = 460
    d1, d2, seg_d, ld = r.add_given_segment(d, (220, 285), (380, 285))  # d = 160

    # Lay off AB = s, then lay off AC = d along AB; midpoint M of CB gives AM = (s+d)/2, MB = (s-d)/2!
    # A=(720, 820) so circle (A, 460) stays 100% inside x=[260..1180], y=[360..1280]!
    A = (720, 820)
    X = (1520, 820)
    d.add_point(A, "A")
    d.add_point(X)
    d.construct_ray(A, X); d.style(color="sky", pattern="dashed", weight="thin")
    B = r.lay_off_on_ray(d, A, X, seg_s, ls, label="B", hide_ray=False, hide_dir_pt=False, ray_already_exists=True)
    C = r.lay_off_on_ray(d, A, X, seg_d, ld, label="C", hide_ray=True, hide_dir_pt=True, ray_already_exists=True)

    d.construct_segment(C, B)
    M = g.midpoint(C, B)
    d.construct_midpoint(M, "M")

    # Highlight x = AM = (s+d)/2 in thick blue and y = MB = (s-d)/2 in thick green!
    d.construct_segment(A, M); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_segment(M, B); d.style(color="green", pattern="solid", weight="thick")

    d.deselect()
    d.pause(0.25)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/bc07_sum_and_diff.png")
    d.drag_vertex(d2, [(460, 285), (310, 285), (380, 285)], step_dur=0.6)
    d.finish_problem("sketches/ch01/secA_bc07_sum_and_difference.gsp")


# ---------------------------------------------------------------------------
# BC-09: External AND Internal common tangents of two circles (O1, R1), (O2, R2)
#        (Accelerated by our Tangents (Pt to Circle) Custom Tool!)
# ---------------------------------------------------------------------------
def build_bc09(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_secA_bc09_common_tangents.mp4")
    O1 = (660, 780)
    A1 = (900, 780)    # R1 = 240
    O2 = (1400, 780)
    A2 = (1540, 780)   # R2 = 140 (O1O2 = 740 > R1 + R2 = 380!)
    d.add_point(O1, "O1")
    d.add_point(A1)
    d.add_point(O2, "O2")
    d.add_point(A2)

    c1 = g.Circle(O1, 240.0)
    c2 = g.Circle(O2, 140.0)
    d.construct_circle(O1, A1); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_circle(O2, A2); d.style(color="blue", pattern="solid", weight="thick")

    # Line O1 O2 and radius segment O2 A2
    d.construct_line(O1, O2); d.style(color="sky", pattern="dashed", weight="thin")
    d.construct_segment(O2, A2)
    rad2_pt = g.midpoint(O2, A2)

    # Circle (A1, R2) meets line O1 O2 at:
    #   R_diff = (O1.x + R1 - R2, O1.y) = (760, 780)  (radius R1 - R2 = 100)
    #   R_sum  = (O1.x + R1 + R2, O1.y) = (1040, 780) (radius R1 + R2 = 380)
    d.construct_circle_by_radius(A1, rad2_pt)
    c_a1 = g.Circle(A1, 140.0)
    R_diff = (760.0, 780.0)
    R_sum = (1040.0, 780.0)
    c_a1_pt = g.pick_safe_click_on_circle(c_a1, [O1, A1, O2, A2, R_diff, R_sum], bounds=BOUNDS)
    d.construct_intersection(c_a1_pt, (1220, 780))
    d.select_objects(c_a1_pt); d.hide_selected()

    # 1. EXTERNAL COMMON TANGENTS via auxiliary circle (O1, R_diff) + Custom Tool!
    d.invoke_tool("Tangents (Pt to Circle)", O1, R_diff, O2)
    c_diff = g.Circle(O1, 100.0)
    U1, U2 = g.tangent_points_from_point(O2, c_diff)
    for U in (U1, U2):
        ray_u = g.Line(O1, U)
        ux, uy = ray_u.direction()
        T = (O1[0] + ux * 240.0, O1[1] + uy * 240.0)
        d.construct_ray(O1, U)
        d.style(color="sky", pattern="dashed", weight="thin")
        c1_safe = c1.point_at_angle(225)
        rad_pt = g.lerp(U, T, 0.5)
        d.construct_intersection(c1_safe, rad_pt)
        d.select_objects(rad_pt, clear_first=False)
        d.construct("perpendicular_line")
        d.style(color="green", pattern="solid", weight="thick")

    # 2. INTERNAL COMMON TANGENTS via auxiliary circle (O1, R_sum) + Custom Tool!
    d.invoke_tool("Tangents (Pt to Circle)", O1, R_sum, O2)
    c_sum = g.Circle(O1, 380.0)
    V1, V2 = g.tangent_points_from_point(O2, c_sum)
    for V in (V1, V2):
        seg_v = g.Line(O1, V)
        vx, vy = seg_v.direction()
        Ti = (O1[0] + vx * 240.0, O1[1] + vy * 240.0)
        d.construct_segment(O1, V)
        d.style(color="sky", pattern="dashed", weight="thin")
        c1_safe = c1.point_at_angle(225)
        rad_pt = g.lerp(Ti, V, 0.5)
        d.construct_intersection(c1_safe, rad_pt)
        d.select_objects(rad_pt, clear_first=False)
        d.construct("perpendicular_line")
        d.style(color="purple", pattern="solid", weight="thick")

    d.deselect()
    d.pause(0.25)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/bc09_common_tangents.png")
    # Drag O2 dynamically -> all 4 common tangents (2 green external + 2 purple internal) flex smoothly!
    d.drag_vertex(O2, [(1460, 620), (1440, 940), (1400, 780)], step_dur=0.7)
    d.finish_problem("sketches/ch01/secA_bc09_common_tangents.gsp")


def main() -> None:
    which = sys.argv[1:] or ["bc01", "bc02", "bc03", "bc04", "bc05", "bc06", "bc07", "bc09"]
    host, port, pw = discover_vnc_endpoint()
    vnc = VNCClient(host, port, pw)
    vnc.connect()
    d = GSPDriver(vnc, speed=1.20)
    jobs = {
        "bc01": build_bc01,
        "bc02": build_bc02,
        "bc03": build_bc03,
        "bc04": build_bc04,
        "bc05": build_bc05,
        "bc06": build_bc06,
        "bc07": build_bc07,
        "bc09": build_bc09,
    }
    for key in which:
        print(f"=== Running {key} ===", flush=True)
        jobs[key](d)
    vnc.close()
    print("ALL BASIC CONSTRUCTIONS COMPLETE!", flush=True)


if __name__ == "__main__":
    main()

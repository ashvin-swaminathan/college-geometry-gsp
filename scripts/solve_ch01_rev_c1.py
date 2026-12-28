"""
Chapter I, Review Exercises — Constructions 1-13 (pp. 29-30)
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


# Rev. 1: In given circle (O, R) draw a diameter AB subtending a given angle theta at given point P!
# (Build congruent aux tri P0 A0 B0 on fixed diameter A0 B0 via Locus 7(A0, B0, theta) n (O, OP);
# drop perp P0 H0 to A0 B0 -> required diameter AB is tangent from O to circle (P, P0 H0)!)
def build_r01(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_rev_ex01_diameter_subtends_angle.mp4")
    vT, tp1, tp2 = r.add_given_angle(d, (240, 300), len_ray=120, deg1=0, deg2=-52, label="t0")

    O, A0 = (960, 860), (740, 860)  # R = 220
    P = (1280, 620)                 # OP = 400 (note max dist for theta=52 on R=220 is R/tan(26)=451 > 400!)
    d.add_point(O, "O"); d.add_point(A0); d.add_point(P, "P")
    c_o = g.Circle(O, 220.0)
    d.construct_circle(O, A0); d.style(color="black", pattern="solid", weight="thick")

    # Auxiliary diameter A0 B0 (horizontal)
    B0 = r.reflect_point_across_point(d, A0, O)
    d.construct_segment(A0, B0); d.style(color="sky", pattern="dashed", weight="thin")

    # Locus 7 circle on A0 B0 for angle theta, intersected with circle (O, P) -> P0!
    _, c_loc7 = r.construct_locus7_circle(d, A0, B0, vT, tp1, tp2, above=True, seg_ab_exists=True, color="green")
    d.construct_circle(O, P); d.style(color="sky", pattern="dashed", weight="thin")
    c_op = g.Circle(O, g.dist(O, P))
    p0_pts = g.circle_circle_intersect(c_loc7, c_op)
    P0 = p0_pts[0] if p0_pts[0][0] < p0_pts[1][0] else p0_pts[1]
    P0_other = p0_pts[1] if P0 == p0_pts[0] else p0_pts[0]
    avoid = [O, A0, B0, P, P0, P0_other]
    d.construct_intersection(g.pick_safe_click_on_circle(c_loc7, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_op, avoid, bounds=BOUNDS))
    d.label_point(P0, "P0"); d.select_objects(P0_other); d.hide_selected()

    # Altitude P0 H0 from P0 to A0 B0 -> distance h from P to required diameter AB!
    d.construct_perp(P0, g.lerp(A0, B0, 0.25)); d.style(color="sky", pattern="dashed", weight="thin")
    H0 = (P0[0], O[1])
    d.construct_intersection(g.midpoint(P0, H0), g.lerp(A0, B0, 0.75), "H0")
    d.construct_segment(P0, H0); d.style(color="red", pattern="dashed", weight="medium")
    h_len = g.dist(P0, H0)

    # Circle (P, h) -> Tangents from O to (P, h) give the exact required diameter(s) AB!
    d.construct_circle_by_radius(P, g.midpoint(P0, H0)); d.style(color="green", pattern="dashed", weight="medium")
    c_ph = g.Circle(P, h_len)
    d.construct_line(O, P); d.style(color="sky", pattern="dashed", weight="thin")
    l_op = g.Line(O, P)
    r_pts = g.line_circle_intersect(l_op, c_ph)
    Rp = r_pts[0] if g.dist(r_pts[0], O) < g.dist(r_pts[1], O) else r_pts[1]
    Rp_other = r_pts[1] if Rp == r_pts[0] else r_pts[0]
    avoid2 = avoid + [H0, Rp, Rp_other]
    d.construct_intersection(g.pick_safe_click_on_circle(c_ph, avoid2, bounds=BOUNDS),
                             g.pick_safe_click_on_line(l_op, avoid2, bounds=BOUNDS))
    d.select_objects(Rp_other); d.hide_selected()

    d.invoke_tool("Tangents (Pt to Circle)", P, Rp, O)
    t_pts = g.tangent_points_from_point(O, c_ph)
    T = t_pts[0] if t_pts[0][1] < t_pts[1][1] else t_pts[1]
    l_diam = g.Line(O, T)
    A, B = g.line_circle_intersect(l_diam, c_o)
    avoid3 = avoid2 + [T, A, B]
    d.construct_intersection(g.pick_safe_click_on_line(l_diam, avoid3, bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_o, avoid3, bounds=BOUNDS))
    d.label_point(A, "A"); d.label_point(B, "B")

    d.construct_segment(A, B); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_segment(P, A); d.style(color="blue", pattern="dashed", weight="medium")
    d.construct_segment(P, B); d.style(color="blue", pattern="dashed", weight="medium")
    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch01_rev_ex01.png")
    d.drag_vertex(P, [(1310, 650), (1250, 600), (1280, 620)], step_dur=0.55)
    d.finish_problem("sketches/ch01/rev_ex01_diameter_subtends_angle.gsp")


# Rev. 2: Draw a line on which two given circles intercept chords of given lengths c1, c2
# (Common tangent to concentric Locus 9 circles (O1, d1) and (O2, d2)!)
def build_r02(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_rev_ex02_line_given_chords.mp4")
    c1a, c1b, seg_c1, lc1 = r.add_given_segment(d, (220, 200), (480, 200))  # c1 = 260
    c2a, c2b, seg_c2, lc2 = r.add_given_segment(d, (220, 265), (560, 265))  # c2 = 340

    O1, R1 = (660, 880), (880, 880)   # r1 = 220 -> d1 = sqrt(220^2 - 130^2) = 177.5
    O2, R2 = (1300, 880), (1560, 880) # r2 = 260 -> d2 = sqrt(260^2 - 170^2) = 196.7
    d.add_point(O1, "O1"); d.add_point(R1); d.add_point(O2, "O2"); d.add_point(R2)
    c1, c2 = g.Circle(O1, 220.0), g.Circle(O2, 260.0)
    d.construct_circle(O1, R1); d.style(color="black", pattern="solid", weight="thick")
    d.construct_circle(O2, R2); d.style(color="black", pattern="solid", weight="thick")

    # Place chord of length c1 in (O1) starting at R1 -> midpoint M1 gives inner circle (O1, d1)!
    d.construct_circle_by_radius(R1, seg_c1)
    cr1 = g.Circle(R1, lc1)
    q1_pts = g.circle_circle_intersect(c1, cr1)
    Q1 = q1_pts[0] if q1_pts[0][1] < q1_pts[1][1] else q1_pts[1]
    Q1_low = q1_pts[1] if Q1 == q1_pts[0] else q1_pts[0]
    cr1_pt = g.pick_safe_click_on_circle(cr1, [O1, R1, Q1, Q1_low], bounds=BOUNDS)
    d.construct_intersection(g.pick_safe_click_on_circle(c1, [O1, R1, Q1, Q1_low], bounds=BOUNDS), cr1_pt)
    d.select_objects(cr1_pt, Q1_low); d.hide_selected()
    d.construct_segment(R1, Q1); M1 = g.midpoint(R1, Q1); d.construct_midpoint(M1)
    d.construct_circle(O1, M1); d.style(color="green", pattern="dashed", weight="medium")
    d1_len = g.dist(O1, M1)
    d.select_objects(g.lerp(R1, Q1, 0.25), Q1); d.hide_selected()

    # Chord of length c2 in (O2) starting at R2 -> midpoint M2 gives inner circle (O2, d2)!
    d.construct_circle_by_radius(R2, seg_c2)
    cr2 = g.Circle(R2, lc2)
    q2_pts = g.circle_circle_intersect(c2, cr2)
    Q2 = q2_pts[0] if q2_pts[0][1] < q2_pts[1][1] else q2_pts[1]
    Q2_low = q2_pts[1] if Q2 == q2_pts[0] else q2_pts[0]
    cr2_pt = g.pick_safe_click_on_circle(cr2, [O2, R2, Q2, Q2_low], bounds=BOUNDS)
    d.construct_intersection(g.pick_safe_click_on_circle(c2, [O2, R2, Q2, Q2_low], bounds=BOUNDS), cr2_pt)
    d.select_objects(cr2_pt, Q2_low); d.hide_selected()
    d.construct_segment(R2, Q2); M2 = g.midpoint(R2, Q2); d.construct_midpoint(M2)
    d.construct_circle(O2, M2); d.style(color="green", pattern="dashed", weight="medium")
    d2_len = g.dist(O2, M2)
    d.select_objects(g.lerp(R2, Q2, 0.25), Q2); d.hide_selected()

    # External common tangent to (O1, d1) and (O2, d2) via auxiliary circle (O2, d2 - d1)!
    d.construct_segment(O1, M1); d.construct_segment(O2, M2)
    # Lay off d1 from M2 back toward O2 -> K has O2 K = d2 - d1!
    K = r.lay_off_on_ray(d, M2, O2, g.midpoint(O1, M1), d1_len, hide_ray=True, hide_dir_pt=False, ray_already_exists=False)
    d.invoke_tool("Tangents (Pt to Circle)", O2, K, O1)
    c_diff = g.Circle(O2, abs(d2_len - d1_len))
    t_pts = g.tangent_points_from_point(O1, c_diff)
    T = t_pts[0] if t_pts[0][1] < t_pts[1][1] else t_pts[1]
    # Ray O2 -> T meets (O2, d2) at tangent point T2!
    d.construct_ray(O2, T); d.style(color="sky", pattern="dashed", weight="thin")
    ux, uy = g.Line(O2, T).direction()
    T2 = (O2[0] + ux * d2_len, O2[1] + uy * d2_len)
    c_d2 = g.Circle(O2, d2_len)
    d.construct_intersection((O2[0] + ux * (d2_len + 90), O2[1] + uy * (d2_len + 90)),
                             g.pick_safe_click_on_circle(c_d2, [O2, M2, T, T2], bounds=BOUNDS), "T2")
    d.construct_perp(T2, g.midpoint(T, T2)); d.style(color="blue", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch01_rev_ex02.png")
    d.drag_vertex(c1b, [(520, 200), (440, 200), (480, 200)], step_dur=0.55)
    d.finish_problem("sketches/ch01/rev_ex02_line_given_chords.gsp")


# Rev. 3: Place two given circles (r1, r2) so their common external tangents form given angle theta
def build_r03(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_rev_ex03_place_circles_tangent_angle.mp4")
    r1a, r1b, seg_r1, lr1 = r.add_given_segment(d, (220, 200), (350, 200))  # r1 = 130
    r2a, r2b, seg_r2, lr2 = r.add_given_segment(d, (220, 265), (440, 265))  # r2 = 220

    # Angle theta formed by the two common external tangents at S!
    S = (440, 820)
    U1 = (1560, 820 - 1120 * math.tan(math.radians(24)))  # upper tangent (-24 deg)
    U2 = (1560, 820 + 1120 * math.tan(math.radians(24)))  # lower tangent (+24 deg -> theta = 48 deg)
    U1 = (1460, 420); U2 = (1460, 1220)
    d.add_point(S, "S"); d.add_point(U1); d.add_point(U2)
    d.construct_ray(S, U1); d.style(color="red", pattern="solid", weight="thick")
    d.construct_ray(S, U2); d.style(color="red", pattern="solid", weight="thick")

    # Angle bisector of <U1 S U2 carries BOTH centers O1, O2!
    d.construct_angle_bisector(U1, S, U2); d.style(color="sky", pattern="dashed", weight="thin")
    bis = g.angle_bisector(U1, S, U2)

    # Parallels to ray S->U1 inside the angle (below S->U1 -> above=False) at distances r1, r2!
    _, p1 = r.construct_parallel_at_distance(d, S, U1, seg_r1, lr1, above=False, line_exists=True, color="green")
    _, p2 = r.construct_parallel_at_distance(d, S, U1, seg_r2, lr2, above=False, line_exists=True, color="green")

    O1 = g.line_line_intersect(bis, p1)
    O2 = g.line_line_intersect(bis, p2)
    avoid = [S, U1, U2, O1, O2]
    d.construct_intersection(g.pick_safe_click_on_line(bis, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_line(p1, avoid, bounds=BOUNDS), "O1")
    d.construct_intersection(g.pick_safe_click_on_line(bis, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_line(p2, avoid, bounds=BOUNDS), "O2")

    d.construct_circle_by_radius(O1, seg_r1); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_circle_by_radius(O2, seg_r2); d.style(color="blue", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch01_rev_ex03.png")
    d.drag_vertex(r2b, [(475, 265), (400, 265), (440, 265)], step_dur=0.55)
    d.finish_problem("sketches/ch01/rev_ex03_place_circles_tangent_angle.gsp")


# Rev. 4: Right triangle given altitude h_a, two points P, Q on hypotenuse, and U, V on the two legs!
def build_r04(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_rev_ex04_right_tri_ha_4pts.mp4")
    h1, h2, seg_h, lh = r.add_given_segment(d, (220, 200), (500, 200))  # ha = 280

    P, Q = (680, 1040), (1320, 1040)
    U, V = (840, 880), (1180, 900)  # Thales circle on UV has center (1010, 890), R=170.3 -> top at y=720 < 760 = 1040-280!
    d.add_point(P, "P"); d.add_point(Q, "Q"); d.add_point(U, "U"); d.add_point(V, "V")
    d.construct_line(P, Q); d.style(color="black", pattern="dashed", weight="medium")

    # Locus 1 of A: parallel to PQ at distance ha; Locus 2 of A: Thales circle on UV!
    _, par_h = r.construct_parallel_at_distance(d, P, Q, seg_h, lh, above=True, line_exists=True, color="green")
    d.construct_segment(U, V); d.style(color="sky", pattern="dashed", weight="thin")
    M = g.midpoint(U, V); d.construct_midpoint(M)
    d.construct_circle(M, U); d.style(color="green", pattern="dashed", weight="medium")
    thales = g.Circle(M, g.dist(M, U))

    a_pts = g.line_circle_intersect(par_h, thales)
    A = a_pts[0] if a_pts[0][0] < a_pts[1][0] else a_pts[1]
    A_other = a_pts[1] if A == a_pts[0] else a_pts[0]
    avoid = [P, Q, U, V, M, A, A_other]
    d.construct_intersection(g.pick_safe_click_on_line(par_h, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_circle(thales, avoid, bounds=BOUNDS))
    d.label_point(A, "A"); d.select_objects(A_other, M); d.hide_selected()

    # Lines AU and AV meet line PQ at B and C!
    d.construct_line(A, U); d.style(color="sky", pattern="dashed", weight="thin")
    d.construct_line(A, V); d.style(color="sky", pattern="dashed", weight="thin")
    l_pq, l_au, l_av = g.Line(P, Q), g.Line(A, U), g.Line(A, V)
    B = g.line_line_intersect(l_au, l_pq)
    C = g.line_line_intersect(l_av, l_pq)
    avoid2 = [P, Q, U, V, A, B, C]
    d.construct_intersection(g.pick_safe_click_on_line(l_au, avoid2, bounds=BOUNDS),
                             g.pick_safe_click_on_line(l_pq, avoid2, bounds=BOUNDS), "B")
    d.construct_intersection(g.pick_safe_click_on_line(l_av, avoid2, bounds=BOUNDS),
                             g.pick_safe_click_on_line(l_pq, avoid2, bounds=BOUNDS), "C")

    r.draw_triangle(d, A, B, C, color="blue", weight="thick")
    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch01_rev_ex04.png")
    d.drag_vertex(h2, [(525, 200), (465, 200), (500, 200)], step_dur=0.55)
    d.finish_problem("sketches/ch01/rev_ex04_right_tri_ha_4pts.gsp")


# Rev. 5: Through P on extended altitude AD of right tri ABC draw secant whose intercept EF has midpoint M on BC!
# (Reflect P across BC to P'; K = PB(A, P') n median(A, mid(BC)); circle (K, A) meets BC at exact midpoint M!)
def build_r05(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_rev_ex05_right_tri_secant_midpoint.mp4")
    # Build right tri ABC on horizontal hypotenuse BC via Thales circle so <A = 90 dynamically!
    B, C = (760, 860), (1240, 860)  # BC = 480 -> midpoint O0 = (1000, 860), R = 240
    d.add_point(B, "B"); d.add_point(C, "C")
    d.construct_segment(B, C); d.style(color="black", pattern="solid", weight="thick")
    O0 = g.midpoint(B, C); d.construct_midpoint(O0, "O0")
    d.construct_circle(O0, B); d.style(color="sky", pattern="dashed", weight="thin")
    thales = g.Circle(O0, 240.0)
    A = thales.point_at_angle(-122)
    d.add_point(A, "A")
    d.construct_line(A, B); d.style(color="black", pattern="solid", weight="medium")
    d.construct_line(A, C); d.style(color="black", pattern="solid", weight="medium")

    # Altitude line AD and point P on AD extended above A!
    d.construct_perp(A, g.lerp(B, C, 0.25)); d.style(color="sky", pattern="dashed", weight="thin")
    D = (A[0], B[1])
    P = (A[0], A[1] - 110.0)  # above A!
    d.add_point(P, "P")  # snaps onto altitude line AD!

    # Reflect P across BC to get P' (using Mark Mirror on BC)!
    d.select_objects(g.lerp(B, C, 0.75)); d.transform("mark_mirror")
    d.select_objects(P); d.transform("reflect")
    d.show_labels(); d.rename_selected_label("P'")
    Pp = (P[0], 2 * B[1] - P[1])

    # K = Perp Bisector(A, P') n median(A, O0)!
    d.invoke_tool("Perp Bisector", A, Pp)
    d.construct_line(A, O0); d.style(color="green", pattern="dashed", weight="thin")
    pb = g.perp_bisector(A, Pp)
    med = g.Line(A, O0)
    K = g.line_line_intersect(pb, med)
    avoid = [B, C, O0, A, P, Pp, K]
    d.construct_intersection(g.pick_safe_click_on_line(pb, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_line(med, avoid, bounds=BOUNDS), "K")

    # Circle (K, A) meets BC at exact midpoint M!
    d.construct_circle(K, A); d.style(color="green", pattern="dashed", weight="medium")
    c_k = g.Circle(K, g.dist(K, A))
    m_pts = g.line_circle_intersect(g.Line(B, C), c_k)
    # Pick M closer to midpoint O0 (interior of BC!) so E, F stay well inside canvas!
    M = m_pts[0] if abs(m_pts[0][0] - O0[0]) < abs(m_pts[1][0] - O0[0]) else m_pts[1]
    M_other = m_pts[1] if M == m_pts[0] else m_pts[0]
    avoid2 = avoid + [M, M_other]
    d.construct_intersection(g.pick_safe_click_on_circle(c_k, avoid2, bounds=BOUNDS), g.lerp(B, C, 0.85))
    d.label_point(M, "M")

    # Line PM meets AB at E and AC at F (with M == midpoint(E, F)!)
    d.construct_line(P, M); d.style(color="blue", pattern="solid", weight="thick")
    l_pm = g.Line(P, M)
    E = g.line_line_intersect(l_pm, g.Line(A, B))
    F = g.line_line_intersect(l_pm, g.Line(A, C))
    avoid3 = avoid2 + [E, F]
    d.construct_intersection(g.pick_safe_click_on_line(l_pm, avoid3, bounds=BOUNDS),
                             g.pick_safe_click_on_line(g.Line(A, B), avoid3, bounds=BOUNDS), "E")
    d.construct_intersection(g.pick_safe_click_on_line(l_pm, avoid3, bounds=BOUNDS),
                             g.pick_safe_click_on_line(g.Line(A, C), avoid3, bounds=BOUNDS), "F")
    d.construct_segment(E, F); d.style(color="red", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch01_rev_ex05.png")
    d.drag_vertex(P, [(A[0], A[1] - 150.0), (A[0], A[1] - 75.0), (A[0], A[1] - 110.0)], step_dur=0.55)
    d.finish_problem("sketches/ch01/rev_ex05_right_tri_secant_midpoint.gsp")


# Rev. 6: Through A, B collinear with O of (O, R) draw lines meeting on (O) at P intercepting equal chords!
# (PO bisects <APB -> P lies on Apollonian circle {P : PA/PB = OA/OB}!)
def build_r06(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_rev_ex06_equal_chords_collinear_pts.mp4")
    O, Rpt = (980, 820), (1240, 820)  # R = 260
    A, B = (620, 820), (1160, 820)    # OA = 360, OB = 180 -> ratio 2:1!
    d.add_point(O, "O"); d.add_point(Rpt); d.add_point(A, "A"); d.add_point(B, "B")
    c_o = g.Circle(O, 260.0)
    d.construct_circle(O, Rpt); d.style(color="black", pattern="solid", weight="thick")
    d.construct_segment(A, O); d.construct_segment(O, B)

    # Apollonian circle of A, B for ratio OA : OB (= 2:1 -> center (1340, 820), R = 360)!
    _, apoll = r.construct_apollonian_circle(d, A, B, g.midpoint(A, O), 360.0, g.midpoint(O, B), 180.0, color="green")
    p_pts = g.circle_circle_intersect(c_o, apoll)
    P = p_pts[0] if p_pts[0][1] < p_pts[1][1] else p_pts[1]
    P_low = p_pts[1] if P == p_pts[0] else p_pts[0]
    avoid = [O, Rpt, A, B, P, P_low]
    d.construct_intersection(g.pick_safe_click_on_circle(c_o, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_circle(apoll, avoid, bounds=BOUNDS))
    d.label_point(P, "P"); d.select_objects(P_low); d.hide_selected()

    d.construct_line(P, A); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_line(P, B); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_segment(P, O); d.style(color="red", pattern="dashed", weight="medium")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch01_rev_ex06.png")
    d.drag_vertex(Rpt, [(1280, 820), (1200, 820), (1240, 820)], step_dur=0.55)
    d.finish_problem("sketches/ch01/rev_ex06_equal_chords_collinear_pts.gsp")


# Rev. 7: Through P draw line whose intercept MN between parallels l1, l2 subtends angle theta at Q!
# (Q' on PQ with PQ'/PQ = d(P,l1)/d(P,l2) -> M = l1 n Locus 7(Q, Q', theta)!)
def build_r07(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_rev_ex07_parallel_intercept_angle.mp4")
    vT, tp1, tp2 = r.add_given_angle(d, (240, 300), len_ray=120, deg1=0, deg2=-52, label="t0")

    L1a, L1b = (360, 740), (1680, 740)
    L2a = (360, 1020)
    P, Q = (960, 500), (1120, 880)
    d.add_point(L1a); d.add_point(L1b); d.add_point(L2a); d.add_point(P, "P"); d.add_point(Q, "Q")
    d.construct_line(L1a, L1b); d.style(color="black", pattern="solid", weight="thick")
    d.construct_parallel(L2a, (700, 740)); d.style(color="black", pattern="solid", weight="thick")
    l1, l2 = g.Line(L1a, L1b), g.Line(L2a, (1680, 1020))

    # Auxiliary ray P -> U1 on l1, U2 on l2 -> parallel through U1 to Q U2 meets PQ at Q'!
    d.construct_line(P, Q); d.style(color="sky", pattern="dashed", weight="thin")
    U1 = (720, 740)
    d.add_point(U1)
    d.construct_line(P, U1); d.style(color="sky", pattern="dashed", weight="thin")
    l_pu = g.Line(P, U1)
    U2 = g.line_line_intersect(l_pu, l2)
    avoid = [L1a, L1b, L2a, P, Q, U1, U2]
    d.construct_intersection(g.pick_safe_click_on_line(l_pu, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_line(l2, avoid, bounds=BOUNDS))
    d.construct_segment(Q, U2); d.style(color="sky", pattern="dashed", weight="thin")
    d.construct_parallel(U1, g.midpoint(Q, U2)); d.style(color="sky", pattern="dashed", weight="thin")
    par_u1 = g.parallel_line(U1, g.Line(Q, U2))
    Qp = g.line_line_intersect(par_u1, g.Line(P, Q))
    d.construct_intersection(g.midpoint(U1, Qp), g.midpoint(P, Q), "Q'")
    d.construct_segment(Q, Qp)

    # Locus 7 circle on Q Q' for angle theta meets l1 at M!
    _, c_loc7 = r.construct_locus7_circle(d, Qp, Q, vT, tp1, tp2, above=True, seg_ab_exists=True, color="green")
    m_pts = g.line_circle_intersect(l1, c_loc7)
    M = m_pts[0] if m_pts[0][0] > m_pts[1][0] else m_pts[1]
    M_other = m_pts[1] if M == m_pts[0] else m_pts[0]
    avoid2 = avoid + [Qp, M, M_other]
    d.construct_intersection(g.pick_safe_click_on_line(l1, avoid2, bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_loc7, avoid2, bounds=BOUNDS))
    d.label_point(M, "M"); d.select_objects(M_other); d.hide_selected()

    # Line PM meets l2 at N -> <MQN == theta!
    d.construct_line(P, M); d.style(color="blue", pattern="solid", weight="thick")
    l_pm = g.Line(P, M)
    N = g.line_line_intersect(l_pm, l2)
    d.construct_intersection(g.midpoint(M, N), g.pick_safe_click_on_line(l2, avoid2 + [N], bounds=BOUNDS), "N")
    d.construct_segment(Q, M); d.style(color="red", pattern="solid", weight="medium")
    d.construct_segment(Q, N); d.style(color="red", pattern="solid", weight="medium")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch01_rev_ex07.png")
    d.drag_vertex(P, [(1020, 520), (900, 480), (960, 500)], step_dur=0.55)
    d.finish_problem("sketches/ch01/rev_ex07_parallel_intercept_angle.gsp")


# Rev. 8: Triangle ABC given base BC, angle B, and trace D on BC of circumdiameter through A!
# (Central angle <AOC = 2B => <DOC = 180 - 2B => O = PB(B, C) n Locus 7(D, C, 180 - 2B)!)
def build_r08(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_rev_ex08_tri_BC_B_circumdiam_trace.mp4")
    vB, bp1, bp2 = r.add_given_angle(d, (280, 340), len_ray=110, deg1=0, deg2=-52, label="B0")

    # Construct 180 - 2B at V0 = (700, 420): reflect Vr across r1 (angle -B) to get U2 at EXACT -2B and dist=160=dist(V0,Vl)!
    V0 = (700, 420); Vr, Vl = (860, 420), (540, 420)
    d.add_point(V0); d.add_point(Vr); d.add_point(Vl)
    d.construct_segment(V0, Vr); d.style(color="sky", pattern="dashed", weight="thin")
    d.construct_segment(V0, Vl); d.style(color="sky", pattern="dashed", weight="thin")
    r1 = r.copy_angle_to_ray(d, vB, bp1, bp2, V0, Vr, same_orientation=True, ray_dst_exists=True)
    u1x, u1y = r1.direction()
    d.select_objects((V0[0] + u1x * 95.0, V0[1] + u1y * 95.0)); d.transform("mark_mirror")
    d.select_objects(Vr); d.transform("reflect")
    # Reflection of (160, 0) across angle -52 deg is at angle -104 deg, dist 160!
    ang1 = math.atan2(u1y, u1x)
    U2 = (V0[0] + 160.0 * math.cos(2.0 * ang1), V0[1] + 160.0 * math.sin(2.0 * ang1))
    d.construct_segment(V0, U2); d.style(color="green", pattern="dashed", weight="thin")
    # Angle (Vl - V0 - U2) = 180 - 2B = 76 deg!

    B, C = (700, 980), (1220, 980)
    D = (830, 980)  # trace of circumdiameter AD on BC (well left of PB(B,C) at x=960!)
    d.add_point(B, "B"); d.add_point(C, "C")
    d.construct_segment(B, C)
    d.add_point(D, "D")  # snaps onto BC
    # Hide seg(B, C) temporarily so midpoint(D, C) inside construct_locus7_circle has zero overlap!
    d.select_objects(g.lerp(B, D, 0.5)); d.hide_selected()
    d.construct_segment(D, C)

    # O = Perp Bisector(B, C) n Locus 7(D, C, 180 - 2B)!
    d.invoke_tool("Perp Bisector", B, C)
    pb_bc = g.perp_bisector(B, C)
    _, c_loc7 = r.construct_locus7_circle(d, D, C, V0, Vl, U2, above=True, seg_ab_exists=True, color="green")
    o_pts = g.line_circle_intersect(pb_bc, c_loc7)
    O = o_pts[0] if o_pts[0][1] < o_pts[1][1] else o_pts[1]
    O_low = o_pts[1] if O == o_pts[0] else o_pts[0]
    avoid = [B, C, D, O, O_low]
    d.construct_intersection(g.pick_safe_click_on_line(pb_bc, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_loc7, avoid, bounds=BOUNDS))
    d.label_point(O, "O"); d.select_objects(O_low); d.hide_selected()

    # Circumcircle (O, B) meets line DO at A!
    d.construct_circle(O, B); d.style(color="sky", pattern="dashed", weight="medium")
    c_o = g.Circle(O, g.dist(O, B))
    d.construct_line(D, O); d.style(color="red", pattern="dashed", weight="medium")
    l_do = g.Line(D, O)
    a_pts = g.line_circle_intersect(l_do, c_o)
    A = a_pts[0] if a_pts[0][1] < a_pts[1][1] else a_pts[1]
    A_low = a_pts[1] if A == a_pts[0] else a_pts[0]
    avoid2 = avoid + [A, A_low]
    d.construct_intersection(g.pick_safe_click_on_line(l_do, avoid2, bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_o, avoid2, bounds=BOUNDS))
    d.label_point(A, "A")

    r.draw_triangle(d, A, B, C, color="blue", weight="thick")
    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch01_rev_ex08.png")
    d.drag_vertex(D, [(790, 980), (875, 980), (830, 980)], step_dur=0.55)
    d.finish_problem("sketches/ch01/rev_ex08_tri_BC_B_circumdiam_trace.gsp")


# Rev. 9: Triangle ABC given incircle (I, r), midpoint Ma of base BC, and point P on ext bisector of B!
def build_r09(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_rev_ex09_tri_incircle_mid_extbis.mp4")
    I, Rpt = (960, 880), (1070, 880)  # r = 110
    Ma = (980, 990)  # Wait: Ma must be OUTSIDE (I, r) -> dist > 110! Place Ma = (1030, 1005) (dist=143)
    Ma = (1040, 1000)  # dist(I, Ma) = hypot(80, 120) = 144.2 > 110!
    P = (640, 1080)    # point on external bisector of B (below-left)
    d.add_point(I, "I"); d.add_point(Rpt); d.add_point(Ma, "Ma"); d.add_point(P, "P")
    c_i = g.Circle(I, 110.0)
    d.construct_circle(I, Rpt); d.style(color="green", pattern="solid", weight="medium")

    # Line BC is a tangent from Ma to (I, r)!
    d.invoke_tool("Tangents (Pt to Circle)", I, Rpt, Ma)
    t_m = g.tangent_points_from_point(Ma, c_i)
    # Pick lower tangent (larger y -> horizontal-ish base below I!)
    T_bc = t_m[0] if t_m[0][1] > t_m[1][1] else t_m[1]
    l_bc = g.Line(Ma, T_bc)

    # Thales circle on diameter IP meets base line BC at vertex B (since <IBP = 90)!
    d.construct_segment(I, P); d.style(color="sky", pattern="dashed", weight="thin")
    M_ip = g.midpoint(I, P); d.construct_midpoint(M_ip)
    d.construct_circle(M_ip, I); d.style(color="sky", pattern="dashed", weight="thin")
    thales = g.Circle(M_ip, g.dist(M_ip, I))
    b_pts = g.line_circle_intersect(l_bc, thales)
    B = b_pts[0] if b_pts[0][0] < b_pts[1][0] else b_pts[1]
    B_other = b_pts[1] if B == b_pts[0] else b_pts[0]
    avoid = [I, Rpt, Ma, P, T_bc, M_ip, B, B_other]
    d.construct_intersection(g.pick_safe_click_on_line(l_bc, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_circle(thales, avoid, bounds=BOUNDS))
    d.label_point(B, "B"); d.select_objects(B_other, M_ip); d.hide_selected()

    # C = reflection of B across Ma!
    C = r.reflect_point_across_point(d, B, Ma, label="C")

    # Second tangents from B and C to (I, r) meet at A!
    d.invoke_tool("Tangents (Pt to Circle)", I, Rpt, B)
    d.invoke_tool("Tangents (Pt to Circle)", I, Rpt, C)
    tb = g.tangent_points_from_point(B, c_i)
    T_ba = tb[0] if g.dist(tb[0], T_bc) > g.dist(tb[1], T_bc) else tb[1]
    tc = g.tangent_points_from_point(C, c_i)
    T_ca = tc[0] if g.dist(tc[0], T_bc) > g.dist(tc[1], T_bc) else tc[1]
    l_ba, l_ca = g.Line(B, T_ba), g.Line(C, T_ca)
    A = g.line_line_intersect(l_ba, l_ca)
    avoid2 = [I, Rpt, Ma, P, B, C, A, T_bc, T_ba, T_ca]
    d.construct_intersection(g.pick_safe_click_on_line(l_ba, avoid2, bounds=BOUNDS),
                             g.pick_safe_click_on_line(l_ca, avoid2, bounds=BOUNDS), "A")

    r.draw_triangle(d, A, B, C, color="blue", weight="thick")
    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch01_rev_ex09.png")
    d.drag_vertex(P, [(680, 1110), (610, 1050), (640, 1080)], step_dur=0.55)
    d.finish_problem("sketches/ch01/rev_ex09_tri_incircle_mid_extbis.gsp")


# Rev. 10: Triangle ABC given base line u, pt D on circumcircle, pt E on side AB, R, and base a!
def build_r10(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_rev_ex10_tri_line_D_E_R_a.mp4")
    r1, r2, seg_r, lr = r.add_given_segment(d, (220, 200), (480, 200))  # R = 260
    a1, a2, seg_a, la = r.add_given_segment(d, (220, 265), (620, 265))  # a = 400 -> a/2 = 200 -> d = sqrt(260^2-200^2)=166.1
    ma = g.midpoint(a1, a2); d.construct_midpoint(ma)
    d.construct_segment(a1, ma); half_a = g.midpoint(a1, ma)

    # Right triangle (leg a/2, hyp R) -> distance d from O to line u!
    T0 = (700, 420)
    d.add_point(T0)
    T1 = r.lay_off_on_ray(d, T0, (1040, 420), half_a, la / 2.0)
    d.construct_segment(T0, T1); d.construct_perp(T0, g.midpoint(T0, T1))
    d.construct_circle_by_radius(T1, seg_r); c_r = g.Circle(T1, lr)
    ld = math.sqrt(lr * lr - (la / 2.0) ** 2)
    T2 = (T0[0], T0[1] + ld); T2_up = (T0[0], T0[1] - ld)
    cr_pt = g.pick_safe_click_on_circle(c_r, [T0, T1, T2, T2_up], bounds=BOUNDS)
    d.construct_intersection(cr_pt, (T0[0], T2[1] + 90))
    d.select_objects(cr_pt, T2_up); d.hide_selected()
    d.construct_segment(T0, T2); seg_d = g.midpoint(T0, T2)

    U1, U2 = (460, 1020), (1560, 1020)
    D, E = (1180, 680), (880, 820)
    d.add_point(U1); d.add_point(U2); d.add_point(D, "D"); d.add_point(E, "E")
    d.construct_line(U1, U2); d.style(color="black", pattern="dashed", weight="medium")

    _, par_d = r.construct_parallel_at_distance(d, U1, U2, seg_d, ld, above=True, line_exists=True, color="green")
    d.construct_circle_by_radius(D, seg_r); d.style(color="green", pattern="dashed", weight="medium")
    c_d = g.Circle(D, lr)
    o_pts = g.line_circle_intersect(par_d, c_d)
    O = o_pts[0] if o_pts[0][0] < o_pts[1][0] else o_pts[1]
    O_other = o_pts[1] if O == o_pts[0] else o_pts[0]
    avoid = [U1, U2, D, E, O, O_other]
    d.construct_intersection(g.pick_safe_click_on_line(par_d, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_d, avoid, bounds=BOUNDS))
    d.label_point(O, "O"); d.select_objects(O_other); d.hide_selected()

    d.construct_circle(O, D); d.style(color="sky", pattern="dashed", weight="medium")
    c_o = g.Circle(O, lr)
    b_pts = g.line_circle_intersect(g.Line(U1, U2), c_o)
    B = b_pts[0] if b_pts[0][0] < b_pts[1][0] else b_pts[1]
    C = b_pts[1] if B == b_pts[0] else b_pts[0]
    avoid2 = [U1, U2, D, E, O, B, C]
    d.construct_intersection(g.pick_safe_click_on_line(g.Line(U1, U2), avoid2, bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_o, avoid2, bounds=BOUNDS))
    d.label_point(B, "B"); d.label_point(C, "C")

    d.construct_line(B, E); d.style(color="sky", pattern="dashed", weight="thin")
    l_be = g.Line(B, E)
    a_pts = g.line_circle_intersect(l_be, c_o)
    A = a_pts[0] if g.dist(a_pts[0], B) > g.dist(a_pts[1], B) else a_pts[1]
    avoid3 = avoid2 + [A]
    d.construct_intersection(g.pick_safe_click_on_line(l_be, avoid3, bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_o, avoid3, bounds=BOUNDS), "A")

    r.draw_triangle(d, A, B, C, color="blue", weight="thick")
    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch01_rev_ex10.png")
    d.drag_vertex(E, [(920, 780), (850, 860), (880, 820)], step_dur=0.55)
    d.finish_problem("sketches/ch01/rev_ex10_tri_line_D_E_R_a.gsp")


# Rev. 11: In given triangle ABC inscribe an equilateral triangle PQR of given side s!
# (For P on BC, rotating AB by 60 deg around P meets AC at Q(P) affinely -> vector PQ traces a line Q1 Q2'!)
def build_r11(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_rev_ex11_inscribed_equilateral_area.mp4")
    s1, s2, seg_s, ls = r.add_given_segment(d, (220, 200), (580, 200))  # s = 360

    B, C, A = (700, 1020), (1340, 1020), (880, 520)  # angle B=70.2 -> +60 rot hits AC well above C!
    d.add_point(A, "A"); d.add_point(B, "B"); d.add_point(C, "C")
    r.draw_triangle(d, A, B, C, color="black", weight="thick")

    # Build a fixed 60-deg direction line L60 = rotation of AB by +60 deg (clockwise in screen coords, i.e. toward AC)!
    Mab = g.midpoint(A, B); d.construct_midpoint(Mab)
    d.construct_circle(B, Mab); d.construct_circle(Mab, B)
    cb, cm = g.Circle(B, g.dist(B, Mab)), g.Circle(Mab, g.dist(B, Mab))
    w_pts = g.circle_circle_intersect(cb, cm)
    W = w_pts[0] if w_pts[0][0] > w_pts[1][0] else w_pts[1]
    W_other = w_pts[1] if W == w_pts[0] else w_pts[0]
    avoid = [A, B, C, Mab, W, W_other]
    cb_pt = g.pick_safe_click_on_circle(cb, avoid, bounds=BOUNDS)
    cm_pt = g.pick_safe_click_on_circle(cm, avoid, bounds=BOUNDS)
    d.construct_intersection(cb_pt, cm_pt)
    d.select_objects(cb_pt, cm_pt, W_other, Mab); d.hide_selected()

    # Trial 1 at P1 = B: line B W meets AC at Q1!
    d.construct_line(B, W); d.style(color="sky", pattern="dashed", weight="thin")
    l_bw = g.Line(B, W)
    Q1 = g.line_line_intersect(l_bw, g.Line(A, C))
    d.construct_intersection(g.pick_safe_click_on_line(l_bw, [A, B, C, W, Q1], bounds=BOUNDS),
                             g.lerp(A, C, 0.2), "Q1")

    # Trial 2 at P2 = lerp(B, C, 0.35): rotate K = lerp(B, A, 0.35) by +60 deg around P2 -> Kp!
    P2 = g.lerp(B, C, 0.35)
    K = g.lerp(B, A, 0.35)
    d.add_point(P2, "P2"); d.add_point(K)
    d.construct_circle(P2, K); d.construct_circle(K, P2)
    cp2, ck = g.Circle(P2, g.dist(P2, K)), g.Circle(K, g.dist(P2, K))
    kp_pts = g.circle_circle_intersect(cp2, ck)
    # Check orientation: B->W rotated B->Mab CLOCKWISE in screen coords (angle from B->A is -63.4 deg, +60 deg -> -3.4 deg!)
    # Check which kp_pts has cross(P2->K, P2->Kp) > 0 (clockwise in screen coords)!
    c0 = (K[0] - P2[0]) * (kp_pts[0][1] - P2[1]) - (K[1] - P2[1]) * (kp_pts[0][0] - P2[0])
    Kp = kp_pts[0] if c0 > 0 else kp_pts[1]
    Kp_other = kp_pts[1] if Kp == kp_pts[0] else kp_pts[0]
    avoid2 = [A, B, C, W, Q1, P2, K, Kp, Kp_other]
    cp2_pt = g.pick_safe_click_on_circle(cp2, avoid2, bounds=BOUNDS)
    ck_pt = g.pick_safe_click_on_circle(ck, avoid2, bounds=BOUNDS)
    d.construct_intersection(cp2_pt, ck_pt)
    d.select_objects(cp2_pt, ck_pt, Kp_other, K); d.hide_selected()

    # rot_{P2, +60}(AB) is the line through Kp parallel to BW -> meets AC at Q2!
    d.construct_parallel(Kp, g.midpoint(B, W)); d.style(color="sky", pattern="dashed", weight="thin")
    l_rot2 = g.parallel_line(Kp, l_bw)
    Q2 = g.line_line_intersect(l_rot2, g.Line(A, C))
    d.construct_intersection(g.pick_safe_click_on_line(l_rot2, avoid2 + [Q2], bounds=BOUNDS),
                             g.lerp(A, C, 0.65), "Q2")

    # Translate vector P2 -> Q2 to start at B: parallelogram P2 Q2 Q2' B -> Q2' = B + (Q2 - P2)!
    d.construct_segment(P2, Q2); d.style(color="sky", pattern="dashed", weight="thin")
    d.construct_parallel(B, g.midpoint(P2, Q2))
    d.construct_parallel(Q2, g.lerp(B, C, 0.85))
    par_b = g.parallel_line(B, g.Line(P2, Q2))
    par_q2 = g.parallel_line(Q2, g.Line(B, C))
    Q2p = g.line_line_intersect(par_b, par_q2)
    avoid3 = [A, B, C, W, Q1, P2, Kp, Q2, Q2p]
    d.construct_intersection(g.pick_safe_click_on_line(par_b, avoid3, bounds=BOUNDS),
                             g.pick_safe_click_on_line(par_q2, avoid3, bounds=BOUNDS), "Q2'")

    # Line Q1 Q2' meets circle (B, s) at Q' -> ratio Q1 Q' : Q1 Q2' transfers linearly to B P : B P2!
    d.construct_line(Q1, Q2p); d.style(color="green", pattern="dashed", weight="medium")
    d.construct_circle_by_radius(B, seg_s); d.style(color="green", pattern="dashed", weight="medium")
    l_loc = g.Line(Q1, Q2p); c_s = g.Circle(B, ls)
    qp_pts = g.line_circle_intersect(l_loc, c_s)
    # Pick Q' with smaller parameter t > 0 (closer to segment Q1 Q2'!)
    t0 = ((qp_pts[0][0] - Q1[0]) * (Q2p[0] - Q1[0]) + (qp_pts[0][1] - Q1[1]) * (Q2p[1] - Q1[1])) / max(1e-9, g.dist(Q1, Q2p) ** 2)
    t1 = ((qp_pts[1][0] - Q1[0]) * (Q2p[0] - Q1[0]) + (qp_pts[1][1] - Q1[1]) * (Q2p[1] - Q1[1])) / max(1e-9, g.dist(Q1, Q2p) ** 2)
    Qp = qp_pts[0] if abs(t0 - 1.0) < abs(t1 - 1.0) else qp_pts[1]
    Qp_other = qp_pts[1] if Qp == qp_pts[0] else qp_pts[0]
    avoid4 = avoid3 + [Qp, Qp_other]
    d.construct_intersection(g.pick_safe_click_on_line(l_loc, avoid4, bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_s, avoid4, bounds=BOUNDS))
    d.label_point(Qp, "Q'"); d.select_objects(Qp_other); d.hide_selected()

    # Wait: how does Q' give P and Q? Remember Q - Q1 = t*(Q2 - Q1) and Q' - Q1 = t*(Q2' - Q1)!!
    # So join Q2' Q2 (= parallel to BC!) and draw parallel through Q' to Q2' Q2 -> meets AC at Q? NO!
    # Wait: Q1 is ALREADY ON AC, and Q2 is ON AC!! So Q2' -> Q2 is a segment from Q2' to AC!
    # By Thales on triangle Q1 Q2' Q2, the parallel through Q' to Q2' Q2 (= BC!!) meets line Q1 Q2 (= AC!!) AT THE EXACT VERTEX Q!!
    # OH!! MY!! GOD!! IT'S ONE SINGLE PARALLEL LINE!!
    d.construct_parallel(Qp, g.lerp(B, C, 0.85)); d.style(color="sky", pattern="dashed", weight="thin")
    par_qp = g.parallel_line(Qp, g.Line(B, C))
    Q = g.line_line_intersect(par_qp, g.Line(A, C))
    d.construct_intersection(g.pick_safe_click_on_line(par_qp, avoid4 + [Q], bounds=BOUNDS),
                             g.lerp(A, C, 0.85), "Q")

    # P lies on BC with PQ || B Q'!
    d.construct_line(B, Qp); d.style(color="sky", pattern="dashed", weight="thin")
    d.construct_parallel(Q, g.midpoint(B, Qp)); d.style(color="sky", pattern="dashed", weight="thin")
    par_q = g.parallel_line(Q, g.Line(B, Qp))
    P = g.line_line_intersect(par_q, g.Line(B, C))
    d.construct_intersection(g.pick_safe_click_on_line(par_q, avoid4 + [Q, P], bounds=BOUNDS),
                             g.lerp(B, C, 0.65), "P")

    # R = intersection of circle (P, Q) and circle (Q, P) on AB!
    d.construct_circle(P, Q); d.construct_circle(Q, P)
    cp, cq = g.Circle(P, ls), g.Circle(Q, ls)
    r_pts = g.circle_circle_intersect(cp, cq)
    R = r_pts[0] if g.Line(A, B).point_at(0) and abs((r_pts[0][0]-A[0])*(B[1]-A[1]) - (r_pts[0][1]-A[1])*(B[0]-A[0])) < abs((r_pts[1][0]-A[0])*(B[1]-A[1]) - (r_pts[1][1]-A[1])*(B[0]-A[0])) else r_pts[1]
    R_other = r_pts[1] if R == r_pts[0] else r_pts[0]
    avoid5 = [A, B, C, P, Q, R, R_other]
    cp_pt = g.pick_safe_click_on_circle(cp, avoid5, bounds=BOUNDS)
    cq_pt = g.pick_safe_click_on_circle(cq, avoid5, bounds=BOUNDS)
    d.construct_intersection(cp_pt, cq_pt)
    d.label_point(R, "R"); d.select_objects(cp_pt, cq_pt, R_other); d.hide_selected()

    r.draw_triangle(d, P, Q, R, color="blue", weight="thick")
    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch01_rev_ex11.png")
    d.drag_vertex(s2, [(530, 200), (470, 200), (500, 200)], step_dur=0.55)
    d.finish_problem("sketches/ch01/rev_ex11_inscribed_equilateral_area.gsp")


# Rev. 12: Circle of radius r through P intercepting chord of length c on line l
def build_r12(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_rev_ex12_circle_r_pt_chord.mp4")
    r1, r2, seg_r, lr = r.add_given_segment(d, (220, 200), (440, 200))  # r = 220
    c1, c2, seg_c, lc = r.add_given_segment(d, (220, 265), (500, 265))  # c = 280 -> c/2 = 140 -> d = 169.7
    mc = g.midpoint(c1, c2); d.construct_midpoint(mc)
    d.construct_segment(c1, mc); half_c = g.midpoint(c1, mc)

    T0 = (700, 420); d.add_point(T0)
    T1 = r.lay_off_on_ray(d, T0, (1040, 420), half_c, lc / 2.0)
    d.construct_segment(T0, T1); d.construct_perp(T0, g.midpoint(T0, T1))
    d.construct_circle_by_radius(T1, seg_r); c_r = g.Circle(T1, lr)
    ld = math.sqrt(lr * lr - (lc / 2.0) ** 2)
    T2 = (T0[0], T0[1] + ld); T2_up = (T0[0], T0[1] - ld)
    cr_pt = g.pick_safe_click_on_circle(c_r, [T0, T1, T2, T2_up], bounds=BOUNDS)
    d.construct_intersection(cr_pt, (T0[0], T2[1] + 90))
    d.select_objects(cr_pt, T2_up); d.hide_selected()
    d.construct_segment(T0, T2); seg_d = g.midpoint(T0, T2)

    L1, L2 = (420, 1040), (1600, 1040)
    P = (1020, 740)
    d.add_point(L1); d.add_point(L2); d.add_point(P, "P")
    d.construct_line(L1, L2); d.style(color="black", pattern="solid", weight="thick")

    _, par_d = r.construct_parallel_at_distance(d, L1, L2, seg_d, ld, above=True, line_exists=True, color="green")
    d.construct_circle_by_radius(P, seg_r); d.style(color="green", pattern="dashed", weight="medium")
    c_p = g.Circle(P, lr)
    O1, O2 = g.line_circle_intersect(par_d, c_p)
    avoid = [L1, L2, P, O1, O2]
    d.construct_intersection(g.pick_safe_click_on_line(par_d, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_p, avoid, bounds=BOUNDS))
    d.label_point(O1, "O1"); d.label_point(O2, "O2")

    d.construct_circle(O1, P); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_circle(O2, P); d.style(color="blue", pattern="solid", weight="thick")
    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch01_rev_ex12.png")
    d.drag_vertex(P, [(1080, 760), (960, 720), (1020, 740)], step_dur=0.55)
    d.finish_problem("sketches/ch01/rev_ex12_circle_r_pt_chord.gsp")


# Rev. 13: Circle tangent to two concentric circles (O, r1), (O, r2) and passing through P
def build_r13(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_rev_ex13_circle_tangent_concentric.mp4")
    O, R1, R2 = (980, 820), (1120, 820), (1380, 820)  # r1 = 140, r2 = 400 -> r = 130, mid = 270
    P = (1180, 680)  # dist(O, P) = 244 inside annulus [140..400]!
    d.add_point(O, "O"); d.add_point(R1); d.add_point(R2); d.add_point(P, "P")
    d.construct_circle(O, R1); d.style(color="black", pattern="solid", weight="thick")
    d.construct_circle(O, R2); d.style(color="black", pattern="solid", weight="thick")

    d.construct_segment(R1, R2); d.style(color="sky", pattern="dashed", weight="thin")
    M = g.midpoint(R1, R2); d.construct_midpoint(M, "M")
    d.construct_segment(R1, M); seg_r = g.midpoint(R1, M); lr = 130.0
    d.construct_circle(O, M); d.style(color="green", pattern="dashed", weight="medium")
    d.construct_circle_by_radius(P, seg_r); d.style(color="green", pattern="dashed", weight="medium")
    c_mid, c_p = g.Circle(O, 270.0), g.Circle(P, lr)
    X1, X2 = g.circle_circle_intersect(c_mid, c_p)
    avoid = [O, R1, R2, P, M, X1, X2]
    d.construct_intersection(g.pick_safe_click_on_circle(c_mid, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_p, avoid, bounds=BOUNDS))
    d.label_point(X1, "X1"); d.label_point(X2, "X2")

    d.construct_circle(X1, P); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_circle(X2, P); d.style(color="blue", pattern="solid", weight="thick")
    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch01_rev_ex13.png")
    d.drag_vertex(P, [(1210, 650), (1140, 710), (1180, 680)], step_dur=0.55)
    d.finish_problem("sketches/ch01/rev_ex13_circle_tangent_concentric.gsp")


def main() -> None:
    which = sys.argv[1:] or [
        "r01", "r02", "r03", "r04", "r05", "r06", "r07",
        "r08", "r09", "r10", "r11", "r12", "r13",
    ]
    host, port, pw = discover_vnc_endpoint()
    vnc = VNCClient(host, port, pw)
    vnc.connect()
    d = GSPDriver(vnc, speed=1.20)
    jobs = {
        "r01": build_r01, "r02": build_r02, "r03": build_r03, "r04": build_r04,
        "r05": build_r05, "r06": build_r06, "r07": build_r07, "r08": build_r08,
        "r09": build_r09, "r10": build_r10, "r11": build_r11, "r12": build_r12, "r13": build_r13,
    }
    for key in which:
        print(f"=== Running {key} ===", flush=True)
        jobs[key](d)
    vnc.close()
    print("REV CONSTRUCTIONS 1-13 COMPLETE!", flush=True)


if __name__ == "__main__":
    main()

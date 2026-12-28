"""
Chapter I, Section D (Part 3) — Indirect Elements: §21 (Ex. 1-6) & §22 (Ex. 1-4)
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


def _bisect_given_angle(d: GSPDriver, v: g.Pt, p1: g.Pt, p2: g.Pt) -> g.Pt:
    rad = g.dist(v, p1)
    d.construct_angle_bisector(p1, v, p2); d.style(color="sky", pattern="dashed", weight="thin")
    bis = g.angle_bisector(p1, v, p2)
    bx, by = bis.direction()
    M = (v[0] + bx * rad, v[1] + by * rad)
    d.construct_circle(v, p1)
    c = g.Circle(v, rad)
    c_pt = g.pick_safe_click_on_circle(c, [v, p1, p2, M], bounds=BOUNDS)
    d.construct_intersection(c_pt, (v[0] + bx * (rad * 0.6), v[1] + by * (rad * 0.6)))
    d.select_objects(c_pt); d.hide_selected()
    return M


def _make_90_minus_half(d: GSPDriver, v: g.Pt, p1: g.Pt, p2: g.Pt) -> tuple[g.Pt, g.Pt, g.Pt]:
    M = _bisect_given_angle(d, v, p1, p2)
    rad = g.dist(v, p1)
    d.construct_perp(v, g.midpoint(v, p1)); d.style(color="sky", pattern="dashed", weight="thin")
    d.construct_circle(v, p1)
    c = g.Circle(v, rad)
    U = (v[0], v[1] - rad)
    U_low = (v[0], v[1] + rad)
    c_pt = g.pick_safe_click_on_circle(c, [v, p1, p2, M, U, U_low], bounds=BOUNDS)
    d.construct_intersection(c_pt, (v[0], U[1] - 60))
    d.select_objects(c_pt, U_low); d.hide_selected()
    d.construct_segment(v, U); d.style(color="green", pattern="dashed", weight="thin")
    d.construct_segment(v, M); d.style(color="green", pattern="dashed", weight="thin")
    return (v, U, M)


def _build_right_tri_leg_ang(
    d: GSPDriver, base_pt: g.Pt, seg_leg: g.Pt, len_leg: float, vA: g.Pt, ap1: g.Pt, ap2: g.Pt,
    label_base: str = "B", label_g: str = "G", label_h: str = "H",
) -> tuple[g.Pt, g.Pt]:
    """
    Build right triangle BGH with right angle at G, leg BG = len_leg (going UP),
    acute angle <BHG = <A = (ap1-vA-ap2), so hypotenuse BH lies along horizontal ray base_pt -> +x?
    Wait: easier! Put leg BG vertical UP from B=(x, y) to G=(x, y-len_leg)? No, put BG horizontal?
    Let's put G at (x, y), leg GB going UP (x, y - len_leg) or left, and ray GH going right!
    Actually if we put B at base_pt, draw ray BX right, parallel at distance len_leg above BX:
    even cleaner! Put right-angle vertex G at base_pt, lay off GB = len_leg UP on vertical perp,
    and lay off angle (90 - A) at B? No: copy angle A at G? Even simpler:
    Place B at base_pt, draw horizontal line l_h through B; at B draw ray BG going UP-RIGHT?
    Wait: if BH is horizontal (B left, H right), then <BHG = A means ray HG goes UP-LEFT at angle A from H->B,
    and BG is perpendicular to HG (so G is on the Thales circle of BH!).
    Even simpler with ZERO Locus 7:
    Start at G = base_pt! Draw horizontal ray GX to the right (will contain H), erect perp UP at G,
    lay off GB = len_leg UP to get B! At B copy angle (90 - A) — OR draw ANY parallel at distance len_leg
    from an angled ray!
    WAIT A SECOND! Put H on ray GX, and B on vertical ray GY at height len_leg above G!
    If we know angle A (with deg1=0, deg2=-A), then at B (on GY), the ray BH going down-right makes
    angle A with horizontal line through B!!
    VERIFY THAT!!
    Horizontal line through B is PARALLEL to GX (line GH)! So alternate interior angles give
    <(horizontal right at B, BH) == <BHG == A!!
    OH THAT IS GENIUS — ZERO COMPLEMENTARY ANGLE COMPUTATION NEEDED!!
    """
    G = base_pt
    X = (G[0] + 600.0, G[1])
    d.add_point(G, label_g); d.add_point(X)
    d.construct_ray(G, X); d.style(color="sky", pattern="dashed", weight="thin")
    d.construct_perp(G, (G[0] + 220.0, G[1])); d.style(color="sky", pattern="dashed", weight="thin")
    B = r.lay_off_on_ray(d, G, (G[0], G[1] - 200.0), seg_leg, len_leg, label=label_base,
                         hide_ray=False, hide_dir_pt=False, ray_already_exists=True)
    # Parallel to GX through B -> horizontal ray to the right from B; copy angle A BELOW it -> ray BH!
    d.construct_parallel(B, (G[0] + 220.0, G[1])); d.style(color="sky", pattern="dashed", weight="thin")
    b_right = (B[0] + 220.0, B[1])
    ray_bh = r.copy_angle_to_ray(d, vA, ap1, ap2, B, b_right, same_orientation=False, ray_dst_exists=True)
    d.style(color="sky", pattern="dashed", weight="thin")
    H = g.line_line_intersect(ray_bh, g.Line(G, X))
    d.construct_intersection(g.midpoint(B, H), (H[0] + 120.0, H[1]), label_h)
    d.select_objects(X, (B[0] + 420.0, B[1])); d.hide_selected()
    d.construct_segment(B, G); d.construct_segment(G, H); d.construct_segment(B, H)
    return (B, H)


# §21 Ex. 1: Triangle ABC given hb+hc, B, C (A = 180-B-C -> right tri BGH gives BH=b+c -> C = ray(B, B) n bis(H)!)
def build_s21_01(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_secD_s21_ex01_tri_hsum_B_C.mp4")
    h1, h2, seg_h, lh = r.add_given_segment(d, (220, 200), (500, 200))  # hb+hc = 280
    vB, bp1, bp2 = r.add_given_angle(d, (700, 310), len_ray=105, deg1=0, deg2=-64, label="B0")
    vC, cp1, cp2 = r.add_given_angle(d, (1040, 310), len_ray=105, deg1=0, deg2=-52, label="C0")

    # Construct A = 180 - B - C at V0 = (1440, 410)
    V0 = (1440, 410); Vr, Vl = (1545, 410), (1335, 410)
    d.add_point(V0); d.add_point(Vr); d.add_point(Vl)
    d.construct_line(Vl, Vr); d.style(color="sky", pattern="dashed", weight="thin")
    r1 = r.copy_angle_to_ray(d, vB, bp1, bp2, V0, Vr, same_orientation=True, ray_dst_exists=True)
    u1x, u1y = r1.direction(); U1 = (V0[0] + u1x * 105.0, V0[1] + u1y * 105.0)
    r2 = r.copy_angle_to_ray(d, vC, cp1, cp2, V0, U1, same_orientation=True, ray_dst_exists=True)
    u2x, u2y = r2.direction(); U2 = (V0[0] + u2x * 105.0, V0[1] + u2y * 105.0)
    d.construct_circle(V0, Vr); c_v = g.Circle(V0, 105.0)
    cv_pt = g.pick_safe_click_on_circle(c_v, [V0, Vr, Vl, U2], bounds=BOUNDS)
    d.construct_intersection(cv_pt, (V0[0] + u2x * 150.0, V0[1] + u2y * 150.0))
    d.select_objects(cv_pt); d.hide_selected()
    d.construct_segment(V0, U2); d.style(color="green", pattern="dashed", weight="thin")
    # Angle (Vl - V0 - U2) = A = 64 deg (cross > 0 -> for _build_right_tri_leg_ang which expects cross < 0, pass U2, Vl!)

    G = (720, 1020)
    B, H = _build_right_tri_leg_ang(d, G, seg_h, lh, V0, U2, Vl, "B", "G", "H")

    # Bisector of <BHG meets ray BC (angle B from B->H toward G side, i.e. below BH? No, G is BELOW-left of BH!
    # Check: B=(720, 740), G=(720, 1020), H=(856.6, 1020)! So G is on the LOWER-LEFT side of B->H!
    # Thus bisector of <BHG goes into the interior of tri BGH (same side as G)!
    d.construct_angle_bisector(B, H, G); d.style(color="green", pattern="dashed", weight="medium")
    bis_h = g.angle_bisector(B, H, G)
    # Copy angle B at B onto ray B->H on the G side (cross(BH, BG) > 0 since BH=(+136,+280), BG=(0,+280)?
    # Check cross(BH, BG) = 136*280 - 280*0 = +38080 > 0! vB has cross(bp1-vB, bp2-vB) < 0 -> same_orientation=False!)
    ray_bc = r.copy_angle_to_ray(d, vB, bp1, bp2, B, H, same_orientation=False, ray_dst_exists=True)
    d.style(color="sky", pattern="dashed", weight="thin")

    C = g.line_line_intersect(bis_h, ray_bc)
    avoid = [B, G, H, C]
    d.construct_intersection(g.pick_safe_click_on_line(bis_h, avoid, bounds=BOUNDS),
                             g.midpoint(B, C), "C")

    d.invoke_tool("Perp Bisector", C, H)
    pb = g.perp_bisector(C, H)
    A = g.line_line_intersect(pb, g.Line(B, H))
    pb_pt = g.lerp(A, g.midpoint(C, H), -0.8) if abs(g.lerp(A, g.midpoint(C, H), -0.8)[0] - G[0]) >= 35.0 else g.lerp(A, g.midpoint(C, H), 1.6)
    d.construct_intersection(pb_pt, g.lerp(A, H, 0.52), "A")

    r.draw_triangle(d, A, B, C, color="blue", weight="thick")
    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/secD_s21_ex01.png")
    d.drag_vertex(h2, [(540, 200), (460, 200), (500, 200)], step_dur=0.55)
    d.finish_problem("sketches/ch01/secD_s21_ex01_tri_hsum_B_C.gsp")


# §21 Ex. 2: Triangle ABC given hb+hc, b, c (hypotenuse BH = b+c, leg BG = hb+hc -> C = bis(H) n (A, b)!)
def build_s21_02(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_secD_s21_ex02_tri_hsum_b_c.mp4")
    h1, h2, seg_h, lh = r.add_given_segment(d, (220, 200), (500, 200))  # hb+hc = 280
    b1, b2, seg_b, lb = r.add_given_segment(d, (220, 265), (460, 265))  # b = 240
    c1, c2, seg_c, lc = r.add_given_segment(d, (220, 330), (400, 330))  # c = 180 -> b+c = 420

    B, X = (740, 960), (1560, 960)
    d.add_point(B, "B"); d.add_point(X)
    A = r.lay_off_on_ray(d, B, X, seg_c, lc, label="A", hide_ray=True, hide_dir_pt=False)
    H = r.lay_off_on_ray(d, A, X, seg_b, lb, label="H", hide_ray=True, hide_dir_pt=True, ray_already_exists=False)
    d.construct_segment(B, H); d.style(color="sky", pattern="dashed", weight="medium")

    M = g.midpoint(B, H); d.construct_midpoint(M)
    d.construct_circle(M, B); d.style(color="sky", pattern="dashed", weight="thin")
    thales = g.Circle(M, (lb + lc) / 2.0)
    d.construct_circle_by_radius(B, seg_h); d.style(color="sky", pattern="dashed", weight="thin")
    c_h = g.Circle(B, lh)
    g_pts = g.circle_circle_intersect(thales, c_h)
    G = g_pts[0] if g_pts[0][1] < g_pts[1][1] else g_pts[1]
    G_low = g_pts[1] if G == g_pts[0] else g_pts[0]
    avoid = [B, A, H, M, G, G_low]
    d.construct_intersection(g.pick_safe_click_on_circle(thales, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_h, avoid, bounds=BOUNDS))
    d.label_point(G, "G"); d.select_objects(G_low, M); d.hide_selected()

    # Bisector of <BHG meets circle (A, H) = (A, b) at C!
    d.construct_angle_bisector(B, H, G); d.style(color="green", pattern="dashed", weight="medium")
    bis_h = g.angle_bisector(B, H, G)
    d.construct_circle(A, H); d.style(color="sky", pattern="dashed", weight="medium")
    c_b = g.Circle(A, lb)
    c_pts = g.line_circle_intersect(bis_h, c_b)
    C = c_pts[0] if g.dist(c_pts[0], H) > g.dist(c_pts[1], H) else c_pts[1]
    avoid2 = [B, A, H, G, C]
    d.construct_intersection(g.pick_safe_click_on_line(bis_h, avoid2, bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_b, avoid2, bounds=BOUNDS), "C")

    r.draw_triangle(d, A, B, C, color="blue", weight="thick")
    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/secD_s21_ex02.png")
    d.drag_vertex(h2, [(540, 200), (450, 200), (500, 200)], step_dur=0.55)
    d.finish_problem("sketches/ch01/secD_s21_ex02_tri_hsum_b_c.gsp")


# §21 Ex. 3: Triangle ABC given hb+hc, b, A
def build_s21_03(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_secD_s21_ex03_tri_hsum_b_A.mp4")
    h1, h2, seg_h, lh = r.add_given_segment(d, (220, 200), (500, 200))  # hb+hc = 280
    b1, b2, seg_b, lb = r.add_given_segment(d, (220, 265), (410, 265))  # b = 190
    vA, ap1, ap2 = r.add_given_angle(d, (920, 310), len_ray=105, deg1=0, deg2=-52, label="A0")

    G = (760, 1020)
    B, H = _build_right_tri_leg_ang(d, G, seg_h, lh, vA, ap1, ap2, "B", "G", "H")
    # BH = 280 / sin(52) = 355.3 > b = 190! Lay off HA = b from H toward B!
    A = r.lay_off_on_ray(d, H, B, seg_b, lb, label="A", hide_ray=True, hide_dir_pt=False, ray_already_exists=False)
    d.construct_angle_bisector(B, H, G); d.style(color="green", pattern="dashed", weight="medium")
    bis_h = g.angle_bisector(B, H, G)
    d.construct_circle(A, H); d.style(color="sky", pattern="dashed", weight="medium")
    c_b = g.Circle(A, lb)
    c_pts = g.line_circle_intersect(bis_h, c_b)
    C = c_pts[0] if g.dist(c_pts[0], H) > g.dist(c_pts[1], H) else c_pts[1]
    avoid = [B, G, H, A, C]
    d.construct_intersection(g.pick_safe_click_on_line(bis_h, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_b, avoid, bounds=BOUNDS), "C")

    r.draw_triangle(d, A, B, C, color="blue", weight="thick")
    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/secD_s21_ex03.png")
    d.drag_vertex(b2, [(440, 265), (370, 265), (410, 265)], step_dur=0.55)
    d.finish_problem("sketches/ch01/secD_s21_ex03_tri_hsum_b_A.gsp")


# §21 Ex. 4: Triangle ABC given hb+hc, b+c, a
def build_s21_04(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_secD_s21_ex04_tri_hsum_sum_a.mp4")
    h1, h2, seg_h, lh = r.add_given_segment(d, (220, 200), (500, 200))  # hb+hc = 280
    s1, s2, seg_s, ls = r.add_given_segment(d, (220, 265), (620, 265))  # b+c = 400
    a1, a2, seg_a, la = r.add_given_segment(d, (220, 330), (500, 330))  # a = 280

    B, X = (740, 960), (1540, 960)
    d.add_point(B, "B"); d.add_point(X)
    H = r.lay_off_on_ray(d, B, X, seg_s, ls, label="H")
    d.construct_segment(B, H); d.style(color="sky", pattern="dashed", weight="medium")

    M = g.midpoint(B, H); d.construct_midpoint(M)
    d.construct_circle(M, B); d.style(color="sky", pattern="dashed", weight="thin")
    thales = g.Circle(M, ls / 2.0)
    d.construct_circle_by_radius(B, seg_h); d.style(color="sky", pattern="dashed", weight="thin")
    c_h = g.Circle(B, lh)
    g_pts = g.circle_circle_intersect(thales, c_h)
    G = g_pts[0] if g_pts[0][1] < g_pts[1][1] else g_pts[1]
    G_low = g_pts[1] if G == g_pts[0] else g_pts[0]
    avoid = [B, H, M, G, G_low]
    d.construct_intersection(g.pick_safe_click_on_circle(thales, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_h, avoid, bounds=BOUNDS))
    d.label_point(G, "G"); d.select_objects(G_low, M); d.hide_selected()

    d.construct_angle_bisector(B, H, G); d.style(color="green", pattern="dashed", weight="medium")
    bis_h = g.angle_bisector(B, H, G)
    d.construct_circle_by_radius(B, seg_a); d.style(color="sky", pattern="dashed", weight="medium")
    c_a = g.Circle(B, la)
    c_pts = g.line_circle_intersect(bis_h, c_a)
    C = c_pts[0] if g.dist(c_pts[0], H) < g.dist(c_pts[1], H) else c_pts[1]
    C_other = c_pts[1] if C == c_pts[0] else c_pts[0]
    avoid2 = [B, H, G, C, C_other]
    d.construct_intersection(g.pick_safe_click_on_line(bis_h, avoid2, bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_a, avoid2, bounds=BOUNDS))
    d.label_point(C, "C"); d.select_objects(C_other); d.hide_selected()

    d.invoke_tool("Perp Bisector", C, H)
    pb = g.perp_bisector(C, H)
    A = g.line_line_intersect(pb, g.Line(B, H))
    d.construct_intersection(g.pick_safe_click_on_line(pb, [B, H, G, C, A], bounds=BOUNDS), g.lerp(B, A, 0.4), "A")

    r.draw_triangle(d, A, B, C, color="blue", weight="thick")
    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/secD_s21_ex04.png")
    d.drag_vertex(a2, [(540, 330), (460, 330), (500, 330)], step_dur=0.55)
    d.finish_problem("sketches/ch01/secD_s21_ex04_tri_hsum_sum_a.gsp")


# §21 Ex. 5: Triangle ABC given hb+hc, b+c, B-C (bis(H) n Locus 7 on BH for 90-(B-C)/2 -> C!)
def build_s21_05(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_secD_s21_ex05_tri_hsum_sum_diffBC.mp4")
    h1, h2, seg_h, lh = r.add_given_segment(d, (220, 200), (500, 200))  # hb+hc = 280
    s1, s2, seg_s, ls = r.add_given_segment(d, (220, 265), (620, 265))  # b+c = 400
    vD, dp1, dp2 = r.add_given_angle(d, (940, 320), len_ray=125, deg1=0, deg2=-36, label="d0")
    v90, u90, m90 = _make_90_minus_half(d, vD, dp1, dp2)  # 72 deg

    B, X = (740, 960), (1540, 960)
    d.add_point(B, "B"); d.add_point(X)
    H = r.lay_off_on_ray(d, B, X, seg_s, ls, label="H")
    d.construct_segment(B, H); d.style(color="sky", pattern="dashed", weight="medium")

    M = g.midpoint(B, H); d.construct_midpoint(M)
    d.construct_circle(M, B); d.style(color="sky", pattern="dashed", weight="thin")
    thales = g.Circle(M, ls / 2.0)
    d.construct_circle_by_radius(B, seg_h); d.style(color="sky", pattern="dashed", weight="thin")
    c_h = g.Circle(B, lh)
    g_pts = g.circle_circle_intersect(thales, c_h)
    G = g_pts[0] if g_pts[0][1] < g_pts[1][1] else g_pts[1]
    G_low = g_pts[1] if G == g_pts[0] else g_pts[0]
    avoid = [B, H, M, G, G_low]
    d.construct_intersection(g.pick_safe_click_on_circle(thales, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_h, avoid, bounds=BOUNDS))
    d.label_point(G, "G"); d.select_objects(G_low, M); d.hide_selected()

    d.construct_angle_bisector(B, H, G); d.style(color="green", pattern="dashed", weight="medium")
    bis_h = g.angle_bisector(B, H, G)
    _, c_loc7 = r.construct_locus7_circle(d, B, H, v90, u90, m90, above=True, seg_ab_exists=True, color="green")
    c_pts = g.line_circle_intersect(bis_h, c_loc7)
    C = c_pts[0] if g.dist(c_pts[0], H) > g.dist(c_pts[1], H) else c_pts[1]
    avoid2 = [B, H, G, C]
    d.construct_intersection(g.pick_safe_click_on_line(bis_h, avoid2, bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_loc7, avoid2, bounds=BOUNDS), "C")

    d.invoke_tool("Perp Bisector", C, H)
    pb = g.perp_bisector(C, H)
    A = g.line_line_intersect(pb, g.Line(B, H))
    d.construct_intersection(g.pick_safe_click_on_line(pb, [B, H, G, C, A], bounds=BOUNDS), g.lerp(B, A, 0.4), "A")

    r.draw_triangle(d, A, B, C, color="blue", weight="thick")
    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/secD_s21_ex05.png")
    d.drag_vertex(h2, [(540, 200), (450, 200), (500, 200)], step_dur=0.55)
    d.finish_problem("sketches/ch01/secD_s21_ex05_tri_hsum_sum_diffBC.gsp")


# §21 Ex. 6: Triangle ABC given hb+hc, b-c, A (right tri BGH gives BH=b+c -> lay off HK=b-c -> A=mid(B,K) -> C=bis(H) n (A,H)!)
def build_s21_06(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_secD_s21_ex06_tri_hsum_diff_A.mp4")
    h1, h2, seg_h, lh = r.add_given_segment(d, (220, 200), (500, 200))  # hb+hc = 280
    d1, d2, seg_d, ld = r.add_given_segment(d, (220, 265), (320, 265))  # b-c = 100
    vA, ap1, ap2 = r.add_given_angle(d, (920, 310), len_ray=105, deg1=0, deg2=-52, label="A0")

    G = (760, 1020)
    B, H = _build_right_tri_leg_ang(d, G, seg_h, lh, vA, ap1, ap2, "B", "G", "H")
    # Lay off HK = b-c from H toward B, then BK = 2c -> A = midpoint(B, K) has BA=c, HA=b!
    K = r.lay_off_on_ray(d, H, B, seg_d, ld, label="K", hide_ray=True, hide_dir_pt=False, ray_already_exists=False)
    d.construct_segment(B, K)
    A = g.midpoint(B, K)
    d.construct_midpoint(A, "A")

    d.construct_angle_bisector(B, H, G); d.style(color="green", pattern="dashed", weight="medium")
    bis_h = g.angle_bisector(B, H, G)
    d.construct_circle(A, H); d.style(color="sky", pattern="dashed", weight="medium")
    c_b = g.Circle(A, g.dist(A, H))
    c_pts = g.line_circle_intersect(bis_h, c_b)
    C = c_pts[0] if g.dist(c_pts[0], H) > g.dist(c_pts[1], H) else c_pts[1]
    avoid = [B, G, H, K, A, C]
    d.construct_intersection(g.pick_safe_click_on_line(bis_h, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_b, avoid, bounds=BOUNDS), "C")

    r.draw_triangle(d, A, B, C, color="blue", weight="thick")
    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/secD_s21_ex06.png")
    d.drag_vertex(d2, [(360, 265), (280, 265), (320, 265)], step_dur=0.55)
    d.finish_problem("sketches/ch01/secD_s21_ex06_tri_hsum_diff_A.gsp")


# §22 Ex. 1: Triangle ABC given hc-hb, B, C (right tri CGH gives CH=b-c -> ext bis at H meets ray CB at B!)
def build_s22_01(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_secD_s22_ex01_tri_hdiff_B_C.mp4")
    h1, h2, seg_h, lh = r.add_given_segment(d, (220, 200), (365, 200))  # hc-hb = 145
    vB, bp1, bp2 = r.add_given_angle(d, (700, 310), len_ray=110, deg1=0, deg2=-86, label="B0")
    vC, cp1, cp2 = r.add_given_angle(d, (1040, 310), len_ray=110, deg1=0, deg2=-38, label="C0")

    # Construct A = 180 - B - C = 56 deg at V0 = (1440, 410) -> (B-C)/2 = 24 deg (clean 24-deg intersection at B!)
    V0 = (1440, 410); Vr, Vl = (1550, 410), (1330, 410)
    d.add_point(V0); d.add_point(Vr); d.add_point(Vl)
    d.construct_line(Vl, Vr); d.style(color="sky", pattern="dashed", weight="thin")
    r1 = r.copy_angle_to_ray(d, vB, bp1, bp2, V0, Vr, same_orientation=True, ray_dst_exists=True)
    u1x, u1y = r1.direction(); U1 = (V0[0] + u1x * 110.0, V0[1] + u1y * 110.0)
    r2 = r.copy_angle_to_ray(d, vC, cp1, cp2, V0, U1, same_orientation=True, ray_dst_exists=True)
    u2x, u2y = r2.direction(); U2 = (V0[0] + u2x * 110.0, V0[1] + u2y * 110.0)
    d.construct_circle(V0, Vr); c_v = g.Circle(V0, 110.0)
    cv_pt = g.pick_safe_click_on_circle(c_v, [V0, Vr, Vl, U2], bounds=BOUNDS)
    d.construct_intersection(cv_pt, (V0[0] + u2x * 150.0, V0[1] + u2y * 150.0))
    d.select_objects(cv_pt); d.hide_selected()
    d.construct_segment(V0, U2); d.style(color="green", pattern="dashed", weight="thin")

    G = (760, 820)
    C, H = _build_right_tri_leg_ang(d, G, seg_h, lh, V0, U2, Vl, "C", "G", "H")
    # Extend CH past H (ray C->H) to point E -> ext angle <EHG = 180 - A; bisector of <EHG is line HB!
    d.construct_line(C, H); d.style(color="sky", pattern="dashed", weight="thin")
    chx, chy = g.Line(C, H).direction()
    E = (H[0] + chx * 140.0, H[1] + chy * 140.0)
    d.add_point(E)  # snaps onto line CH!
    d.construct_angle_bisector(E, H, G); d.style(color="green", pattern="dashed", weight="medium")
    bis_ext = g.angle_bisector(E, H, G)

    # Copy angle C at C onto ray C->H on the G side (cross(CH, CG) > 0 -> same_orientation=False!)
    ray_cb = r.copy_angle_to_ray(d, vC, cp1, cp2, C, H, same_orientation=False, ray_dst_exists=True)
    d.style(color="sky", pattern="dashed", weight="thin")
    B = g.line_line_intersect(bis_ext, ray_cb)
    avoid = [C, G, H, E, B]
    d.construct_intersection(g.pick_safe_click_on_line(bis_ext, avoid, bounds=BOUNDS),
                             g.midpoint(C, B), "B")
    d.select_objects(E); d.hide_selected()

    d.invoke_tool("Perp Bisector", B, H)
    pb = g.perp_bisector(B, H)
    A = g.line_line_intersect(pb, g.Line(C, H))
    pb_pt = g.lerp(g.midpoint(B, H), A, 0.55)
    d.construct_intersection(pb_pt, (A[0] + chx * 90.0, A[1] + chy * 90.0), "A")

    r.draw_triangle(d, A, B, C, color="blue", weight="thick")
    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/secD_s22_ex01.png")
    d.drag_vertex(h2, [(395, 200), (335, 200), (365, 200)], step_dur=0.55)
    d.finish_problem("sketches/ch01/secD_s22_ex01_tri_hdiff_B_C.gsp")


# §22 Ex. 2: Triangle ABC given hc-hb, b, c
def build_s22_02(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_secD_s22_ex02_tri_hdiff_b_c.mp4")
    h1, h2, seg_h, lh = r.add_given_segment(d, (220, 200), (320, 200))  # hc-hb = 100
    b1, b2, seg_b, lb = r.add_given_segment(d, (220, 265), (580, 265))  # b = 360
    c1, c2, seg_c, lc = r.add_given_segment(d, (220, 330), (450, 330))  # c = 230 -> b-c = 130 > 100!

    C, X = (740, 960), (1560, 960)
    d.add_point(C, "C"); d.add_point(X)
    A = r.lay_off_on_ray(d, C, X, seg_b, lb, label="A")
    d.construct_segment(C, A); d.style(color="sky", pattern="dashed", weight="medium")
    H = r.lay_off_on_ray(d, A, C, seg_c, lc, label="H", hide_ray=True, hide_dir_pt=False, ray_already_exists=False)
    d.construct_segment(C, H)

    M = g.midpoint(C, H); d.construct_midpoint(M)
    d.construct_circle(M, C); d.style(color="sky", pattern="dashed", weight="thin")
    thales = g.Circle(M, (lb - lc) / 2.0)
    d.construct_circle_by_radius(C, seg_h); d.style(color="sky", pattern="dashed", weight="thin")
    c_h = g.Circle(C, lh)
    g_pts = g.circle_circle_intersect(thales, c_h)
    G = g_pts[0] if g_pts[0][1] < g_pts[1][1] else g_pts[1]
    G_low = g_pts[1] if G == g_pts[0] else g_pts[0]
    avoid = [C, H, A, M, G, G_low]
    d.construct_intersection(g.pick_safe_click_on_circle(thales, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_h, avoid, bounds=BOUNDS))
    d.label_point(G, "G"); d.select_objects(G_low, M); d.hide_selected()

    # Exterior angle bisector <AHG meets circle (A, H) = (A, c) at B!
    d.construct_angle_bisector(A, H, G); d.style(color="green", pattern="dashed", weight="medium")
    bis_ext = g.angle_bisector(A, H, G)
    d.construct_circle(A, H); d.style(color="sky", pattern="dashed", weight="medium")
    c_c = g.Circle(A, lc)
    b_pts = g.line_circle_intersect(bis_ext, c_c)
    B = b_pts[0] if g.dist(b_pts[0], H) > g.dist(b_pts[1], H) else b_pts[1]
    avoid2 = [C, H, A, G, B]
    d.construct_intersection(g.pick_safe_click_on_line(bis_ext, avoid2, bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_c, avoid2, bounds=BOUNDS), "B")

    r.draw_triangle(d, A, B, C, color="blue", weight="thick")
    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/secD_s22_ex02.png")
    d.drag_vertex(h2, [(338, 200), (295, 200), (320, 200)], step_dur=0.55)
    d.finish_problem("sketches/ch01/secD_s22_ex02_tri_hdiff_b_c.gsp")


# §22 Ex. 3: Triangle ABC given hc-hb, b-c, B-C
def build_s22_03(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_secD_s22_ex03_tri_hdiff_diff_diffBC.mp4")
    h1, h2, seg_h, lh = r.add_given_segment(d, (220, 200), (340, 200))  # hc-hb = 120
    d1, d2, seg_d, ld = r.add_given_segment(d, (220, 265), (395, 265))  # b-c = 175 (well clear of len_ray=115!)
    vD, dp1, dp2 = r.add_given_angle(d, (920, 310), len_ray=115, deg1=0, deg2=-48, label="d0")
    MD = _bisect_given_angle(d, vD, dp1, dp2)  # (B-C)/2 = 24 deg

    C, X = (740, 1000), (1560, 1000)
    d.add_point(C, "C"); d.add_point(X)
    H = r.lay_off_on_ray(d, C, X, seg_d, ld, label="H", hide_ray=False, hide_dir_pt=False)
    d.construct_segment(C, H)

    M = g.midpoint(C, H); d.construct_midpoint(M)
    d.construct_circle(M, C); d.style(color="sky", pattern="dashed", weight="thin")
    thales = g.Circle(M, ld / 2.0)
    d.construct_circle_by_radius(C, seg_h); d.style(color="sky", pattern="dashed", weight="thin")
    c_h = g.Circle(C, lh)
    g_pts = g.circle_circle_intersect(thales, c_h)
    G = g_pts[0] if g_pts[0][1] < g_pts[1][1] else g_pts[1]
    G_low = g_pts[1] if G == g_pts[0] else g_pts[0]
    avoid = [C, H, X, M, G, G_low]
    d.construct_intersection(g.pick_safe_click_on_circle(thales, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_h, avoid, bounds=BOUNDS))
    d.label_point(G, "G"); d.select_objects(G_low, M); d.hide_selected()

    # Exterior bisector <XHG meets Locus 7 circle on CH for (B-C)/2 at B!
    d.construct_angle_bisector(X, H, G); d.style(color="green", pattern="dashed", weight="medium")
    bis_ext = g.angle_bisector(X, H, G)
    _, c_loc7 = r.construct_locus7_circle(d, C, H, vD, dp1, MD, above=True, seg_ab_exists=True, color="green")
    b_pts = g.line_circle_intersect(bis_ext, c_loc7)
    B = b_pts[0] if g.dist(b_pts[0], H) > g.dist(b_pts[1], H) else b_pts[1]
    avoid2 = [C, H, X, G, B]
    d.construct_intersection(g.pick_safe_click_on_line(bis_ext, avoid2, bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_loc7, avoid2, bounds=BOUNDS), "B")

    d.invoke_tool("Perp Bisector", B, H)
    pb = g.perp_bisector(B, H)
    A = g.line_line_intersect(pb, g.Line(C, H))
    d.construct_intersection(g.pick_safe_click_on_line(pb, [C, H, X, G, B, A], bounds=BOUNDS),
                             (A[0] + 130.0, A[1]), "A")
    d.select_objects(X); d.hide_selected()

    r.draw_triangle(d, A, B, C, color="blue", weight="thick")
    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/secD_s22_ex03.png")
    d.drag_vertex(h2, [(360, 200), (315, 200), (340, 200)], step_dur=0.55)
    d.finish_problem("sketches/ch01/secD_s22_ex03_tri_hdiff_diff_diffBC.gsp")


# §22 Ex. 4: Triangle ABC given hc-hb, A, b+c (right tri CGH gives CH=b-c -> lay off CK=b+c -> A=mid(H,K)!)
def build_s22_04(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_secD_s22_ex04_tri_hdiff_A_sum.mp4")
    h1, h2, seg_h, lh = r.add_given_segment(d, (220, 200), (370, 200))  # hc-hb = 150 (well clear of len_ray=105!)
    s1, s2, seg_s, ls = r.add_given_segment(d, (220, 265), (660, 265))  # b+c = 440
    vA, ap1, ap2 = r.add_given_angle(d, (920, 310), len_ray=105, deg1=0, deg2=-52, label="A0")

    G = (760, 860)
    C, H = _build_right_tri_leg_ang(d, G, seg_h, lh, vA, ap1, ap2, "C", "G", "H")
    # CH = 100/sin(52) = 126.9! Lay off CK = b+c = 400 along ray C->H -> A = midpoint(H, K) has CA=b, HA=c!
    K = r.lay_off_on_ray(d, C, H, seg_s, ls, label="K", hide_ray=True, hide_dir_pt=False, ray_already_exists=False)
    d.construct_segment(H, K)
    A = g.midpoint(H, K)
    d.construct_midpoint(A, "A")

    d.construct_angle_bisector(K, H, G); d.style(color="green", pattern="dashed", weight="medium")
    bis_ext = g.angle_bisector(K, H, G)
    d.construct_circle(A, H); d.style(color="sky", pattern="dashed", weight="medium")
    c_c = g.Circle(A, g.dist(A, H))
    b_pts = g.line_circle_intersect(bis_ext, c_c)
    B = b_pts[0] if g.dist(b_pts[0], H) > g.dist(b_pts[1], H) else b_pts[1]
    avoid = [C, G, H, K, A, B]
    d.construct_intersection(g.pick_safe_click_on_line(bis_ext, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_c, avoid, bounds=BOUNDS), "B")

    r.draw_triangle(d, A, B, C, color="blue", weight="thick")
    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/secD_s22_ex04.png")
    d.drag_vertex(s2, [(650, 265), (570, 265), (620, 265)], step_dur=0.55)
    d.finish_problem("sketches/ch01/secD_s22_ex04_tri_hdiff_A_sum.gsp")


def main() -> None:
    which = sys.argv[1:] or [
        "s21_01", "s21_02", "s21_03", "s21_04", "s21_05", "s21_06",
        "s22_01", "s22_02", "s22_03", "s22_04",
    ]
    host, port, pw = discover_vnc_endpoint()
    vnc = VNCClient(host, port, pw)
    vnc.connect()
    d = GSPDriver(vnc, speed=1.20)
    jobs = {
        "s21_01": build_s21_01, "s21_02": build_s21_02, "s21_03": build_s21_03,
        "s21_04": build_s21_04, "s21_05": build_s21_05, "s21_06": build_s21_06,
        "s22_01": build_s22_01, "s22_02": build_s22_02, "s22_03": build_s22_03, "s22_04": build_s22_04,
    }
    for key in which:
        print(f"=== Running {key} ===", flush=True)
        jobs[key](d)
    vnc.close()
    print("SEC D PART 3 COMPLETE!", flush=True)


if __name__ == "__main__":
    main()

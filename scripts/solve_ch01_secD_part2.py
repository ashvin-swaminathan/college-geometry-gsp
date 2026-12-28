"""
Chapter I, Section D (Part 2) — Indirect Elements: §18 (Ex. 1-6) & §19 (Ex. 1-3)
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


def _make_90_plus_half(d: GSPDriver, v: g.Pt, p1: g.Pt, p2: g.Pt) -> tuple[g.Pt, g.Pt, g.Pt]:
    """From acute angle (p1-v-p2) with deg1=0, deg2=-theta, construct angle 90 + theta/2!"""
    M = _bisect_given_angle(d, v, p1, p2)
    d.construct_segment(v, M)
    d.construct_perp(v, g.midpoint(v, M)); d.style(color="sky", pattern="dashed", weight="thin")
    rad = g.dist(v, p1)
    pm = g.perp_line(v, g.Line(v, M))
    ux, uy = pm.direction()
    if uy > 0:
        ux, uy = -ux, -uy
    Q = (v[0] + ux * rad, v[1] + uy * rad)
    Q_low = (v[0] - ux * rad, v[1] - uy * rad)
    d.construct_circle(v, p1); c = g.Circle(v, rad)
    c_pt = g.pick_safe_click_on_circle(c, [v, p1, p2, M, Q, Q_low], bounds=BOUNDS)
    d.construct_intersection(c_pt, (v[0] + ux * (rad + 70), v[1] + uy * (rad + 70)))
    d.select_objects(c_pt, Q_low); d.hide_selected()
    return (v, p1, Q)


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


# §18 Ex. 1: Triangle ABC given b-c, a, C (aux tri BCD: CD=b-c, CB=a, <BCD=C -> A = PB(B,D) n line(CD)!)
def build_s18_01(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_secD_s18_ex01_tri_diff_a_C.mp4")
    d1, d2, seg_d, ld = r.add_given_segment(d, (220, 200), (350, 200))  # b-c = 130
    a1, a2, seg_a, la = r.add_given_segment(d, (220, 265), (560, 265))  # a = 340
    vC, cp1, cp2 = r.add_given_angle(d, (920, 310), len_ray=110, deg1=0, deg2=-46, label="C0")

    C, X = (740, 1020), (1560, 1020)
    d.add_point(C, "C"); d.add_point(X)
    D = r.lay_off_on_ray(d, C, X, seg_d, ld, label="D", hide_ray=False, hide_dir_pt=True)
    d.construct_segment(C, D)

    ray_cb = r.copy_angle_to_ray(d, vC, cp1, cp2, C, D, same_orientation=True, ray_dst_exists=True)
    d.style(color="sky", pattern="dashed", weight="thin")
    ux, uy = ray_cb.direction()
    B = r.lay_off_on_ray(d, C, (C[0] + ux * 200, C[1] + uy * 200), seg_a, la, label="B",
                         hide_ray=False, hide_dir_pt=False, ray_already_exists=True)
    d.construct_segment(B, D); d.style(color="sky", pattern="dashed", weight="thin")

    d.invoke_tool("Perp Bisector", B, D)
    pb = g.perp_bisector(B, D)
    A = g.line_line_intersect(pb, g.Line(C, D))
    d.construct_intersection(g.pick_safe_click_on_line(pb, [B, C, D, A], bounds=BOUNDS),
                             (A[0] + 140.0, A[1]), "A")

    r.draw_triangle(d, A, B, C, color="blue", weight="thick")
    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/secD_s18_ex01.png")
    d.drag_vertex(d2, [(390, 200), (310, 200), (350, 200)], step_dur=0.55)
    d.finish_problem("sketches/ch01/secD_s18_ex01_tri_diff_a_C.gsp")


# §18 Ex. 2: Triangle ABC given b-c, a, B-C (aux tri BCD: BC=a, <CBD=(B-C)/2, CD=b-c -> obtuse <BDC!)
def build_s18_02(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_secD_s18_ex02_tri_diff_a_diffBC.mp4")
    d1, d2, seg_d, ld = r.add_given_segment(d, (220, 200), (340, 200))  # b-c = 120
    a1, a2, seg_a, la = r.add_given_segment(d, (220, 265), (560, 265))  # a = 340
    vD, dp1, dp2 = r.add_given_angle(d, (920, 310), len_ray=110, deg1=0, deg2=-30, label="d0")
    MD = _bisect_given_angle(d, vD, dp1, dp2)  # (B-C)/2 = 15 deg

    B, X = (740, 960), (1500, 960)
    d.add_point(B, "B"); d.add_point(X)
    C = r.lay_off_on_ray(d, B, X, seg_a, la, label="C")
    d.construct_segment(B, C)

    ray_bd = r.copy_angle_to_ray(d, vD, dp1, MD, B, C, same_orientation=True, ray_dst_exists=True)
    d.style(color="sky", pattern="dashed", weight="thin")
    d.construct_circle_by_radius(C, seg_d); d.style(color="green", pattern="dashed", weight="medium")
    c_d = g.Circle(C, ld)
    d_pts = g.line_circle_intersect(ray_bd, c_d)
    # Pick closer point to B so <BDC is obtuse (= 90 + A/2)!
    D = d_pts[0] if g.dist(d_pts[0], B) < g.dist(d_pts[1], B) else d_pts[1]
    D_other = d_pts[1] if D == d_pts[0] else d_pts[0]
    ux, uy = ray_bd.direction()
    avoid = [B, C, D, D_other]
    d.construct_intersection((B[0] + ux * 120.0, B[1] + uy * 120.0),
                             g.pick_safe_click_on_circle(c_d, avoid, bounds=BOUNDS))
    d.label_point(D, "D")
    d.select_objects(D_other); d.hide_selected()

    # Ray C -> D meets PB(B, D) at A!
    d.construct_ray(C, D); d.style(color="sky", pattern="dashed", weight="thin")
    d.invoke_tool("Perp Bisector", B, D)
    pb = g.perp_bisector(B, D)
    l_cd = g.Line(C, D)
    A = g.line_line_intersect(pb, l_cd)
    cdx, cdy = l_cd.direction()
    d.construct_intersection(g.pick_safe_click_on_line(pb, [B, C, D, A], bounds=BOUNDS),
                             (C[0] + cdx * (g.dist(C, A) + 80.0), C[1] + cdy * (g.dist(C, A) + 80.0)), "A")

    r.draw_triangle(d, A, B, C, color="blue", weight="thick")
    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/secD_s18_ex02.png")
    d.drag_vertex(d2, [(360, 200), (320, 200), (340, 200)], step_dur=0.55)
    d.finish_problem("sketches/ch01/secD_s18_ex02_tri_diff_a_diffBC.gsp")


# §18 Ex. 3: Triangle ABC given b-c, h_b, C
def build_s18_03(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_secD_s18_ex03_tri_diff_hb_C.mp4")
    d1, d2, seg_d, ld = r.add_given_segment(d, (220, 200), (350, 200))  # b-c = 130
    h1, h2, seg_h, lh = r.add_given_segment(d, (220, 265), (440, 265))  # hb = 220
    vC, cp1, cp2 = r.add_given_angle(d, (920, 310), len_ray=110, deg1=0, deg2=-48, label="C0")

    C, X = (740, 1020), (1560, 1020)
    d.add_point(C, "C"); d.add_point(X)
    D = r.lay_off_on_ray(d, C, X, seg_d, ld, label="D", hide_ray=False, hide_dir_pt=True)
    d.construct_segment(C, D)

    ray_cb = r.copy_angle_to_ray(d, vC, cp1, cp2, C, D, same_orientation=True, ray_dst_exists=True)
    d.style(color="sky", pattern="dashed", weight="thin")
    _, par_h = r.construct_parallel_at_distance(d, C, D, seg_h, lh, above=True, line_exists=True, color="green")
    B = g.line_line_intersect(ray_cb, par_h)
    ux, uy = ray_cb.direction()
    d.construct_intersection((C[0] + ux * (g.dist(C, B) * 0.5), C[1] + uy * (g.dist(C, B) * 0.5)),
                             g.pick_safe_click_on_line(par_h, [C, D, B], bounds=BOUNDS), "B")

    d.invoke_tool("Perp Bisector", B, D)
    pb = g.perp_bisector(B, D)
    A = g.line_line_intersect(pb, g.Line(C, D))
    d.construct_intersection(g.pick_safe_click_on_line(pb, [B, C, D, A], bounds=BOUNDS),
                             (A[0] + 140.0, A[1]), "A")

    r.draw_triangle(d, A, B, C, color="blue", weight="thick")
    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/secD_s18_ex03.png")
    d.drag_vertex(h2, [(480, 265), (400, 265), (440, 265)], step_dur=0.55)
    d.finish_problem("sketches/ch01/secD_s18_ex03_tri_diff_hb_C.gsp")


# §18 Ex. 4: Triangle ABC given b-c, h_b, B-C (Locus 7 on CD for (B-C)/2 meets parallel at hb!)
def build_s18_04(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_secD_s18_ex04_tri_diff_hb_diffBC.mp4")
    d1, d2, seg_d, ld = r.add_given_segment(d, (220, 200), (330, 200))  # b-c = 110
    h1, h2, seg_h, lh = r.add_given_segment(d, (220, 265), (420, 265))  # hb = 200
    vD, dp1, dp2 = r.add_given_angle(d, (920, 310), len_ray=110, deg1=0, deg2=-34, label="d0")
    MD = _bisect_given_angle(d, vD, dp1, dp2)  # (B-C)/2 = 17 deg

    C, X = (780, 1000), (1560, 1000)
    d.add_point(C, "C"); d.add_point(X)
    D = r.lay_off_on_ray(d, C, X, seg_d, ld, label="D", hide_ray=False, hide_dir_pt=True)
    d.construct_segment(C, D)

    _, c_loc7 = r.construct_locus7_circle(d, C, D, vD, dp1, MD, above=True, seg_ab_exists=True, color="green")
    _, par_h = r.construct_parallel_at_distance(d, C, D, seg_h, lh, above=True, line_exists=True, color="sky")
    pts = g.line_circle_intersect(par_h, c_loc7)
    B = pts[0] if pts[0][0] > pts[1][0] else pts[1]
    B_other = pts[1] if B == pts[0] else pts[0]
    avoid = [C, D, B, B_other]
    d.construct_intersection(g.pick_safe_click_on_line(par_h, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_loc7, avoid, bounds=BOUNDS))
    d.label_point(B, "B")
    d.select_objects(B_other); d.hide_selected()

    d.invoke_tool("Perp Bisector", B, D)
    pb = g.perp_bisector(B, D)
    A = g.line_line_intersect(pb, g.Line(C, D))
    d.construct_intersection(g.pick_safe_click_on_line(pb, [B, C, D, A], bounds=BOUNDS),
                             (A[0] + 140.0, A[1]), "A")

    r.draw_triangle(d, A, B, C, color="blue", weight="thick")
    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/secD_s18_ex04.png")
    d.drag_vertex(h2, [(460, 265), (380, 265), (420, 265)], step_dur=0.55)
    d.finish_problem("sketches/ch01/secD_s18_ex04_tri_diff_hb_diffBC.gsp")


# §18 Ex. 5: Triangle ABC given b-c, A, B (construct C = 180-A-B, aux tri BCD has CD=b-c, <C, <BDC=90+A/2!)
def build_s18_05(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_secD_s18_ex05_tri_diff_A_B.mp4")
    d1, d2, seg_d, ld = r.add_given_segment(d, (220, 200), (350, 200))  # b-c = 130
    vA, ap1, ap2 = r.add_given_angle(d, (720, 310), len_ray=105, deg1=0, deg2=-56, label="A0")
    vB, bp1, bp2 = r.add_given_angle(d, (1080, 310), len_ray=105, deg1=0, deg2=-76, label="B0")

    # Construct 90 + A/2 at vA -> (vA, ap1, QA)
    _, _, QA = _make_90_plus_half(d, vA, ap1, ap2)

    # Construct C = 180 - A - B at a straight-angle vertex V0!
    V0 = (1460, 420)
    Vr, Vl = (1565, 420), (1355, 420)
    d.add_point(V0); d.add_point(Vr); d.add_point(Vl)
    d.construct_segment(Vl, Vr); d.style(color="sky", pattern="dashed", weight="thin")
    ray_v1 = r.copy_angle_to_ray(d, vA, ap1, ap2, V0, Vr, same_orientation=True, ray_dst_exists=True)
    u1x, u1y = ray_v1.direction()
    U1 = (V0[0] + u1x * 105.0, V0[1] + u1y * 105.0)
    ray_v2 = r.copy_angle_to_ray(d, vB, bp1, bp2, V0, U1, same_orientation=True, ray_dst_exists=True)
    u2x, u2y = ray_v2.direction()
    U2 = (V0[0] + u2x * 105.0, V0[1] + u2y * 105.0)
    d.add_point(U2)  # snaps onto ray_v2? Better: intersect with circle (V0, Vr) so U2 is dynamic!
    d.select_objects(U2); d.hide_selected()
    d.construct_circle(V0, Vr); c_v0 = g.Circle(V0, 105.0)
    cv0_pt = g.pick_safe_click_on_circle(c_v0, [V0, Vr, Vl, U2], bounds=BOUNDS)
    d.construct_intersection(cv0_pt, (V0[0] + u2x * 150.0, V0[1] + u2y * 150.0))
    d.select_objects(cv0_pt); d.hide_selected()
    d.construct_segment(V0, U2); d.style(color="green", pattern="dashed", weight="thin")
    # Now angle (Vl - V0 - U2) = C = 48 deg!

    C, X = (740, 1020), (1560, 1020)
    d.add_point(C, "C"); d.add_point(X)
    D = r.lay_off_on_ray(d, C, X, seg_d, ld, label="D", hide_ray=False, hide_dir_pt=True)
    d.construct_segment(C, D)

    # At C copy angle C (Vl-V0-U2 has cross > 0, so same_orientation=False puts ray above CD!)
    ray_cb = r.copy_angle_to_ray(d, V0, Vl, U2, C, D, same_orientation=False, ray_dst_exists=True)
    d.style(color="sky", pattern="dashed", weight="thin")
    # At D copy 90+A/2 onto D->C above CD (same_orientation=False since D->C goes left!)
    ray_db = r.copy_angle_to_ray(d, vA, ap1, QA, D, C, same_orientation=False, ray_dst_exists=True)
    d.style(color="sky", pattern="dashed", weight="thin")

    B = g.line_line_intersect(ray_cb, ray_db)
    d.construct_intersection(g.midpoint(C, B), g.midpoint(D, B), "B")

    d.invoke_tool("Perp Bisector", B, D)
    pb = g.perp_bisector(B, D)
    A = g.line_line_intersect(pb, g.Line(C, D))
    d.construct_intersection(g.pick_safe_click_on_line(pb, [B, C, D, A], bounds=BOUNDS),
                             (A[0] + 140.0, A[1]), "A")

    r.draw_triangle(d, A, B, C, color="blue", weight="thick")
    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/secD_s18_ex05.png")
    d.drag_vertex(d2, [(390, 200), (310, 200), (350, 200)], step_dur=0.55)
    d.finish_problem("sketches/ch01/secD_s18_ex05_tri_diff_A_B.gsp")


# §18 Ex. 6: Triangle ABC given b-c, h_b, A
def build_s18_06(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_secD_s18_ex06_tri_diff_hb_A.mp4")
    d1, d2, seg_d, ld = r.add_given_segment(d, (220, 200), (350, 200))  # b-c = 130
    h1, h2, seg_h, lh = r.add_given_segment(d, (220, 265), (440, 265))  # hb = 220
    vA, ap1, ap2 = r.add_given_angle(d, (920, 320), len_ray=105, deg1=0, deg2=-56, label="A0")
    _, _, QA = _make_90_plus_half(d, vA, ap1, ap2)  # 118 deg

    C, X = (740, 1020), (1560, 1020)
    d.add_point(C, "C"); d.add_point(X)
    D = r.lay_off_on_ray(d, C, X, seg_d, ld, label="D", hide_ray=False, hide_dir_pt=True)
    d.construct_segment(C, D)

    ray_db = r.copy_angle_to_ray(d, vA, ap1, QA, D, C, same_orientation=False, ray_dst_exists=True)
    d.style(color="sky", pattern="dashed", weight="thin")
    _, par_h = r.construct_parallel_at_distance(d, C, D, seg_h, lh, above=True, line_exists=True, color="green")
    B = g.line_line_intersect(ray_db, par_h)
    ux, uy = ray_db.direction()
    d.construct_intersection((D[0] + ux * (g.dist(D, B) * 0.5), D[1] + uy * (g.dist(D, B) * 0.5)),
                             g.pick_safe_click_on_line(par_h, [C, D, B], bounds=BOUNDS), "B")

    d.invoke_tool("Perp Bisector", B, D)
    pb = g.perp_bisector(B, D)
    A = g.line_line_intersect(pb, g.Line(C, D))
    d.construct_intersection(g.pick_safe_click_on_line(pb, [B, C, D, A], bounds=BOUNDS),
                             (A[0] + 140.0, A[1]), "A")

    r.draw_triangle(d, A, B, C, color="blue", weight="thick")
    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/secD_s18_ex06.png")
    d.drag_vertex(h2, [(480, 265), (400, 265), (440, 265)], step_dur=0.55)
    d.finish_problem("sketches/ch01/secD_s18_ex06_tri_diff_hb_A.gsp")


# §19 Ex. 1: Triangle ABC given b-c, h_c, B-C (aux tri BCE: EB=b-c, alt C->EB=hc, <BCE=(B-C)/2 -> A=PB(C,E) n ray(E->B)!)
def build_s19_01(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_secD_s19_ex01_tri_diff_hc_diffBC.mp4")
    d1, d2, seg_d, ld = r.add_given_segment(d, (220, 200), (330, 200))  # b-c = 110
    h1, h2, seg_h, lh = r.add_given_segment(d, (220, 265), (440, 265))  # hc = 220
    vD, dp1, dp2 = r.add_given_angle(d, (920, 310), len_ray=110, deg1=0, deg2=-34, label="d0")
    MD = _bisect_given_angle(d, vD, dp1, dp2)  # (B-C)/2 = 17 deg

    # Put E on left, B on right -> ray(E->B) extends right to A (so E - B - A, AE = AC = b, AB = c, EB = b-c!)
    E, X = (740, 1000), (1560, 1000)
    d.add_point(E, "E"); d.add_point(X)
    B = r.lay_off_on_ray(d, E, X, seg_d, ld, label="B", hide_ray=False, hide_dir_pt=True)
    d.construct_segment(E, B)

    _, c_loc7 = r.construct_locus7_circle(d, E, B, vD, dp1, MD, above=True, seg_ab_exists=True, color="green")
    _, par_h = r.construct_parallel_at_distance(d, E, B, seg_h, lh, above=True, line_exists=True, color="sky")
    pts = g.line_circle_intersect(par_h, c_loc7)
    C = pts[0] if pts[0][0] > pts[1][0] else pts[1]
    C_other = pts[1] if C == pts[0] else pts[0]
    avoid = [E, B, C, C_other]
    d.construct_intersection(g.pick_safe_click_on_line(par_h, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_loc7, avoid, bounds=BOUNDS))
    d.label_point(C, "C")
    d.select_objects(C_other); d.hide_selected()

    d.invoke_tool("Perp Bisector", C, E)
    pb = g.perp_bisector(C, E)
    A = g.line_line_intersect(pb, g.Line(E, B))
    d.construct_intersection(g.pick_safe_click_on_line(pb, [E, B, C, A], bounds=BOUNDS),
                             (A[0] + 140.0, A[1]), "A")

    r.draw_triangle(d, A, B, C, color="blue", weight="thick")
    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/secD_s19_ex01.png")
    d.drag_vertex(h2, [(475, 265), (400, 265), (440, 265)], step_dur=0.55)
    d.finish_problem("sketches/ch01/secD_s19_ex01_tri_diff_hc_diffBC.gsp")


# §19 Ex. 2: Triangle ABC given b-c, h_c, A (aux tri BCE: EB=b-c, <BEC=90-A/2, alt hc!)
def build_s19_02(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_secD_s19_ex02_tri_diff_hc_A.mp4")
    d1, d2, seg_d, ld = r.add_given_segment(d, (220, 200), (350, 200))  # b-c = 130
    h1, h2, seg_h, lh = r.add_given_segment(d, (220, 265), (440, 265))  # hc = 220
    vA, ap1, ap2 = r.add_given_angle(d, (920, 320), len_ray=105, deg1=0, deg2=-56, label="A0")
    v90, u90, m90 = _make_90_minus_half(d, vA, ap1, ap2)  # 90 - A/2 = 62 deg

    E, X = (740, 1000), (1560, 1000)
    d.add_point(E, "E"); d.add_point(X)
    B = r.lay_off_on_ray(d, E, X, seg_d, ld, label="B", hide_ray=False, hide_dir_pt=True)
    d.construct_segment(E, B)

    # Copy 90-A/2 at E onto ray E->B (above EB: u90->m90 has cross > 0, so same_orientation=False!)
    ray_ec = r.copy_angle_to_ray(d, v90, u90, m90, E, B, same_orientation=False, ray_dst_exists=True)
    d.style(color="sky", pattern="dashed", weight="thin")
    _, par_h = r.construct_parallel_at_distance(d, E, B, seg_h, lh, above=True, line_exists=True, color="green")
    C = g.line_line_intersect(ray_ec, par_h)
    ux, uy = ray_ec.direction()
    d.construct_intersection((E[0] + ux * (g.dist(E, C) * 0.5), E[1] + uy * (g.dist(E, C) * 0.5)),
                             g.pick_safe_click_on_line(par_h, [E, B, C], bounds=BOUNDS), "C")

    d.invoke_tool("Perp Bisector", C, E)
    pb = g.perp_bisector(C, E)
    A = g.line_line_intersect(pb, g.Line(E, B))
    d.construct_intersection(g.pick_safe_click_on_line(pb, [E, B, C, A], bounds=BOUNDS),
                             (A[0] + 140.0, A[1]), "A")

    r.draw_triangle(d, A, B, C, color="blue", weight="thick")
    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/secD_s19_ex02.png")
    d.drag_vertex(h2, [(475, 265), (400, 265), (440, 265)], step_dur=0.55)
    d.finish_problem("sketches/ch01/secD_s19_ex02_tri_diff_hc_A.gsp")


# §19 Ex. 3: Triangle ABC given b, c, B-C (via aux tri BCE: lay off EA=b, AB=c -> EB=b-c;
# C = Locus 7 on EB for (B-C)/2 intersected with circle (A, b)!)
def build_s19_03(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_secD_s19_ex03_tri_b_c_diffBC_v2.mp4")
    b1, b2, seg_b, lb = r.add_given_segment(d, (220, 200), (540, 200))  # b = 320
    c1, c2, seg_c, lc = r.add_given_segment(d, (220, 265), (430, 265))  # c = 210 -> b-c = 110
    vD, dp1, dp2 = r.add_given_angle(d, (920, 310), len_ray=110, deg1=0, deg2=-34, label="d0")
    MD = _bisect_given_angle(d, vD, dp1, dp2)  # (B-C)/2 = 17 deg

    E, X = (740, 1000), (1560, 1000)
    d.add_point(E, "E"); d.add_point(X)
    A = r.lay_off_on_ray(d, E, X, seg_b, lb, label="A")
    d.construct_segment(E, A); d.style(color="sky", pattern="dashed", weight="medium")
    # Lay off AB = c from A back toward E!
    B = r.lay_off_on_ray(d, A, E, seg_c, lc, label="B", hide_ray=True, hide_dir_pt=False, ray_already_exists=False)
    d.construct_segment(E, B)

    _, c_loc7 = r.construct_locus7_circle(d, E, B, vD, dp1, MD, above=True, seg_ab_exists=True, color="green")
    d.construct_circle(A, E); d.style(color="sky", pattern="dashed", weight="medium")
    c_b = g.Circle(A, lb)
    pts = g.circle_circle_intersect(c_loc7, c_b)
    C = pts[0] if g.dist(pts[0], E) > g.dist(pts[1], E) else pts[1]
    avoid = [E, B, A, C]
    d.construct_intersection(g.pick_safe_click_on_circle(c_loc7, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_b, avoid, bounds=BOUNDS), "C")

    r.draw_triangle(d, A, B, C, color="blue", weight="thick")
    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/secD_s19_ex03.png")
    d.drag_vertex(c2, [(460, 265), (400, 265), (430, 265)], step_dur=0.55)
    d.finish_problem("sketches/ch01/secD_s19_ex03_tri_b_c_diffBC_v2.gsp")


def main() -> None:
    which = sys.argv[1:] or [
        "s18_01", "s18_02", "s18_03", "s18_04", "s18_05", "s18_06",
        "s19_01", "s19_02", "s19_03",
    ]
    host, port, pw = discover_vnc_endpoint()
    vnc = VNCClient(host, port, pw)
    vnc.connect()
    d = GSPDriver(vnc, speed=1.20)
    jobs = {
        "s18_01": build_s18_01, "s18_02": build_s18_02, "s18_03": build_s18_03,
        "s18_04": build_s18_04, "s18_05": build_s18_05, "s18_06": build_s18_06,
        "s19_01": build_s19_01, "s19_02": build_s19_02, "s19_03": build_s19_03,
    }
    for key in which:
        print(f"=== Running {key} ===", flush=True)
        jobs[key](d)
    vnc.close()
    print("SEC D PART 2 COMPLETE!", flush=True)


if __name__ == "__main__":
    main()

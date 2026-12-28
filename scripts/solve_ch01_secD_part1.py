"""
Chapter I, Section D (Part 1) — Indirect Elements: §16 (Ex. 1-2) & §17 (Ex. 1-9)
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
    """Bisect given angle (p1-v-p2) where dist(v,p1)==dist(v,p2)==rad; returns point M on bisector at dist rad."""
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
    """From given acute angle theta=(p1-v-p2) with deg1=0, deg2=-theta, construct angle 90 - theta/2!"""
    M = _bisect_given_angle(d, v, p1, p2)  # at angle -theta/2 from p1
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


# §16 Ex. 1: Triangle ABC given perimeter 2p and angles A, B
def build_s16_01(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_secD_s16_ex01_tri_2p_A_B.mp4")
    p1, p2, seg_p, lp = r.add_given_segment(d, (220, 200), (660, 200))  # 2p = 440
    vA, ap1, ap2 = r.add_given_angle(d, (920, 320), len_ray=105, deg1=0, deg2=-64, label="A0")
    vB, bp1, bp2 = r.add_given_angle(d, (1300, 320), len_ray=105, deg1=0, deg2=-56, label="B0")

    MA = _bisect_given_angle(d, vA, ap1, ap2)
    MB = _bisect_given_angle(d, vB, bp1, bp2)
    d.construct_segment(vA, MA)
    d.construct_perp(vA, g.midpoint(vA, MA)); d.style(color="sky", pattern="dashed", weight="thin")
    rad = g.dist(vA, ap1)
    perp_ma = g.perp_line(vA, g.Line(vA, MA))
    ux, uy = perp_ma.direction()
    if uy > 0:
        ux, uy = -ux, -uy
    Q90 = (vA[0] + ux * rad, vA[1] + uy * rad)
    Q90_low = (vA[0] - ux * rad, vA[1] - uy * rad)
    d.construct_circle(vA, ap1)
    c_a = g.Circle(vA, rad)
    ca_pt = g.pick_safe_click_on_circle(c_a, [vA, ap1, ap2, MA, Q90, Q90_low], bounds=BOUNDS)
    d.construct_intersection(ca_pt, (vA[0] + ux * (rad + 70), vA[1] + uy * (rad + 70)))
    d.select_objects(ca_pt, Q90_low); d.hide_selected()

    E, X = (740, 880), (1560, 880)
    d.add_point(E, "E"); d.add_point(X)
    F = r.lay_off_on_ray(d, E, X, seg_p, lp, label="F")
    d.construct_segment(E, F); d.style(color="sky", pattern="dashed", weight="medium")

    _, c_loc7 = r.construct_locus7_circle(d, E, F, vA, ap1, Q90, above=True, seg_ab_exists=True, color="green")
    ray_ea = r.copy_angle_to_ray(d, vB, bp1, MB, E, F, same_orientation=True, ray_dst_exists=True)
    d.style(color="sky", pattern="dashed", weight="thin")
    a_pts = g.line_circle_intersect(ray_ea, c_loc7)
    A = a_pts[0] if g.dist(a_pts[0], E) > g.dist(a_pts[1], E) else a_pts[1]
    ex, ey = ray_ea.direction()
    d.construct_intersection((E[0] + ex * (g.dist(E, A) + 80), E[1] + ey * (g.dist(E, A) + 80)),
                             g.pick_safe_click_on_circle(c_loc7, [E, F, A], bounds=BOUNDS), "A")

    d.invoke_tool("Perp Bisector", A, E)
    d.invoke_tool("Perp Bisector", A, F)
    pb_ae, pb_af = g.perp_bisector(A, E), g.perp_bisector(A, F)
    B = g.line_line_intersect(pb_ae, g.Line(E, F))
    C = g.line_line_intersect(pb_af, g.Line(E, F))
    avoid = [E, F, A, B, C]
    d.construct_intersection(g.pick_safe_click_on_line(pb_ae, avoid, bounds=BOUNDS), g.lerp(E, F, 0.08), "B")
    d.construct_intersection(g.pick_safe_click_on_line(pb_af, avoid, bounds=BOUNDS), g.lerp(E, F, 0.92), "C")

    r.draw_triangle(d, A, B, C, color="blue", weight="thick")
    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/secD_s16_ex01.png")
    d.drag_vertex(p2, [(700, 200), (610, 200), (660, 200)], step_dur=0.55)
    d.finish_problem("sketches/ch01/secD_s16_ex01_tri_2p_A_B.gsp")


# §16 Ex. 2: Triangle ABC given perimeter 2p, altitude h_a, angle B
def build_s16_02(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_secD_s16_ex02_tri_2p_ha_B.mp4")
    p1, p2, seg_p, lp = r.add_given_segment(d, (220, 200), (660, 200))  # 2p = 440
    h1, h2, seg_h, lh = r.add_given_segment(d, (220, 265), (370, 265))  # ha = 150
    vB, bp1, bp2 = r.add_given_angle(d, (1040, 320), len_ray=105, deg1=0, deg2=-64, label="B0")

    MB = _bisect_given_angle(d, vB, bp1, bp2)  # B/2

    E, X = (740, 920), (1560, 920)
    d.add_point(E, "E"); d.add_point(X)
    F = r.lay_off_on_ray(d, E, X, seg_p, lp, label="F")
    d.construct_segment(E, F); d.style(color="sky", pattern="dashed", weight="medium")

    ray_ea = r.copy_angle_to_ray(d, vB, bp1, MB, E, F, same_orientation=True, ray_dst_exists=True)
    d.style(color="sky", pattern="dashed", weight="thin")
    _, par_h = r.construct_parallel_at_distance(d, E, F, seg_h, lh, above=True, line_exists=True, color="green")
    A = g.line_line_intersect(ray_ea, par_h)
    ex, ey = ray_ea.direction()
    d.construct_intersection((E[0] + ex * (g.dist(E, A) * 0.5), E[1] + ey * (g.dist(E, A) * 0.5)),
                             g.pick_safe_click_on_line(par_h, [E, F, A], bounds=BOUNDS), "A")

    d.invoke_tool("Perp Bisector", A, E)
    d.invoke_tool("Perp Bisector", A, F)
    pb_ae, pb_af = g.perp_bisector(A, E), g.perp_bisector(A, F)
    B = g.line_line_intersect(pb_ae, g.Line(E, F))
    C = g.line_line_intersect(pb_af, g.Line(E, F))
    avoid = [E, F, A, B, C]
    d.construct_intersection(g.pick_safe_click_on_line(pb_ae, avoid, bounds=BOUNDS), g.lerp(E, F, 0.08), "B")
    d.construct_intersection(g.pick_safe_click_on_line(pb_af, avoid, bounds=BOUNDS), g.lerp(E, F, 0.92), "C")

    r.draw_triangle(d, A, B, C, color="blue", weight="thick")
    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/secD_s16_ex02.png")
    d.drag_vertex(h2, [(395, 265), (340, 265), (370, 265)], step_dur=0.55)
    d.finish_problem("sketches/ch01/secD_s16_ex02_tri_2p_ha_B.gsp")


# §17 Ex. 1: Triangle ABC given b+c, a, B
def build_s17_01(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_secD_s17_ex01_tri_sum_a_B.mp4")
    s1, s2, seg_s, ls = r.add_given_segment(d, (220, 200), (620, 200))  # b+c = 400
    a1, a2, seg_a, la = r.add_given_segment(d, (220, 265), (500, 265))  # a = 280
    vB, bp1, bp2 = r.add_given_angle(d, (960, 310), len_ray=110, deg1=0, deg2=-58, label="B0")

    B, X = (760, 960), (1500, 960)
    d.add_point(B, "B"); d.add_point(X)
    C = r.lay_off_on_ray(d, B, X, seg_a, la, label="C")
    d.construct_segment(B, C)

    ray_bd = r.copy_angle_to_ray(d, vB, bp1, bp2, B, C, same_orientation=True, ray_dst_exists=True)
    d.style(color="sky", pattern="dashed", weight="thin")
    ux, uy = ray_bd.direction()
    D = r.lay_off_on_ray(d, B, (B[0] + ux * 200, B[1] + uy * 200), seg_s, ls, label="D",
                         hide_ray=False, hide_dir_pt=False, ray_already_exists=True)
    d.construct_segment(C, D); d.style(color="sky", pattern="dashed", weight="thin")

    d.invoke_tool("Perp Bisector", C, D)
    pb = g.perp_bisector(C, D)
    A = g.line_line_intersect(pb, ray_bd)
    avoid = [B, C, D, A]
    d.construct_intersection(g.pick_safe_click_on_line(pb, avoid, bounds=BOUNDS),
                             g.lerp(B, A, 0.5), "A")

    r.draw_triangle(d, A, B, C, color="blue", weight="thick")
    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/secD_s17_ex01.png")
    d.drag_vertex(s2, [(660, 200), (570, 200), (620, 200)], step_dur=0.55)
    d.finish_problem("sketches/ch01/secD_s17_ex01_tri_sum_a_B.gsp")


# §17 Ex. 2: Triangle ABC given b+c, B, h_c
def build_s17_02(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_secD_s17_ex02_tri_sum_B_hc.mp4")
    s1, s2, seg_s, ls = r.add_given_segment(d, (220, 200), (620, 200))  # b+c = 400
    h1, h2, seg_h, lh = r.add_given_segment(d, (220, 265), (420, 265))  # hc = 200
    vB, bp1, bp2 = r.add_given_angle(d, (960, 310), len_ray=110, deg1=0, deg2=-58, label="B0")

    B, X = (740, 960), (1540, 960)
    d.add_point(B, "B"); d.add_point(X)
    D = r.lay_off_on_ray(d, B, X, seg_s, ls, label="D")
    d.construct_segment(B, D); d.style(color="sky", pattern="dashed", weight="medium")

    ray_bc = r.copy_angle_to_ray(d, vB, bp1, bp2, B, D, same_orientation=True, ray_dst_exists=True)
    d.style(color="sky", pattern="dashed", weight="thin")
    _, par_h = r.construct_parallel_at_distance(d, B, D, seg_h, lh, above=True, line_exists=True, color="green")
    C = g.line_line_intersect(ray_bc, par_h)
    ux, uy = ray_bc.direction()
    d.construct_intersection((B[0] + ux * (g.dist(B, C) * 0.5), B[1] + uy * (g.dist(B, C) * 0.5)),
                             g.pick_safe_click_on_line(par_h, [B, D, C], bounds=BOUNDS), "C")

    d.invoke_tool("Perp Bisector", C, D)
    pb = g.perp_bisector(C, D)
    A = g.line_line_intersect(pb, g.Line(B, D))
    d.construct_intersection(g.pick_safe_click_on_line(pb, [B, C, D, A], bounds=BOUNDS), g.lerp(B, A, 0.4), "A")

    r.draw_triangle(d, A, B, C, color="blue", weight="thick")
    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/secD_s17_ex02.png")
    d.drag_vertex(h2, [(455, 265), (380, 265), (420, 265)], step_dur=0.55)
    d.finish_problem("sketches/ch01/secD_s17_ex02_tri_sum_B_hc.gsp")


# §17 Ex. 3: Triangle ABC given b+c, C, a (extend CA to E with AE=c -> CE=b+c, CB=a, <ECB=C -> A = PB(B,E) n CE!)
def build_s17_03(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_secD_s17_ex03_tri_sum_C_a.mp4")
    s1, s2, seg_s, ls = r.add_given_segment(d, (220, 200), (620, 200))  # b+c = 400
    a1, a2, seg_a, la = r.add_given_segment(d, (220, 265), (500, 265))  # a = 280
    vC, cp1, cp2 = r.add_given_angle(d, (960, 310), len_ray=110, deg1=0, deg2=-52, label="C0")

    C, X = (760, 960), (1540, 960)
    d.add_point(C, "C"); d.add_point(X)
    E = r.lay_off_on_ray(d, C, X, seg_s, ls, label="E")
    d.construct_segment(C, E); d.style(color="sky", pattern="dashed", weight="medium")

    ray_cb = r.copy_angle_to_ray(d, vC, cp1, cp2, C, E, same_orientation=True, ray_dst_exists=True)
    d.style(color="sky", pattern="dashed", weight="thin")
    ux, uy = ray_cb.direction()
    B = r.lay_off_on_ray(d, C, (C[0] + ux * 200, C[1] + uy * 200), seg_a, la, label="B",
                         hide_ray=False, hide_dir_pt=False, ray_already_exists=True)
    d.construct_segment(B, E); d.style(color="sky", pattern="dashed", weight="thin")

    d.invoke_tool("Perp Bisector", B, E)
    pb = g.perp_bisector(B, E)
    A = g.line_line_intersect(pb, g.Line(C, E))
    d.construct_intersection(g.pick_safe_click_on_line(pb, [B, C, E, A], bounds=BOUNDS), g.lerp(C, A, 0.4), "A")

    r.draw_triangle(d, A, B, C, color="blue", weight="thick")
    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/secD_s17_ex03.png")
    d.drag_vertex(s2, [(660, 200), (570, 200), (620, 200)], step_dur=0.55)
    d.finish_problem("sketches/ch01/secD_s17_ex03_tri_sum_C_a.gsp")


# §17 Ex. 4: Triangle ABC given b+c, A, B
def build_s17_04(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_secD_s17_ex04_tri_sum_A_B.mp4")
    s1, s2, seg_s, ls = r.add_given_segment(d, (220, 200), (620, 200))  # b+c = 400
    vA, ap1, ap2 = r.add_given_angle(d, (880, 310), len_ray=110, deg1=0, deg2=-68, label="A0")
    vB, bp1, bp2 = r.add_given_angle(d, (1240, 310), len_ray=110, deg1=0, deg2=-54, label="B0")
    MA = _bisect_given_angle(d, vA, ap1, ap2)

    B, X = (740, 960), (1540, 960)
    d.add_point(B, "B"); d.add_point(X)
    D = r.lay_off_on_ray(d, B, X, seg_s, ls, label="D")
    d.construct_segment(B, D); d.style(color="sky", pattern="dashed", weight="medium")

    ray_bc = r.copy_angle_to_ray(d, vB, bp1, bp2, B, D, same_orientation=True, ray_dst_exists=True)
    d.style(color="sky", pattern="dashed", weight="thin")
    ray_dc = r.copy_angle_to_ray(d, vA, ap1, MA, D, B, same_orientation=False, ray_dst_exists=True)
    d.style(color="sky", pattern="dashed", weight="thin")
    C = g.line_line_intersect(ray_bc, ray_dc)
    d.construct_intersection(g.midpoint(B, C), g.midpoint(D, C), "C")

    d.invoke_tool("Perp Bisector", C, D)
    pb = g.perp_bisector(C, D)
    A = g.line_line_intersect(pb, g.Line(B, D))
    d.construct_intersection(g.pick_safe_click_on_line(pb, [B, C, D, A], bounds=BOUNDS), g.lerp(B, A, 0.4), "A")

    r.draw_triangle(d, A, B, C, color="blue", weight="thick")
    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/secD_s17_ex04.png")
    d.drag_vertex(s2, [(660, 200), (570, 200), (620, 200)], step_dur=0.55)
    d.finish_problem("sketches/ch01/secD_s17_ex04_tri_sum_A_B.gsp")


# §17 Ex. 5: Triangle ABC given b+c, a, h_c
def build_s17_05(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_secD_s17_ex05_tri_sum_a_hc.mp4")
    s1, s2, seg_s, ls = r.add_given_segment(d, (220, 200), (620, 200))  # b+c = 400
    a1, a2, seg_a, la = r.add_given_segment(d, (220, 265), (500, 265))  # a = 280
    h1, h2, seg_h, lh = r.add_given_segment(d, (220, 330), (420, 330))  # hc = 200

    B, X = (740, 960), (1540, 960)
    d.add_point(B, "B"); d.add_point(X)
    D = r.lay_off_on_ray(d, B, X, seg_s, ls, label="D")
    d.construct_segment(B, D); d.style(color="sky", pattern="dashed", weight="medium")

    _, par_h = r.construct_parallel_at_distance(d, B, D, seg_h, lh, above=True, line_exists=True, color="green")
    d.construct_circle_by_radius(B, seg_a); d.style(color="sky", pattern="dashed", weight="medium")
    c_a = g.Circle(B, la)
    c_pts = g.line_circle_intersect(par_h, c_a)
    C = c_pts[0] if c_pts[0][0] > c_pts[1][0] else c_pts[1]
    C_other = c_pts[1] if C == c_pts[0] else c_pts[0]
    avoid = [B, D, C, C_other]
    d.construct_intersection(g.pick_safe_click_on_line(par_h, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_a, avoid, bounds=BOUNDS))
    d.label_point(C, "C")
    d.select_objects(C_other); d.hide_selected()

    d.invoke_tool("Perp Bisector", C, D)
    pb = g.perp_bisector(C, D)
    A = g.line_line_intersect(pb, g.Line(B, D))
    d.construct_intersection(g.pick_safe_click_on_line(pb, [B, C, D, A], bounds=BOUNDS), g.lerp(B, A, 0.4), "A")

    r.draw_triangle(d, A, B, C, color="blue", weight="thick")
    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/secD_s17_ex05.png")
    d.drag_vertex(h2, [(455, 330), (380, 330), (420, 330)], step_dur=0.55)
    d.finish_problem("sketches/ch01/secD_s17_ex05_tri_sum_a_hc.gsp")


# §17 Ex. 6: Triangle ABC given b+c, a, B-C
def build_s17_06(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_secD_s17_ex06_tri_sum_a_diffBC.mp4")
    s1, s2, seg_s, ls = r.add_given_segment(d, (220, 200), (620, 200))  # b+c = 400
    a1, a2, seg_a, la = r.add_given_segment(d, (220, 265), (500, 265))  # a = 280
    vD, dp1, dp2 = r.add_given_angle(d, (960, 320), len_ray=105, deg1=0, deg2=-28, label="d0")
    v90, u90, m90 = _make_90_minus_half(d, vD, dp1, dp2)  # 76 deg

    B, X = (740, 960), (1540, 960)
    d.add_point(B, "B"); d.add_point(X)
    D = r.lay_off_on_ray(d, B, X, seg_s, ls, label="D")
    d.construct_segment(B, D); d.style(color="sky", pattern="dashed", weight="medium")

    _, c_loc7 = r.construct_locus7_circle(d, B, D, v90, u90, m90, above=True, seg_ab_exists=True, color="green")
    d.construct_circle_by_radius(B, seg_a); d.style(color="sky", pattern="dashed", weight="medium")
    c_a = g.Circle(B, la)
    pts = g.circle_circle_intersect(c_loc7, c_a)
    C = pts[0] if pts[0][1] < pts[1][1] else pts[1]
    C_other = pts[1] if C == pts[0] else pts[0]
    avoid = [B, D, C, C_other]
    d.construct_intersection(g.pick_safe_click_on_circle(c_loc7, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_a, avoid, bounds=BOUNDS))
    d.label_point(C, "C")
    d.select_objects(C_other); d.hide_selected()

    d.invoke_tool("Perp Bisector", C, D)
    pb = g.perp_bisector(C, D)
    A = g.line_line_intersect(pb, g.Line(B, D))
    d.construct_intersection(g.pick_safe_click_on_line(pb, [B, C, D, A], bounds=BOUNDS), g.lerp(B, A, 0.4), "A")

    r.draw_triangle(d, A, B, C, color="blue", weight="thick")
    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/secD_s17_ex06.png")
    d.drag_vertex(a2, [(540, 265), (460, 265), (500, 265)], step_dur=0.55)
    d.finish_problem("sketches/ch01/secD_s17_ex06_tri_sum_a_diffBC.gsp")


# §17 Ex. 7: Triangle ABC given b+c, h_c, B-C
def build_s17_07(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_secD_s17_ex07_tri_sum_hc_diffBC.mp4")
    s1, s2, seg_s, ls = r.add_given_segment(d, (220, 200), (620, 200))  # b+c = 400
    h1, h2, seg_h, lh = r.add_given_segment(d, (220, 265), (410, 265))  # hc = 190
    vD, dp1, dp2 = r.add_given_angle(d, (960, 320), len_ray=105, deg1=0, deg2=-28, label="d0")
    v90, u90, m90 = _make_90_minus_half(d, vD, dp1, dp2)  # 76 deg

    B, X = (740, 960), (1540, 960)
    d.add_point(B, "B"); d.add_point(X)
    D = r.lay_off_on_ray(d, B, X, seg_s, ls, label="D")
    d.construct_segment(B, D); d.style(color="sky", pattern="dashed", weight="medium")

    _, c_loc7 = r.construct_locus7_circle(d, B, D, v90, u90, m90, above=True, seg_ab_exists=True, color="green")
    _, par_h = r.construct_parallel_at_distance(d, B, D, seg_h, lh, above=True, line_exists=True, color="sky")
    pts = g.line_circle_intersect(par_h, c_loc7)
    C = pts[0] if pts[0][0] < pts[1][0] else pts[1]
    C_other = pts[1] if C == pts[0] else pts[0]
    avoid = [B, D, C, C_other]
    d.construct_intersection(g.pick_safe_click_on_line(par_h, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_loc7, avoid, bounds=BOUNDS))
    d.label_point(C, "C")
    d.select_objects(C_other); d.hide_selected()

    d.invoke_tool("Perp Bisector", C, D)
    pb = g.perp_bisector(C, D)
    A = g.line_line_intersect(pb, g.Line(B, D))
    d.construct_intersection(g.pick_safe_click_on_line(pb, [B, C, D, A], bounds=BOUNDS), g.lerp(B, A, 0.4), "A")

    r.draw_triangle(d, A, B, C, color="blue", weight="thick")
    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/secD_s17_ex07.png")
    d.drag_vertex(h2, [(440, 265), (370, 265), (410, 265)], step_dur=0.55)
    d.finish_problem("sketches/ch01/secD_s17_ex07_tri_sum_hc_diffBC.gsp")


# §17 Ex. 8: Triangle ABC given b+c, h_b, B-C
def build_s17_08(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_secD_s17_ex08_tri_sum_hb_diffBC.mp4")
    s1, s2, seg_s, ls = r.add_given_segment(d, (220, 200), (620, 200))  # b+c = 400
    h1, h2, seg_h, lh = r.add_given_segment(d, (220, 265), (350, 265))  # hb = 130 (max height for 104 deg = 200*tan38 = 156)
    vD, dp1, dp2 = r.add_given_angle(d, (960, 320), len_ray=105, deg1=0, deg2=-28, label="d0")
    MD = _bisect_given_angle(d, vD, dp1, dp2)
    d.construct_segment(vD, MD)
    d.construct_perp(vD, g.midpoint(vD, MD)); d.style(color="sky", pattern="dashed", weight="thin")
    rad = g.dist(vD, dp1)
    pm = g.perp_line(vD, g.Line(vD, MD))
    ux, uy = pm.direction()
    if uy > 0:
        ux, uy = -ux, -uy
    Q = (vD[0] + ux * rad, vD[1] + uy * rad)
    Q_low = (vD[0] - ux * rad, vD[1] - uy * rad)
    d.construct_circle(vD, dp1); c_d = g.Circle(vD, rad)
    cd_pt = g.pick_safe_click_on_circle(c_d, [vD, dp1, dp2, MD, Q, Q_low], bounds=BOUNDS)
    d.construct_intersection(cd_pt, (vD[0] + ux * (rad + 70), vD[1] + uy * (rad + 70)))
    d.select_objects(cd_pt, Q_low); d.hide_selected()

    C, X = (740, 920), (1540, 920)
    d.add_point(C, "C"); d.add_point(X)
    E = r.lay_off_on_ray(d, C, X, seg_s, ls, label="E")
    d.construct_segment(C, E); d.style(color="sky", pattern="dashed", weight="medium")

    _, c_loc7 = r.construct_locus7_circle(d, C, E, vD, dp1, Q, above=True, seg_ab_exists=True, color="green")
    _, par_h = r.construct_parallel_at_distance(d, C, E, seg_h, lh, above=True, line_exists=True, color="sky")
    pts = g.line_circle_intersect(par_h, c_loc7)
    B = pts[0] if pts[0][0] > pts[1][0] else pts[1]
    B_other = pts[1] if B == pts[0] else pts[0]
    avoid = [C, E, B, B_other]
    d.construct_intersection(g.pick_safe_click_on_line(par_h, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_loc7, avoid, bounds=BOUNDS))
    d.label_point(B, "B")
    d.select_objects(B_other); d.hide_selected()

    d.invoke_tool("Perp Bisector", B, E)
    pb = g.perp_bisector(B, E)
    A = g.line_line_intersect(pb, g.Line(C, E))
    d.construct_intersection(g.pick_safe_click_on_line(pb, [B, C, E, A], bounds=BOUNDS), g.lerp(C, A, 0.4), "A")

    r.draw_triangle(d, A, B, C, color="blue", weight="thick")
    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/secD_s17_ex08.png")
    d.drag_vertex(h2, [(368, 265), (325, 265), (350, 265)], step_dur=0.55)
    d.finish_problem("sketches/ch01/secD_s17_ex08_tri_sum_hb_diffBC.gsp")


# §17 Ex. 9: Triangle ABC given b, c, B-C
def build_s17_09(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_secD_s17_ex09_tri_b_c_diffBC.mp4")
    b1, b2, seg_b, lb = r.add_given_segment(d, (220, 200), (480, 200))  # b = 260
    c1, c2, seg_c, lc = r.add_given_segment(d, (220, 265), (400, 265))  # c = 180 -> b+c = 440
    vD, dp1, dp2 = r.add_given_angle(d, (960, 320), len_ray=105, deg1=0, deg2=-28, label="d0")
    v90, u90, m90 = _make_90_minus_half(d, vD, dp1, dp2)  # 76 deg

    B, X = (740, 960), (1560, 960)
    d.add_point(B, "B"); d.add_point(X)
    A = r.lay_off_on_ray(d, B, X, seg_c, lc, label="A", hide_ray=True, hide_dir_pt=False)
    D = r.lay_off_on_ray(d, A, X, seg_b, lb, label="D", hide_ray=True, hide_dir_pt=True, ray_already_exists=False)
    d.construct_segment(B, D); d.style(color="sky", pattern="dashed", weight="medium")

    _, c_loc7 = r.construct_locus7_circle(d, B, D, v90, u90, m90, above=True, seg_ab_exists=True, color="green")
    d.construct_circle(A, D); d.style(color="sky", pattern="dashed", weight="medium")
    c_b = g.Circle(A, lb)
    pts = g.circle_circle_intersect(c_loc7, c_b)
    C = pts[0] if g.dist(pts[0], D) > g.dist(pts[1], D) else pts[1]
    avoid = [B, A, D, C]
    d.construct_intersection(g.pick_safe_click_on_circle(c_loc7, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_b, avoid, bounds=BOUNDS), "C")

    r.draw_triangle(d, A, B, C, color="blue", weight="thick")
    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/secD_s17_ex09.png")
    d.drag_vertex(b2, [(520, 200), (440, 200), (480, 200)], step_dur=0.55)
    d.finish_problem("sketches/ch01/secD_s17_ex09_tri_b_c_diffBC.gsp")


def main() -> None:
    which = sys.argv[1:] or [
        "s16_01", "s16_02", "s17_01", "s17_02", "s17_03",
        "s17_04", "s17_05", "s17_06", "s17_07", "s17_08", "s17_09",
    ]
    host, port, pw = discover_vnc_endpoint()
    vnc = VNCClient(host, port, pw)
    vnc.connect()
    d = GSPDriver(vnc, speed=1.20)
    jobs = {
        "s16_01": build_s16_01, "s16_02": build_s16_02,
        "s17_01": build_s17_01, "s17_02": build_s17_02, "s17_03": build_s17_03,
        "s17_04": build_s17_04, "s17_05": build_s17_05, "s17_06": build_s17_06,
        "s17_07": build_s17_07, "s17_08": build_s17_08, "s17_09": build_s17_09,
    }
    for key in which:
        print(f"=== Running {key} ===", flush=True)
        jobs[key](d)
    vnc.close()
    print("SEC D PART 1 COMPLETE!", flush=True)


if __name__ == "__main__":
    main()

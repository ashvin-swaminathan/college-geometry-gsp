"""
Chapter I — Batch 2 constructions, dynamic verifications, and video recordings
from Nathan Altshiller-Court's *College Geometry* (2nd ed., Dover) inside
The Geometer's Sketchpad 5.11 using tools/CollegeGeometryTools.gsp.

Problems included:
  - bc08: Ch. I, §2, Basic Construction 8 — Tangents & Polar/Inverse from point to circle
  - ex14: Ch. I, §10, Ex. 14 (p. 11) — Triangle given h_a and circumradii R_1, R_2
  - c03:  Ch. I, §14, Ex. 3 (p. 20) — Triangle given a, h_a, m_a (Method of Loci)
  - s09:  Ch. I, Supp. Ex. 9(i) (p. 28) — Equal chords through intersection of two circles
  - r29:  Ch. I, Review Ex. 29 (p. 30) — Van Schooten's Theorem (PA = PB + PC)
  - r44:  Ch. I, Review Ex. 44 (p. 31) — Circle tangent to AB at B through I; IC bisects <HIK
"""
from __future__ import annotations

import math
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import geom as g
from gsp_driver import GSPDriver, HOST_PROJECT_ROOT, discover_vnc_endpoint
from vnc_client import VNCClient

BOUNDS = (150, 160, 1940, 1430)

CUSTOM_TOOL_Y = {
    "Perp Bisector": 1040,
    "Circumcircle": 1086,
    "Incircle": 1134,
    "Orthocenter": 1180,
    "Nine-Point Circle": 1228,
    "Tangents (Pt to Circle)": 1274,
    "Inverse Point": 1322,
}


def invoke_tool(d: GSPDriver, tool_name: str, *pts: g.Pt) -> None:
    d.deselect()
    d.select_custom_tool_at_y(CUSTOM_TOOL_Y[tool_name])
    for pt in pts:
        d.vnc.click(pt[0], pt[1], move_dur=d._d(0.18))
        d.pause(0.16)
    d.pause(0.28)
    d.deselect()


# ---------------------------------------------------------------------------
# 1. Ch. I, §2, Basic Construction 8 (p. 2):
#    Tangents from point P to circle (O, A) + Polar chord & Inverse point P'
# ---------------------------------------------------------------------------
def build_bc08_tangents_and_polar(d: GSPDriver, vnc: VNCClient) -> None:
    d.restart_fresh_gsp("tools/CollegeGeometryTools.gsp")
    vnc.start_recording(HOST_PROJECT_ROOT / "videos/ch01_secA_bc08_tangents_and_polar.mp4", fps=24)
    d.pause(0.4)

    O = (760, 800)
    A = (1020, 800)
    P = (1540, 680)
    d.add_point(O, "O")
    d.add_point(A, "A")
    d.add_point(P, "P")

    c_o = g.Circle(O, g.dist(O, A))
    d.construct_circle(O, A)
    d.set_color("blue")
    d.set_line_style("solid")
    d.set_line_style("thick")

    # Invoke our Tangents (Pt to Circle) and Inverse Point Custom Tools!
    invoke_tool(d, "Tangents (Pt to Circle)", O, A, P)
    invoke_tool(d, "Inverse Point", O, A, P)

    T1, T2 = g.tangent_points_from_point(P, c_o)
    P_inv = g.invert_point(P, c_o)

    # Connect polar chord T1 T2 (passes dead-center through P'!) and segment OP
    d.construct_segment(O, P)
    d.set_color("sky")
    d.set_line_style("dashed")

    d.construct_line(T1, T2)
    d.set_color("green")
    d.set_line_style("solid")
    d.set_line_style("thick")

    # Label T1, T2, P' cleanly
    d.select_objects(T1); d.show_labels(); d.rename_selected_label("T1")
    d.select_objects(T2); d.show_labels(); d.rename_selected_label("T2")
    d.select_objects(P_inv); d.show_labels(); d.rename_selected_label("P'")

    d.deselect()
    d.pause(0.4)
    vnc.screenshot(HOST_PROJECT_ROOT / "scratch/ch01_bc08_built.png")

    # Drag P in a wide sweep -> tangents, polar chord T1T2, and inverse P' stay locked!
    d.drag_vertex(P, [(1520, 1080), (1220, 1260), (1380, 420), (1540, 680)], step_dur=0.8)
    d.deselect()
    d.pause(0.4)
    vnc.stop_recording()
    d.save_as("sketches/ch01/secA_bc08_tangents_and_polar.gsp")


# ---------------------------------------------------------------------------
# 2. Ch. I, §10, Exercise 14 (p. 11):
#    Construct triangle ABC given altitude h_a and circumradii R_1, R_2 of the
#    two right triangles into which h_a divides triangle ABC.
# ---------------------------------------------------------------------------
def build_secB_ex14_clean(d: GSPDriver, vnc: VNCClient) -> None:
    d.restart_fresh_gsp("tools/CollegeGeometryTools.gsp")
    vnc.start_recording(HOST_PROJECT_ROOT / "videos/ch01_secB_ex14_altitude_two_circumradii.mp4", fps=24)
    d.pause(0.4)

    # Given segments h_a = 340, R_1 = 230, R_2 = 270
    h1, h2 = (240, 220), (580, 220)
    r1a, r1b = (240, 300), (470, 300)
    r2a, r2b = (240, 380), (510, 380)

    for p1, p2 in [(h1, h2), (r1a, r1b), (r2a, r2b)]:
        d.add_point(p1)
        d.add_point(p2)
        d.construct_segment(p1, p2)
        d.set_color("red")
        d.set_line_style("solid")
        d.set_line_style("medium")

    seg_h_pt = g.midpoint(h1, h2)
    h_len = g.dist(h1, h2)
    R1 = g.dist(r1a, r1b)
    R2 = g.dist(r2a, r2b)

    # Double R_1 and R_2 via reflection across perp at right endpoint (0 dialogs, 100% dynamic!)
    r1c = (r1b[0] + R1, r1b[1])
    r2c = (r2b[0] + R2, r2b[1])
    for pa, pb, pc in [(r1a, r1b, r1c), (r2a, r2b, r2c)]:
        seg_pt = g.lerp(pa, pb, 0.4)
        perp_b = g.perp_line(pb, g.Line(pa, pb))
        perp_pt = (pb[0], pb[1] + 80)
        d.construct_perp(pb, seg_pt)
        d.transform("mark_mirror")
        d.select_objects(pa)
        d.transform("reflect")
        d.select_objects(perp_pt)
        d.hide_selected()
        d.construct_segment(pa, pc)
        d.set_color("sky")
        d.set_line_style("dashed")

    seg_2r1_pt = g.lerp(r1b, r1c, 0.5)
    seg_2r2_pt = g.lerp(r2b, r2c, 0.5)

    # Base line l through D and helper X, erect perpendicular at D, lay off DA = h_a
    D = (1060, 1200)
    X = (1700, 1200)
    d.add_point(D, "D")
    d.add_point(X)
    d.construct_line(D, X)
    l_base = g.Line(D, X)
    base_pt = (1460, 1200)
    d.construct_perp(D, base_pt)
    perp_d = g.perp_line(D, l_base)

    # Circle (D, h_a) intersects perp_d at A (upper point)
    d.construct_circle_by_radius(D, seg_h_pt)
    c_h = g.Circle(D, h_len)
    A = (D[0], D[1] - h_len)
    A_low = (D[0], D[1] + h_len)
    avoid = [D, X, A, A_low]
    c_h_pt = g.pick_safe_click_on_circle(c_h, avoid, bounds=BOUNDS)
    perp_d_pt = (D[0], D[1] - h_len - 140)
    d.construct_intersection(c_h_pt, perp_d_pt)
    d.select_objects(A); d.show_labels(); d.rename_selected_label("A")
    # Hide helper circle (D, h_a), perp line, X, and lower intersection if in bounds
    to_hide = [c_h_pt, perp_d_pt, X]
    if A_low[1] < BOUNDS[3]:
        to_hide.append(A_low)
    d.select_objects(*to_hide)
    d.hide_selected()

    # Circles (A, 2R_1) and (A, 2R_2) intersect base line at B (left) and C (right)
    d.construct_circle_by_radius(A, seg_2r1_pt)
    d.set_color("sky"); d.set_line_style("dashed")
    d.construct_circle_by_radius(A, seg_2r2_pt)
    d.set_color("sky"); d.set_line_style("dashed")

    c_2r1 = g.Circle(A, 2 * R1)
    c_2r2 = g.Circle(A, 2 * R2)
    b_pts = g.line_circle_intersect(l_base, c_2r1)
    B = b_pts[0] if b_pts[0][0] < b_pts[1][0] else b_pts[1]
    B_other = b_pts[1] if b_pts[0][0] < b_pts[1][0] else b_pts[0]
    c_pts = g.line_circle_intersect(l_base, c_2r2)
    C = c_pts[0] if c_pts[0][0] > c_pts[1][0] else c_pts[1]
    C_other = c_pts[1] if c_pts[0][0] > c_pts[1][0] else c_pts[0]

    avoid2 = [D, A, B, B_other, C, C_other]
    c1_pt = g.pick_safe_click_on_circle(c_2r1, avoid2, bounds=BOUNDS)
    c2_pt = g.pick_safe_click_on_circle(c_2r2, avoid2, bounds=BOUNDS)
    base_pt2 = g.pick_safe_click_on_line(l_base, avoid2, bounds=BOUNDS)
    d.construct_intersection(c1_pt, base_pt2)
    d.construct_intersection(c2_pt, base_pt2)

    d.select_objects(B); d.show_labels(); d.rename_selected_label("B")
    d.select_objects(C); d.show_labels(); d.rename_selected_label("C")
    # Hide unused intersections and large construction circles
    d.select_objects(B_other, C_other, c1_pt, c2_pt)
    d.hide_selected()

    # Draw triangle ABC in thick blue and altitude AD in red dashed
    for u, v in [(A, B), (B, C), (C, A)]:
        d.construct_segment(u, v)
        d.set_color("blue")
        d.set_line_style("solid")
        d.set_line_style("thick")
    d.construct_segment(A, D)
    d.set_color("red")
    d.set_line_style("dashed")

    # Verify with our Circumcircle Custom Tool on BOTH right sub-triangles ADB and ADC!
    invoke_tool(d, "Circumcircle", A, D, B)
    invoke_tool(d, "Circumcircle", A, D, C)

    d.deselect()
    d.pause(0.4)
    vnc.screenshot(HOST_PROJECT_ROOT / "scratch/ch01_secB_ex14_built.png")

    # Dynamically drag h_a endpoint h2 -> watch triangle and both circumcircles morph!
    d.drag_vertex(h2, [(500, 220), (630, 220), (580, 220)], step_dur=0.8)
    d.deselect()
    d.pause(0.4)
    vnc.stop_recording()
    d.save_as("sketches/ch01/secB_ex14_altitude_two_circumradii.gsp")


# ---------------------------------------------------------------------------
# 3. Ch. I, §14 (Geometric Loci), Exercise 3 (p. 20):
#    Construct triangle ABC given a, h_a, m_a.
# ---------------------------------------------------------------------------
def build_secC_ex03(d: GSPDriver, vnc: VNCClient) -> None:
    d.restart_fresh_gsp("tools/CollegeGeometryTools.gsp")
    vnc.start_recording(HOST_PROJECT_ROOT / "videos/ch01_secC_ex03_triangle_a_ha_ma.mp4", fps=24)
    d.pause(0.4)

    # Compact given segments so ALL construction circles fit 100% inside canvas (zero scrolling!)
    # a = 420, h_a = 270, m_a = 330
    a1, a2 = (240, 210), (660, 210)
    h1, h2 = (240, 280), (510, 280)
    m1, m2 = (240, 350), (570, 350)
    for p1, p2 in [(a1, a2), (h1, h2), (m1, m2)]:
        d.add_point(p1)
        d.add_point(p2)
        d.construct_segment(p1, p2)
        d.set_color("red")
        d.set_line_style("solid")
        d.set_line_style("medium")

    seg_a_pt = g.midpoint(a1, a2)
    seg_h_pt = g.midpoint(h1, h2)
    seg_m_pt = g.midpoint(m1, m2)
    a_len, h_len, m_len = g.dist(a1, a2), g.dist(h1, h2), g.dist(m1, m2)

    # Base BC = a on horizontal ray (centered at y = 960 so circle (B, a) bottom = 1380 < 1450!)
    B = (740, 960)
    X = (1560, 960)
    d.add_point(B, "B")
    d.add_point(X)
    d.construct_ray(B, X)
    d.construct_circle_by_radius(B, seg_a_pt)
    c_a = g.Circle(B, a_len)
    C = (B[0] + a_len, B[1])
    c_a_pt = g.pick_safe_click_on_circle(c_a, [B, X, C], bounds=BOUNDS)
    ray_pt = (1380, 960)
    d.construct_intersection(c_a_pt, ray_pt, "C")
    d.select_objects(c_a_pt, ray_pt, X)
    d.hide_selected()

    d.construct_segment(B, C)
    Ma = g.midpoint(B, C)
    d.construct_midpoint(Ma, "Ma")

    # Locus 1: Line parallel to BC at distance h_a
    d.construct_perp(B, g.lerp(B, C, 0.25))
    d.construct_circle_by_radius(B, seg_h_pt)
    c_h = g.Circle(B, h_len)
    H_pt = (B[0], B[1] - h_len)
    H_low = (B[0], B[1] + h_len)
    c_h_pt = g.pick_safe_click_on_circle(c_h, [B, C, Ma, H_pt, H_low], bounds=BOUNDS)
    perp_b_pt = (B[0], B[1] - h_len - 130)
    d.construct_intersection(c_h_pt, perp_b_pt)
    d.construct_parallel(H_pt, g.lerp(B, C, 0.25))
    d.set_color("green")
    d.set_line_style("dashed")
    d.select_objects(c_h_pt, perp_b_pt, H_pt, H_low)
    d.hide_selected()

    # Locus 2: Circle (Ma, m_a)
    d.construct_circle_by_radius(Ma, seg_m_pt)
    d.set_color("sky")
    d.set_line_style("dashed")

    locus_line = g.Line(H_pt, (H_pt[0] + 500, H_pt[1]))
    c_m = g.Circle(Ma, m_len)
    a_pts = g.line_circle_intersect(locus_line, c_m)
    A = a_pts[0] if a_pts[0][0] < a_pts[1][0] else a_pts[1]
    A2 = a_pts[1] if a_pts[0][0] < a_pts[1][0] else a_pts[0]
    avoid = [B, C, Ma, A, A2]
    locus_pt = g.pick_safe_click_on_line(locus_line, avoid, bounds=BOUNDS)
    c_m_pt = g.pick_safe_click_on_circle(c_m, avoid, bounds=BOUNDS)
    d.construct_intersection(locus_pt, c_m_pt)
    d.select_objects(A); d.show_labels(); d.rename_selected_label("A")
    d.select_objects(A2); d.hide_selected()

    # Complete triangle ABC (thick blue) and median AMa (red dashed)
    for u, v in [(A, B), (B, C), (C, A)]:
        d.construct_segment(u, v)
        d.set_color("blue")
        d.set_line_style("solid")
        d.set_line_style("thick")
    d.construct_segment(A, Ma)
    d.set_color("red")
    d.set_line_style("dashed")

    d.deselect()
    d.pause(0.4)
    vnc.screenshot(HOST_PROJECT_ROOT / "scratch/ch01_secC_ex03_built.png")

    # Dynamically drag m_a endpoint m2 -> A glides along the green parallel locus line!
    d.drag_vertex(m2, [(680, 350), (535, 350), (570, 350)], step_dur=0.8)
    d.deselect()
    d.pause(0.4)
    vnc.stop_recording()
    d.save_as("sketches/ch01/secC_ex03_triangle_a_ha_ma.gsp")


# ---------------------------------------------------------------------------
# 4. Ch. I, Supplementary Exercise 9(i) (p. 28):
#    Through an intersection P of two given circles, draw a line on which
#    the two circles intercept equal chords (PX = PY).
# ---------------------------------------------------------------------------
def build_supp_ex09(d: GSPDriver, vnc: VNCClient) -> None:
    d.restart_fresh_gsp("tools/CollegeGeometryTools.gsp")
    vnc.start_recording(HOST_PROJECT_ROOT / "videos/ch01_supp_ex09_equal_chords.mp4", fps=24)
    d.pause(0.4)

    O1 = (780, 820)
    A1 = (1080, 820)  # r1 = 300
    O2 = (1220, 740)
    A2 = (1460, 740)  # r2 = 240
    d.add_point(O1, "O1")
    d.add_point(A1)
    d.add_point(O2, "O2")
    d.add_point(A2)

    c1 = g.Circle(O1, g.dist(O1, A1))
    c2 = g.Circle(O2, g.dist(O2, A2))
    d.construct_circle(O1, A1)
    d.set_color("blue"); d.set_line_style("solid"); d.set_line_style("thick")
    d.construct_circle(O2, A2)
    d.set_color("blue"); d.set_line_style("solid"); d.set_line_style("thick")

    # Intersection P (upper) of the two circles
    p_pts = g.circle_circle_intersect(c1, c2)
    P = p_pts[0] if p_pts[0][1] < p_pts[1][1] else p_pts[1]
    P2 = p_pts[1] if p_pts[0][1] < p_pts[1][1] else p_pts[0]
    avoid = [O1, A1, O2, A2, P, P2]
    c1_pt = g.pick_safe_click_on_circle(c1, avoid, bounds=BOUNDS)
    c2_pt = g.pick_safe_click_on_circle(c2, avoid, bounds=BOUNDS)
    d.construct_intersection(c1_pt, c2_pt)
    d.select_objects(P); d.show_labels(); d.rename_selected_label("P")
    d.select_objects(P2); d.hide_selected()

    # Segment O1 O2, midpoint M, segment PM, required line l perp to PM at P!
    d.construct_segment(O1, O2)
    d.set_color("sky"); d.set_line_style("dashed")
    M = g.midpoint(O1, O2)
    d.construct_midpoint(M, "M")
    d.construct_segment(P, M)
    d.set_color("sky"); d.set_line_style("dashed")

    l_pm = g.Line(P, M)
    l_req = g.perp_line(P, l_pm)
    d.construct_perp(P, g.midpoint(P, M))
    d.set_color("sky"); d.set_line_style("dashed")

    # Branch-swap-free chord endpoints X and Y via reflections!
    x_pts = g.line_circle_intersect(l_req, c1)
    X = x_pts[0] if g.dist(x_pts[0], P) > g.dist(x_pts[1], P) else x_pts[1]
    y_pts = g.line_circle_intersect(l_req, c2)
    Y = y_pts[0] if g.dist(y_pts[0], P) > g.dist(y_pts[1], P) else y_pts[1]

    avoid2 = avoid + [M, X, Y]
    req_pt = g.pick_safe_click_on_line(l_req, avoid2, bounds=BOUNDS)

    perp1 = g.perp_line(O1, l_req)
    perp1_pt = g.pick_safe_click_on_line(perp1, avoid2, bounds=BOUNDS)
    d.construct_perp(O1, req_pt)
    d.transform("mark_mirror")
    d.select_objects(P); d.transform("reflect")
    d.show_labels(); d.rename_selected_label("X")
    d.select_objects(perp1_pt); d.hide_selected()

    perp2 = g.perp_line(O2, l_req)
    perp2_pt = g.pick_safe_click_on_line(perp2, avoid2, bounds=BOUNDS)
    d.construct_perp(O2, req_pt)
    d.transform("mark_mirror")
    d.select_objects(P); d.transform("reflect")
    d.show_labels(); d.rename_selected_label("Y")
    d.select_objects(perp2_pt); d.hide_selected()

    # Highlight the two EQUAL chords PX (red) and PY (green), plus verification circle (P, X) passing through Y!
    d.construct_segment(P, X)
    d.set_color("red"); d.set_line_style("solid"); d.set_line_style("thick")
    d.construct_segment(P, Y)
    d.set_color("green"); d.set_line_style("solid"); d.set_line_style("thick")
    d.construct_circle(P, X)
    d.set_color("purple"); d.set_line_style("dashed")

    d.deselect()
    d.pause(0.4)
    vnc.screenshot(HOST_PROJECT_ROOT / "scratch/ch01_supp_ex09_built.png")

    # Dynamically drag O2 -> watch the two chords stay identically equal (both inside circle (P, X))!
    d.drag_vertex(O2, [(1240, 960), (1120, 620), (1220, 740)], step_dur=0.8)
    d.deselect()
    d.pause(0.4)
    vnc.stop_recording()
    d.save_as("sketches/ch01/supp_ex09_equal_chords.gsp")


# ---------------------------------------------------------------------------
# 5. Ch. I, Review Exercise 29 (p. 30 — Van Schooten's Theorem):
#    For equilateral triangle ABC and P on minor arc BC of its circumcircle,
#    PA = PB + PC (with live geometric splitting point D on PA: PD = PB, DA = PC).
# ---------------------------------------------------------------------------
def build_rev_ex29_van_schooten(d: GSPDriver, vnc: VNCClient) -> None:
    d.restart_fresh_gsp("tools/CollegeGeometryTools.gsp")
    vnc.start_recording(HOST_PROJECT_ROOT / "videos/ch01_rev_ex29_van_schooten.mp4", fps=24)
    d.pause(0.4)

    # Construct equilateral triangle ABC cleanly via circles (B, C) and (C, B)
    B = (660, 1020)
    C = (1380, 1020)
    d.add_point(B, "B")
    d.add_point(C, "C")
    d.construct_circle(B, C)
    d.construct_circle(C, B)
    cb, cc = g.Circle(B, g.dist(B, C)), g.Circle(C, g.dist(C, B))
    a_pts = g.circle_circle_intersect(cb, cc)
    A = a_pts[0] if a_pts[0][1] < a_pts[1][1] else a_pts[1]
    A_low = a_pts[1] if a_pts[0][1] < a_pts[1][1] else a_pts[0]
    avoid = [B, C, A, A_low]
    cb_pt = g.pick_safe_click_on_circle(cb, avoid, bounds=BOUNDS)
    cc_pt = g.pick_safe_click_on_circle(cc, avoid, bounds=BOUNDS)
    d.construct_intersection(cb_pt, cc_pt)
    d.select_objects(A); d.show_labels(); d.rename_selected_label("A")
    to_hide = [cb_pt, cc_pt]
    if A_low[1] < BOUNDS[3]:
        to_hide.append(A_low)
    d.select_objects(*to_hide)
    d.hide_selected()

    for u, v in [(A, B), (B, C), (C, A)]:
        d.construct_segment(u, v)
        d.set_color("black"); d.set_line_style("solid"); d.set_line_style("thick")

    # Invoke our Circumcircle Custom Tool on (A, B, C)!
    invoke_tool(d, "Circumcircle", A, B, C)
    circ = g.circumcircle(A, B, C)

    # Place P on minor arc BC of the circumcircle (angle ~ 65 deg in screen coords where +y is down!)
    P = circ.point_at_angle(65)
    d.add_point(P, "P")

    # Connect PA, PB, PC
    d.construct_segment(P, B)
    d.set_color("green"); d.set_line_style("solid"); d.set_line_style("thick")
    d.construct_segment(P, C)
    d.set_color("red"); d.set_line_style("solid"); d.set_line_style("thick")
    d.construct_segment(P, A)
    d.set_color("sky"); d.set_line_style("dashed")

    # Circle (P, B) intersects segment PA at D so PD = PB and DA = PC!
    d.construct_circle(P, B)
    d.set_color("green"); d.set_line_style("dashed")
    c_pb = g.Circle(P, g.dist(P, B))
    l_pa = g.Line(P, A)
    d_pts = g.line_circle_intersect(l_pa, c_pb)
    # Pick D lying BETWEEN P and A!
    D = d_pts[0] if g.dist(d_pts[0], A) < g.dist(d_pts[1], A) else d_pts[1]
    avoid2 = [A, B, C, circ.center, P, D]
    c_pb_pt = g.pick_safe_click_on_circle(c_pb, avoid2, bounds=BOUNDS)
    pa_pt = g.lerp(D, A, 0.5)
    d.construct_intersection(c_pb_pt, pa_pt, "D")

    # Color PD = PB in thick green, DA = PC in thick red, and equilateral chord BD in green!
    d.construct_segment(P, D)
    d.set_color("green"); d.set_line_style("solid"); d.set_line_style("thick")
    d.construct_segment(D, A)
    d.set_color("red"); d.set_line_style("solid"); d.set_line_style("thick")
    d.construct_segment(B, D)
    d.set_color("green"); d.set_line_style("dashed")

    d.deselect()
    d.pause(0.4)
    vnc.screenshot(HOST_PROJECT_ROOT / "scratch/ch01_rev_ex29_built.png")

    # Slide P smoothly along minor arc BC -> watch D split PA into green (=PB) + red (=PC)!
    d.drag_vertex(
        P,
        [circ.point_at_angle(115), circ.point_at_angle(90), circ.point_at_angle(48), circ.point_at_angle(65)],
        step_dur=0.85,
    )
    d.deselect()
    d.pause(0.4)
    vnc.stop_recording()
    d.save_as("sketches/ch01/rev_ex29_van_schooten.gsp")


# ---------------------------------------------------------------------------
# 6. Ch. I, Review Exercise 44 (p. 31):
#    Circle touching AB at B and passing through incenter I of triangle ABC
#    meets AC in H, K. Prove IC bisects angle HIK!
# ---------------------------------------------------------------------------
def build_rev_ex44_incenter_circle(d: GSPDriver, vnc: VNCClient) -> None:
    d.restart_fresh_gsp("tools/CollegeGeometryTools.gsp")
    vnc.start_recording(HOST_PROJECT_ROOT / "videos/ch01_rev_ex44_incenter_circle.mp4", fps=24)
    d.pause(0.4)

    A, B, C = (520, 1300), (1200, 1300), (880, 900)
    d.add_point(A, "A")
    d.add_point(B, "B")
    d.add_point(C, "C")
    for u, v in [(A, B), (B, C), (C, A)]:
        d.construct_segment(u, v)
        d.set_color("black"); d.set_line_style("solid"); d.set_line_style("thick")

    # Invoke our Incircle Custom Tool on (A, B, C) -> gets incenter I & incircle!
    invoke_tool(d, "Incircle", A, B, C)
    inc = g.incircle(A, B, C)
    I = inc.center
    d.select_objects(I); d.show_labels(); d.rename_selected_label("I")

    # Circle touching AB at B and passing through I:
    # Center O' = intersection of perp(B, AB) and Perp Bisector(B, I)!
    invoke_tool(d, "Perp Bisector", B, I)
    d.construct_perp(B, g.lerp(A, B, 0.35))
    d.set_color("sky"); d.set_line_style("dashed")

    pb_bi = g.perp_bisector(B, I)
    perp_b = g.perp_line(B, g.Line(A, B))
    O_prime = g.line_line_intersect(pb_bi, perp_b)
    M_bi = g.midpoint(B, I)
    avoid = [A, B, C, I, M_bi, O_prime]
    pb_pt = g.pick_safe_click_on_line(pb_bi, avoid, bounds=BOUNDS)
    perp_b_pt = g.pick_safe_click_on_line(perp_b, avoid, bounds=BOUNDS)
    d.construct_intersection(pb_pt, perp_b_pt)

    # Construct circle (O', B) in blue!
    d.construct_circle(O_prime, B)
    d.set_color("blue"); d.set_line_style("solid"); d.set_line_style("thick")

    # Hide helper perp lines & midpoint M_bi
    d.select_objects(pb_pt, perp_b_pt, M_bi)
    d.hide_selected()

    # Intersect circle (O', B) with line AC at H and K!
    c_op = g.Circle(O_prime, g.dist(O_prime, B))
    l_ac = g.Line(A, C)
    hk_pts = g.line_circle_intersect(l_ac, c_op)
    H = hk_pts[0] if hk_pts[0][1] > hk_pts[1][1] else hk_pts[1]
    K = hk_pts[1] if hk_pts[0][1] > hk_pts[1][1] else hk_pts[0]
    avoid2 = [A, B, C, I, O_prime, H, K]
    c_op_pt = g.pick_safe_click_on_circle(c_op, avoid2, bounds=BOUNDS)
    ac_pt = l_ac.point_at(1.45)  # clean open space along line AC between C and K!
    d.construct_line(A, C)
    d.set_color("sky"); d.set_line_style("dashed")
    d.construct_intersection(c_op_pt, ac_pt)
    d.select_objects(H); d.show_labels(); d.rename_selected_label("H")
    d.select_objects(K); d.show_labels(); d.rename_selected_label("K")

    # Draw IH and IK in purple, and genuine Angle Bisector of <HIK in thick red -> passes DEAD-CENTER through C!!
    d.construct_segment(I, H)
    d.set_color("purple"); d.set_line_style("solid"); d.set_line_style("thick")
    d.construct_segment(I, K)
    d.set_color("purple"); d.set_line_style("solid"); d.set_line_style("thick")
    d.construct_angle_bisector(H, I, K)
    d.set_color("red"); d.set_line_style("solid"); d.set_line_style("thick")

    d.deselect()
    d.pause(0.4)
    vnc.screenshot(HOST_PROJECT_ROOT / "scratch/ch01_rev_ex44_built.png")

    # Drag vertex C -> angle bisector of <HIK stays 100% locked onto vertex C!!
    d.drag_vertex(C, [(930, 880), (830, 920), (890, 860), (880, 900)], step_dur=0.8)
    d.deselect()
    d.pause(0.4)
    vnc.stop_recording()
    d.save_as("sketches/ch01/rev_ex44_incenter_circle.gsp")


def main() -> None:
    which = sys.argv[1:] or ["bc08", "ex14", "c03", "s09", "r29", "r44"]
    host, port, pw = discover_vnc_endpoint()
    vnc = VNCClient(host, port, pw)
    vnc.connect()
    d = GSPDriver(vnc, speed=1.15)
    jobs = {
        "bc08": build_bc08_tangents_and_polar,
        "ex14": build_secB_ex14_clean,
        "c03": build_secC_ex03,
        "s09": build_supp_ex09,
        "r29": build_rev_ex29_van_schooten,
        "r44": build_rev_ex44_incenter_circle,
    }
    for key in which:
        print(f"=== Running {key} ===", flush=True)
        jobs[key](d, vnc)
    vnc.close()
    print("BATCH 2 COMPLETE!", flush=True)


if __name__ == "__main__":
    main()

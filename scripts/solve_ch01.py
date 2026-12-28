"""
Construct, dynamically verify, and record Chapter I Showcase & Exercises from
Nathan Altshiller-Court's *College Geometry* inside Geometer's Sketchpad 5.11,
accelerated by our reusable Custom Tools Library (tools/CollegeGeometryTools.gsp).
"""
from __future__ import annotations

import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import geom as g
from gsp_driver import GSPDriver, HOST_PROJECT_ROOT, discover_vnc_endpoint
from vnc_client import VNCClient

BOUNDS = (150, 160, 1940, 1430)

# Calibrated Y coordinates inside the Custom Tools popup menu for tools/CollegeGeometryTools.gsp
# (updated from scratch/custom_tools_menu_map.png)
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
    """Select a Custom Tool from This Document and apply it to existing points."""
    d.deselect()
    d.select_custom_tool_at_y(CUSTOM_TOOL_Y[tool_name])
    for pt in pts:
        d.vnc.click(pt[0], pt[1], move_dur=d._d(0.18))
        d.pause(0.16)
    d.pause(0.25)
    d.deselect()


# ---------------------------------------------------------------------------
# 1. Showcase: Euler Line + Circumcircle + Incircle + Orthocenter + Nine-Point
#    (Demonstrating our Custom Tools Library in action!)
# ---------------------------------------------------------------------------
def build_00_euler_line_showcase(d: GSPDriver, vnc: VNCClient) -> None:
    d.restart_fresh_gsp("tools/CollegeGeometryTools.gsp")
    vnc.start_recording(HOST_PROJECT_ROOT / "videos/ch01_00_euler_line_custom_tools.mp4", fps=24)
    d.pause(0.4)

    A, B, C = (560, 1140), (1500, 1140), (880, 420)
    d.add_point(A, "A")
    d.add_point(B, "B")
    d.add_point(C, "C")
    d.construct_segment(A, B)
    d.construct_segment(B, C)
    d.construct_segment(C, A)

    # Apply 4 Custom Tools in rapid succession!
    invoke_tool(d, "Circumcircle", A, B, C)
    invoke_tool(d, "Orthocenter", A, B, C)
    invoke_tool(d, "Nine-Point Circle", A, B, C)
    invoke_tool(d, "Incircle", A, B, C)

    # Construct the Euler Line through O and H (passing right through N!)
    O = g.circumcircle(A, B, C).center
    H = g.orthocenter(A, B, C)
    d.construct_line(O, H)
    d.set_color("red")
    d.set_line_style("solid")
    d.set_line_style("thick")
    d.deselect()
    d.pause(0.5)
    vnc.screenshot(HOST_PROJECT_ROOT / "scratch/ch01_00_euler_built.png")

    # Dynamic drag of C across acute -> obtuse -> acute!
    d.drag_vertex(C, [(1260, 440), (1520, 620), (680, 460), (880, 420)], step_dur=0.85)
    d.deselect()
    d.pause(0.5)
    vnc.stop_recording()
    d.save_as("sketches/ch01/00_euler_line_custom_tools.gsp")


# ---------------------------------------------------------------------------
# 2. Ch. I, Sec. A, Ex. 5 (p. 2): Construct triangle ABC given a, b, m_a
# ---------------------------------------------------------------------------
def build_secA_ex05(d: GSPDriver, vnc: VNCClient) -> None:
    d.restart_fresh_gsp("tools/CollegeGeometryTools.gsp")
    vnc.start_recording(HOST_PROJECT_ROOT / "videos/ch01_secA_ex05_triangle_a_b_ma.mp4", fps=24)
    d.pause(0.4)

    # Set down the 3 given segments at top-left (following Altshiller-Court §10)
    a1, a2 = (260, 230), (820, 230)    # a = 560
    b1, b2 = (260, 310), (740, 310)    # b = 480
    m1, m2 = (260, 390), (710, 390)    # m_a = 450

    for p1, p2, lbl1, lbl2 in [(a1, a2, "a1", "a2"), (b1, b2, "b1", "b2"), (m1, m2, "m1", "m2")]:
        d.add_point(p1)
        d.add_point(p2)
        d.construct_segment(p1, p2)
    seg_a_pt = g.midpoint(a1, a2)
    seg_b_pt = g.midpoint(b1, b2)
    seg_m_pt = g.midpoint(m1, m2)

    # Construct base BC = a on a horizontal ray from B
    B = (660, 1200)
    X = (1660, 1200)
    d.add_point(B, "B")
    d.add_point(X)
    d.construct_ray(B, X)
    ray_bx = g.Line(B, X)

    # Circle (B, a) intersects ray BX at C
    d.construct_circle_by_radius(B, seg_a_pt)
    c_a = g.Circle(B, g.dist(a1, a2))
    C = (B[0] + c_a.radius, B[1])
    avoid = [B, X, C]
    c_a_pt = g.pick_safe_click_on_circle(c_a, avoid, bounds=BOUNDS)
    ray_pt = g.lerp(B, X, 0.85)
    d.construct_intersection(c_a_pt, ray_pt, "C")
    # Hide helper circle (B, a), ray BX, and helper point X
    d.select_objects(c_a_pt, ray_pt, X)
    d.hide_selected()

    # Segment BC and its midpoint M_a
    d.construct_segment(B, C)
    Ma = g.midpoint(B, C)
    d.construct_midpoint(Ma, "Ma")

    # Circles (C, b) and (M_a, m_a)
    d.construct_circle_by_radius(C, seg_b_pt)
    d.set_color("sky")
    d.set_line_style("dashed")
    d.construct_circle_by_radius(Ma, seg_m_pt)
    d.set_color("sky")
    d.set_line_style("dashed")

    c_b = g.Circle(C, g.dist(b1, b2))
    c_m = g.Circle(Ma, g.dist(m1, m2))
    I1, I2 = g.circle_circle_intersect(c_b, c_m)
    A = I1 if I1[1] < I2[1] else I2  # upper intersection
    A_other = I2 if I1[1] < I2[1] else I1
    avoid2 = [B, C, Ma, A, A_other]
    c_b_pt = g.pick_safe_click_on_circle(c_b, avoid2, bounds=BOUNDS)
    c_m_pt = g.pick_safe_click_on_circle(c_m, avoid2, bounds=BOUNDS)
    d.construct_intersection(c_b_pt, c_m_pt)
    # Hide lower intersection if visible on canvas, label upper intersection A
    if BOUNDS[0] <= A_other[0] <= BOUNDS[2] and BOUNDS[1] <= A_other[1] <= BOUNDS[3]:
        d.select_objects(A_other)
        d.hide_selected()
    d.select_objects(A)
    d.show_labels()
    d.rename_selected_label("A")

    # Complete triangle ABC (thick blue) and median AM_a (red dashed)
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
    vnc.screenshot(HOST_PROJECT_ROOT / "scratch/ch01_secA_ex05_built.png")

    # Dynamic drag of given segment m_a endpoint m2!
    d.drag_vertex(m2, [(820, 390), (580, 390), (710, 390)], step_dur=0.75)
    d.deselect()
    d.pause(0.4)
    vnc.stop_recording()
    d.save_as("sketches/ch01/secA_ex05_triangle_a_b_ma.gsp")


# ---------------------------------------------------------------------------
# 3. Ch. I, Sec. B, Ex. 6 (p. 10): Circle centered at P bisecting circle (O, A)
# ---------------------------------------------------------------------------
def build_secB_ex06(d: GSPDriver, vnc: VNCClient) -> None:
    d.restart_fresh_gsp("tools/CollegeGeometryTools.gsp")
    vnc.start_recording(HOST_PROJECT_ROOT / "videos/ch01_secB_ex06_bisecting_circle.mp4", fps=24)
    d.pause(0.4)

    O = (820, 820)
    A = (1040, 820)
    P = (1420, 560)
    d.add_point(O, "O")
    d.add_point(A, "A")
    d.add_point(P, "P")

    c_o = g.Circle(O, g.dist(O, A))
    d.construct_circle(O, A)
    d.set_color("blue")
    d.set_line_style("thick")

    # Line OP and perpendicular to OP through O -> diameter D1 D2
    d.construct_line(O, P)
    d.set_color("sky")
    d.set_line_style("dashed")
    l_op = g.Line(O, P)
    perp_o = g.perp_line(O, l_op)
    D1, D2 = g.line_circle_intersect(perp_o, c_o)
    avoid = [O, A, P, D1, D2]
    op_pt = g.pick_safe_click_on_line(l_op, avoid, bounds=BOUNDS)
    d.construct_perp(O, op_pt)
    d.set_color("sky")
    d.set_line_style("dashed")

    perp_pt = g.pick_safe_click_on_line(perp_o, avoid, bounds=BOUNDS)
    c_o_pt = g.pick_safe_click_on_circle(c_o, avoid, bounds=BOUNDS)
    d.construct_intersection(perp_pt, c_o_pt)

    # Highlight diameter D1D2 in green and bisecting circle (P, D1) in thick red!
    d.construct_segment(D1, D2)
    d.set_color("green")
    d.set_line_style("solid")
    d.set_line_style("thick")

    d.construct_circle(P, D1)
    d.set_color("red")
    d.set_line_style("solid")
    d.set_line_style("thick")

    d.deselect()
    d.pause(0.4)
    vnc.screenshot(HOST_PROJECT_ROOT / "scratch/ch01_secB_ex06_built.png")

    # Drag P around in a sweeping arc — common chord ALWAYS stays a diameter of (O, A)!
    d.drag_vertex(P, [(1480, 1020), (1180, 1240), (1280, 440), (1420, 560)], step_dur=0.8)
    d.deselect()
    d.pause(0.4)
    vnc.stop_recording()
    d.save_as("sketches/ch01/secB_ex06_bisecting_circle.gsp")


# ---------------------------------------------------------------------------
# 4. Ch. I, Review Ex. 47 (p. 31): Mediators of AC, AB meet AB, AC in P, Q;
#    B, C, P, Q, O are concyclic! (Accelerated by Perp Bisector & Circumcircle tools)
# ---------------------------------------------------------------------------
def build_rev_ex47(d: GSPDriver, vnc: VNCClient) -> None:
    d.restart_fresh_gsp("tools/CollegeGeometryTools.gsp")
    vnc.start_recording(HOST_PROJECT_ROOT / "videos/ch01_rev_ex47_concyclic_BCPQO.mp4", fps=24)
    d.pause(0.4)

    A, B, C = (880, 380), (580, 1100), (1500, 1100)
    d.add_point(A, "A")
    d.add_point(B, "B")
    d.add_point(C, "C")
    d.construct_line(A, B)
    d.construct_line(A, C)
    d.construct_segment(B, C)

    # Use our Custom Tool: Perp Bisector on (A, C) and (A, B)!
    invoke_tool(d, "Perp Bisector", A, C)
    invoke_tool(d, "Perp Bisector", A, B)

    pb_ac = g.perp_bisector(A, C)
    pb_ab = g.perp_bisector(A, B)
    l_ab = g.Line(A, B)
    l_ac = g.Line(A, C)
    P = g.line_line_intersect(pb_ac, l_ab)
    Q = g.line_line_intersect(pb_ab, l_ac)
    O = g.line_line_intersect(pb_ac, pb_ab)
    Mac, Mab = g.midpoint(A, C), g.midpoint(A, B)
    avoid = [A, B, C, P, Q, O, Mac, Mab]

    pb_ac_pt = g.pick_safe_click_on_line(pb_ac, avoid, bounds=BOUNDS)
    pb_ab_pt = g.pick_safe_click_on_line(pb_ab, avoid, bounds=BOUNDS)
    ab_pt = g.pick_safe_click_on_line(l_ab, avoid, bounds=BOUNDS)
    ac_pt = g.pick_safe_click_on_line(l_ac, avoid, bounds=BOUNDS)

    d.construct_intersection(pb_ac_pt, ab_pt, "P")
    d.construct_intersection(pb_ab_pt, ac_pt, "Q")
    d.construct_intersection(pb_ac_pt, pb_ab_pt, "O")

    # Apply our Circumcircle Custom Tool to (B, C, O) -> passes dead-center through P and Q too!
    invoke_tool(d, "Circumcircle", B, C, O)

    # Also highlight triangle ABC edges cleanly
    for u, v in [(A, B), (B, C), (C, A)]:
        d.construct_segment(u, v)
        d.set_color("red")
        d.set_line_style("solid")
        d.set_line_style("thick")

    d.deselect()
    d.pause(0.5)
    vnc.screenshot(HOST_PROJECT_ROOT / "scratch/ch01_rev_ex47_built.png")

    # Dynamic drag of A — watch P, Q, O stay glued to circle (BCO)!
    d.drag_vertex(A, [(1220, 420), (740, 460), (960, 300), (880, 380)], step_dur=0.8)
    d.deselect()
    d.pause(0.5)
    vnc.stop_recording()
    d.save_as("sketches/ch01/rev_ex47_concyclic_BCPQO.gsp")


# ---------------------------------------------------------------------------
# 5. Ch. I, Review Ex. 59 (p. 32 — Olympiad Locus Problem!):
#    Fixed A, B, C, D on (O); PC & PD meet (O) again in Q, R;
#    locus of S = second intersection of (PQB) & (PRA) is a fixed circle through A, B!
# ---------------------------------------------------------------------------
def build_rev_ex59(d: GSPDriver, vnc: VNCClient) -> None:
    d.restart_fresh_gsp("tools/CollegeGeometryTools.gsp")
    vnc.start_recording(HOST_PROJECT_ROOT / "videos/ch01_rev_ex59_olympiad_locus.mp4", fps=24)
    d.pause(0.4)

    O = (980, 780)
    R_rad = 310.0
    c_o = g.Circle(O, R_rad)
    # Place O and A on circle (O), then construct (O, A)
    A = c_o.point_at_angle(215)
    d.add_point(O, "O")
    d.add_point(A, "A")
    d.construct_circle(O, A)
    d.set_color("black")
    d.set_line_style("thick")

    # Place B, C, D directly ON circle (O, A) using Point tool clicking right on the circle!
    B = c_o.point_at_angle(-30)
    C = c_o.point_at_angle(55)
    D = c_o.point_at_angle(135)
    d.add_point(B, "B")
    d.add_point(C, "C")
    d.add_point(D, "D")

    # Free variable point P in the plane!
    P = (1460, 620)
    d.add_point(P, "P")

    # Lines PC and PD meet (O) again at Q and R.
    # To make Q, R, and S 100% branch-swap-free across the entire plane (classic GSP pro trick!),
    # we construct Q = reflect(C, perp(O, PC)), R = reflect(D, perp(O, PD)),
    # and S = reflect(P, line of centers O1 O2 of (PQB) and (PRA))!
    d.construct_line(P, C)
    d.set_color("sky")
    d.set_line_style("dashed")
    d.construct_line(P, D)
    d.set_color("sky")
    d.set_line_style("dashed")

    l_pc, l_pd = g.Line(P, C), g.Line(P, D)
    q_pts = g.line_circle_intersect(l_pc, c_o)
    Q = q_pts[0] if g.dist(q_pts[0], C) > g.dist(q_pts[1], C) else q_pts[1]
    r_pts = g.line_circle_intersect(l_pd, c_o)
    R = r_pts[0] if g.dist(r_pts[0], D) > g.dist(r_pts[1], D) else r_pts[1]

    avoid = [O, A, B, C, D, P, Q, R]
    pc_pt = g.pick_safe_click_on_line(l_pc, avoid, bounds=BOUNDS)
    pd_pt = g.pick_safe_click_on_line(l_pd, avoid, bounds=BOUNDS)

    # Q = reflection of C across perp from O to line PC
    perp_pc = g.perp_line(O, l_pc)
    perp_pc_pt = g.pick_safe_click_on_line(perp_pc, avoid, bounds=BOUNDS)
    d.construct_perp(O, pc_pt)
    d.transform("mark_mirror")
    d.select_objects(C)
    d.transform("reflect")
    d.show_labels()
    d.rename_selected_label("Q")
    d.select_objects(perp_pc_pt)
    d.hide_selected()

    # R = reflection of D across perp from O to line PD
    perp_pd = g.perp_line(O, l_pd)
    perp_pd_pt = g.pick_safe_click_on_line(perp_pd, avoid, bounds=BOUNDS)
    d.construct_perp(O, pd_pt)
    d.transform("mark_mirror")
    d.select_objects(D)
    d.transform("reflect")
    d.show_labels()
    d.rename_selected_label("R")
    d.select_objects(perp_pd_pt)
    d.hide_selected()

    # Use our Circumcircle Custom Tool TWICE: on (P, Q, B) and (P, R, A)!
    invoke_tool(d, "Circumcircle", P, Q, B)
    invoke_tool(d, "Circumcircle", P, R, A)

    c_pqb = g.circumcircle(P, Q, B)
    c_pra = g.circumcircle(P, R, A)
    O1, O2 = c_pqb.center, c_pra.center
    l_centers = g.Line(O1, O2)
    s_pts = g.circle_circle_intersect(c_pqb, c_pra)
    S = s_pts[0] if g.dist(s_pts[0], P) > g.dist(s_pts[1], P) else s_pts[1]
    avoid2 = avoid + [O1, O2, S]
    centers_pt = g.pick_safe_click_on_line(l_centers, avoid2, bounds=BOUNDS)

    # S = reflection of P across line of centers O1 O2 -> 100% branch-swap-free!
    d.construct_line(O1, O2)
    d.transform("mark_mirror")
    d.select_objects(P)
    d.transform("reflect")
    d.set_color("red")
    d.show_labels()
    d.rename_selected_label("S")
    d.display("trace")

    # Hide helper line of centers O1 O2
    d.select_objects(centers_pt)
    d.hide_selected()

    d.deselect()
    d.pause(0.4)
    vnc.screenshot(HOST_PROJECT_ROOT / "scratch/ch01_rev_ex59_built.png")

    # Sweep P all around the plane -> S paints a 100% UNBROKEN fixed circle through A and B!!
    d.drag_vertex(
        P,
        [(1540, 960), (1260, 1280), (600, 1260), (420, 820), (620, 340), (1340, 340), (1460, 620)],
        step_dur=0.85,
    )
    d.deselect()
    d.pause(0.5)
    vnc.screenshot(HOST_PROJECT_ROOT / "scratch/ch01_rev_ex59_traced.png")
    vnc.stop_recording()
    d.save_as("sketches/ch01/rev_ex59_olympiad_locus.gsp")


def main() -> None:
    which = sys.argv[1:] or ["00", "ex05", "ex06", "ex47", "ex59"]
    host, port, pw = discover_vnc_endpoint()
    vnc = VNCClient(host, port, pw)
    vnc.connect()
    d = GSPDriver(vnc, speed=1.15)
    jobs = {
        "00": build_00_euler_line_showcase,
        "ex05": build_secA_ex05,
        "ex06": build_secB_ex06,
        "ex47": build_rev_ex47,
        "ex59": build_rev_ex59,
    }
    for key in which:
        print(f"=== Running {key} ===")
        jobs[key](d, vnc)
    vnc.close()
    print("ALL REQUESTED CHAPTER 1 CONSTRUCTIONS COMPLETE!")


if __name__ == "__main__":
    main()

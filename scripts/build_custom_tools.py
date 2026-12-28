"""
Build and record the College Geometry Master Custom Tools Library in
The Geometer's Sketchpad 5.11 inside the headless Tart macOS VM.

Outputs:
  - tools/CollegeGeometryTools.gsp
  - videos/00_custom_tools_library.mp4
  - scratch/custom_tools_menu_map.png (calibrated Y coords for all 7 tools)
"""
from __future__ import annotations

import sys
import time
from pathlib import Path
from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).resolve().parent))
import geom as g
from gsp_driver import GSPDriver, HOST_PROJECT_ROOT, discover_vnc_endpoint
from vnc_client import VNCClient

BOUNDS = (140, 150, 1950, 1440)


def main() -> None:
    host, port, pw = discover_vnc_endpoint()
    vnc = VNCClient(host, port, pw)
    vnc.connect()
    d = GSPDriver(vnc, speed=1.15)

    # Start with a brand-new clean GSP instance
    d.restart_fresh_gsp()

    video_path = HOST_PROJECT_ROOT / "videos/00_custom_tools_library.mp4"
    vnc.start_recording(video_path, fps=24, scale_to=(1440, 1080))
    d.pause(0.4)

    # ------------------------------------------------------------------
    # TOOL 1: Perp Bisector (Givens: A, B)
    # ------------------------------------------------------------------
    A, B = (640, 860), (1440, 860)
    d.add_point(A, "A")
    d.add_point(B, "B")
    d.construct_segment(A, B)
    M = g.midpoint(A, B)
    d.construct_midpoint(M)
    d.construct_perp(M, g.lerp(A, B, 0.25))
    d.set_color("sky")
    d.set_line_style("dashed")
    # Hide segment AB
    d.select_objects(g.lerp(A, B, 0.25))
    d.hide_selected()
    d.deselect()
    d.pause(0.25)
    d.create_custom_tool("Perp Bisector")
    vnc.screenshot(HOST_PROJECT_ROOT / "scratch/tool1_perp_bisector.png")
    d.clear_including_hidden()

    # ------------------------------------------------------------------
    # TOOL 2: Circumcircle (Givens: A, B, C)
    # ------------------------------------------------------------------
    A, B, C = (620, 1080), (1460, 1080), (920, 440)
    d.add_point(A, "A")
    d.add_point(B, "B")
    d.add_point(C, "C")
    d.construct_segment(A, B)
    d.construct_segment(B, C)
    M_ab, M_bc = g.midpoint(A, B), g.midpoint(B, C)
    d.construct_midpoint(M_ab)
    d.construct_midpoint(M_bc)
    pb_ab, pb_bc = g.perp_bisector(A, B), g.perp_bisector(B, C)
    d.construct_perp(M_ab, g.lerp(A, B, 0.25))
    d.construct_perp(M_bc, g.lerp(B, C, 0.25))
    O = g.line_line_intersect(pb_ab, pb_bc)
    avoid = [A, B, C, M_ab, M_bc, O]
    pb_ab_pt = g.pick_safe_click_on_line(pb_ab, avoid, bounds=BOUNDS)
    pb_bc_pt = g.pick_safe_click_on_line(pb_bc, avoid, bounds=BOUNDS)
    d.construct_intersection(pb_ab_pt, pb_bc_pt)
    d.construct_circle(O, A)
    d.set_color("blue")
    d.select_objects(g.lerp(A, B, 0.25), g.lerp(B, C, 0.25), M_ab, M_bc, pb_ab_pt, pb_bc_pt)
    d.hide_selected()
    d.deselect()
    d.pause(0.25)
    d.create_custom_tool("Circumcircle")
    vnc.screenshot(HOST_PROJECT_ROOT / "scratch/tool2_circumcircle.png")
    d.clear_including_hidden()

    # ------------------------------------------------------------------
    # TOOL 3: Incircle (Givens: A, B, C)
    # ------------------------------------------------------------------
    A, B, C = (600, 1100), (1480, 1100), (960, 420)
    d.add_point(A, "A")
    d.add_point(B, "B")
    d.add_point(C, "C")
    d.construct_angle_bisector(C, A, B)
    d.construct_angle_bisector(A, B, C)
    bis_a = g.angle_bisector(C, A, B)
    bis_b = g.angle_bisector(A, B, C)
    I = g.line_line_intersect(bis_a, bis_b)
    avoid = [A, B, C, I]
    bis_a_pt = g.pick_safe_click_on_line(bis_a, avoid, bounds=BOUNDS)
    bis_b_pt = g.pick_safe_click_on_line(bis_b, avoid, bounds=BOUNDS)
    d.construct_intersection(bis_a_pt, bis_b_pt)
    d.construct_segment(A, B)
    seg_ab_pt = g.lerp(A, B, 0.20)
    d.construct_perp(I, seg_ab_pt)
    perp_i = g.perp_line(I, g.Line(A, B))
    D = g.foot_of_perp(I, g.Line(A, B))
    avoid2 = [A, B, C, I, D]
    perp_i_pt = g.pick_safe_click_on_line(perp_i, avoid2, bounds=BOUNDS)
    d.construct_intersection(perp_i_pt, seg_ab_pt)
    d.construct_circle(I, D)
    d.set_color("green")
    d.select_objects(bis_a_pt, bis_b_pt, seg_ab_pt, perp_i_pt, D)
    d.hide_selected()
    d.deselect()
    d.pause(0.25)
    d.create_custom_tool("Incircle")
    vnc.screenshot(HOST_PROJECT_ROOT / "scratch/tool3_incircle.png")
    d.clear_including_hidden()

    # ------------------------------------------------------------------
    # TOOL 4: Orthocenter (Givens: A, B, C)
    # ------------------------------------------------------------------
    A, B, C = (620, 1100), (1460, 1100), (940, 420)
    d.add_point(A, "A")
    d.add_point(B, "B")
    d.add_point(C, "C")
    d.construct_line(B, C)
    d.construct_line(C, A)
    d.construct_line(A, B)
    l_bc, l_ca, l_ab = g.Line(B, C), g.Line(C, A), g.Line(A, B)
    alt_a = g.perp_line(A, l_bc)
    alt_b = g.perp_line(B, l_ca)
    alt_c = g.perp_line(C, l_ab)
    H = g.orthocenter(A, B, C)
    Ha = g.foot_of_perp(A, l_bc)
    Hb = g.foot_of_perp(B, l_ca)
    Hc = g.foot_of_perp(C, l_ab)
    avoid = [A, B, C, H, Ha, Hb, Hc]

    bc_pt = g.pick_safe_click_on_line(l_bc, avoid, bounds=BOUNDS)
    ca_pt = g.pick_safe_click_on_line(l_ca, avoid, bounds=BOUNDS)
    ab_pt = g.pick_safe_click_on_line(l_ab, avoid, bounds=BOUNDS)
    d.construct_perp(A, bc_pt)
    d.construct_perp(B, ca_pt)
    d.construct_perp(C, ab_pt)

    alt_a_pt = g.pick_safe_click_on_line(alt_a, avoid, bounds=BOUNDS)
    alt_b_pt = g.pick_safe_click_on_line(alt_b, avoid, bounds=BOUNDS)
    alt_c_pt = g.pick_safe_click_on_line(alt_c, avoid, bounds=BOUNDS)
    d.construct_intersection(alt_a_pt, alt_b_pt)
    d.construct_intersection(alt_a_pt, bc_pt)
    d.construct_intersection(alt_b_pt, ca_pt)
    d.construct_intersection(alt_c_pt, ab_pt)

    d.select_objects(bc_pt, ca_pt, ab_pt, alt_a_pt, alt_b_pt, alt_c_pt)
    d.hide_selected()
    d.deselect()
    d.pause(0.25)
    d.create_custom_tool("Orthocenter")
    vnc.screenshot(HOST_PROJECT_ROOT / "scratch/tool4_orthocenter.png")
    d.clear_including_hidden()

    # ------------------------------------------------------------------
    # TOOL 5: Nine-Point Circle (Givens: A, B, C)
    # ------------------------------------------------------------------
    A, B, C = (600, 1120), (1480, 1120), (920, 400)
    d.add_point(A, "A")
    d.add_point(B, "B")
    d.add_point(C, "C")
    d.construct_segment(B, C)
    d.construct_segment(C, A)
    d.construct_segment(A, B)
    Ma, Mb, Mc = g.midpoint(B, C), g.midpoint(C, A), g.midpoint(A, B)
    d.construct_midpoint(Ma)
    d.construct_midpoint(Mb)
    d.construct_midpoint(Mc)
    d.construct_segment(Ma, Mb)
    d.construct_segment(Mb, Mc)
    K1, K2 = g.midpoint(Ma, Mb), g.midpoint(Mb, Mc)
    d.construct_midpoint(K1)
    d.construct_midpoint(K2)
    pb1, pb2 = g.perp_bisector(Ma, Mb), g.perp_bisector(Mb, Mc)
    d.construct_perp(K1, g.lerp(Ma, Mb, 0.25))
    d.construct_perp(K2, g.lerp(Mb, Mc, 0.25))
    N = g.line_line_intersect(pb1, pb2)
    avoid = [A, B, C, Ma, Mb, Mc, K1, K2, N]
    pb1_pt = g.pick_safe_click_on_line(pb1, avoid, bounds=BOUNDS)
    pb2_pt = g.pick_safe_click_on_line(pb2, avoid, bounds=BOUNDS)
    d.construct_intersection(pb1_pt, pb2_pt)
    d.construct_circle(N, Ma)
    d.set_color("purple")
    d.select_objects(
        g.lerp(B, C, 0.25), g.lerp(C, A, 0.25), g.lerp(A, B, 0.25),
        Ma, Mb, Mc,
        g.lerp(Ma, Mb, 0.25), g.lerp(Mb, Mc, 0.25),
        K1, K2, pb1_pt, pb2_pt,
    )
    d.hide_selected()
    d.deselect()
    d.pause(0.25)
    d.create_custom_tool("Nine-Point Circle")
    vnc.screenshot(HOST_PROJECT_ROOT / "scratch/tool5_ninepoint.png")
    d.clear_including_hidden()

    # ------------------------------------------------------------------
    # TOOL 6: Tangents (Pt to Circle) (Givens: O, A, P)
    # ------------------------------------------------------------------
    O, A, P = (740, 780), (960, 780), (1460, 780)
    d.add_point(O, "O")
    d.add_point(A, "A")
    d.add_point(P, "P")
    c_main = g.Circle(O, g.dist(O, A))
    d.construct_circle(O, A)
    d.construct_segment(O, P)
    M = g.midpoint(O, P)
    d.construct_midpoint(M)
    c_thales = g.Circle(M, g.dist(M, P))
    d.construct_circle(M, P)
    T1, T2 = g.tangent_points_from_point(P, c_main)
    avoid = [O, A, P, M, T1, T2]
    c_main_pt = g.pick_safe_click_on_circle(c_main, avoid, bounds=BOUNDS)
    c_thales_pt = g.pick_safe_click_on_circle(c_thales, avoid, bounds=BOUNDS)
    # Intersection of two circles creates BOTH T1 and T2 in GSP
    d.construct_intersection(c_main_pt, c_thales_pt)
    d.construct_line(P, T1)
    d.set_color("red")
    d.construct_line(P, T2)
    d.set_color("red")
    # Hide circle (O, A), segment OP, midpoint M, Thales circle (M, P)
    d.select_objects(c_main_pt, g.lerp(O, P, 0.72), M, c_thales_pt)
    d.hide_selected()
    d.deselect()
    d.pause(0.25)
    d.create_custom_tool("Tangents (Pt to Circle)")
    vnc.screenshot(HOST_PROJECT_ROOT / "scratch/tool6_tangents.png")
    d.clear_including_hidden()

    # ------------------------------------------------------------------
    # TOOL 7: Inverse Point (Givens: O, A, P — external point P w.r.t. (O, A))
    # ------------------------------------------------------------------
    O, A, P = (740, 780), (960, 780), (1460, 780)
    d.add_point(O, "O")
    d.add_point(A, "A")
    d.add_point(P, "P")
    c_main = g.Circle(O, g.dist(O, A))
    d.construct_circle(O, A)
    d.construct_segment(O, P)
    M = g.midpoint(O, P)
    d.construct_midpoint(M)
    c_thales = g.Circle(M, g.dist(M, P))
    d.construct_circle(M, P)
    T1, T2 = g.tangent_points_from_point(P, c_main)
    P_inv = g.invert_point(P, c_main)
    avoid = [O, A, P, M, T1, T2, P_inv]
    c_main_pt = g.pick_safe_click_on_circle(c_main, avoid, bounds=BOUNDS)
    c_thales_pt = g.pick_safe_click_on_circle(c_thales, avoid, bounds=BOUNDS)
    d.construct_intersection(c_main_pt, c_thales_pt)
    d.construct_line(T1, T2)
    polar = g.Line(T1, T2)
    polar_pt = g.pick_safe_click_on_line(polar, avoid, bounds=BOUNDS)
    seg_op_pt = g.lerp(O, P, 0.75)
    d.construct_intersection(polar_pt, seg_op_pt)
    d.set_color("magenta")
    d.select_objects(c_main_pt, seg_op_pt, M, c_thales_pt, T1, T2, polar_pt)
    d.hide_selected()
    d.deselect()
    d.pause(0.25)
    d.create_custom_tool("Inverse Point")
    vnc.screenshot(HOST_PROJECT_ROOT / "scratch/tool7_inverse.png")
    d.clear_including_hidden()

    # Showcase all 7 Custom Tools in the popup menu!
    vnc.move(44, 838, duration=0.2)
    vnc._send_pointer(44, 838, 1)
    time.sleep(0.9)
    # Save calibrated grid overlay of the Custom Tools popup so we know exact Y of every tool!
    frame = vnc.get_frame()
    im = Image.fromarray(frame)
    draw = ImageDraw.Draw(im)
    for gy in range(700, 1480, 40):
        draw.line([(0, gy), (650, gy)], fill=(255, 0, 0), width=1)
        draw.text((8, gy + 2), str(gy), fill=(255, 0, 0))
    im.crop((0, 700, 650, 1480)).save(HOST_PROJECT_ROOT / "scratch/custom_tools_menu_map.png")
    time.sleep(0.6)
    vnc._send_pointer(44, 838, 0)
    time.sleep(0.3)

    vnc.stop_recording()

    # Save master Custom Tools library template!
    out_gsp = d.save_as("tools/CollegeGeometryTools.gsp")
    print("Master Tools GSP:", out_gsp, out_gsp.exists(), out_gsp.stat().st_size if out_gsp.exists() else 0)
    vnc.close()
    print("ALL 7 CUSTOM TOOLS BUILT!")


if __name__ == "__main__":
    main()

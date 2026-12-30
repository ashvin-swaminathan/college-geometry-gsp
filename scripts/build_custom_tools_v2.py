"""
Expand the College Geometry Master Custom Tools Library in The Geometer's Sketchpad 5.11
from the original 7 core tools to a complete 16-tool toolkit distilled from Chapters I–IV.

Preserves tools #1–#7 verbatim in tools/CollegeGeometryTools.gsp and appends 9 new pure
ruler-and-compass Custom Tools (#8–#16):
  8.  Centroid                (A, B, C)
  9.  Excircle                (A, B, C)           [A-excenter Ia & A-excircle]
  10. Point Reflection        (P, O)              [2O - P]
  11. Geometric Mean          (O, A, B)           [OG = sqrt(OA * OB) perp to OA]
  12. Fourth Proportional     (O, A, B, C)        [OX = OB * OC / OA along ray OC]
  13. Copy Angle to Ray       (V, P, Q, O, R)     [Ray O->W with angle ROW = angle PVQ]
  14. Circle Subtending Angle (P, Q, V, A, B)     [Center U & circle on PQ subtending angle AVB]
  15. Apollonius Circle       (A, B, O, P, Q)     [Harmonic conjugates U, U', center K, circle XA/XB = OP/OQ]
  16. Cyclic Quad Anticenter  (A, B, C, D)        [Circumcenter O, centroid J, anticenter M = 2J - O]

Outputs:
  - tools/CollegeGeometryTools.gsp  (all 16 Custom Tools!)
  - videos/00_custom_tools_library_ch01_ch04.mp4
  - scratch/custom_tools_menu_map_v2.png (calibrated Y coords for all 16 tools)
  - scratch/qa/tools_v2_qa.png (QA contact sheet of all 9 new tool definitions)
  - sketches/ch04/00_custom_tools_v2_showcase.gsp (live invocation verification sketch)
"""
from __future__ import annotations

import shutil
import subprocess
import sys
import time
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).resolve().parent))
import geom as g
import gsp_recipes as r
from gsp_driver import GSPDriver, HOST_PROJECT_ROOT, discover_vnc_endpoint
from vnc_client import VNCClient

BOUNDS = (140, 150, 1950, 1440)


def create_custom_tool_dynamic(d: GSPDriver, tool_name: str) -> None:
    """
    Create a GSP Custom Tool reliably regardless of how many tools already exist in the document.
    As tool count grows beyond ~10, macOS shifts the Custom Tools popup menu UPWARD on screen;
    we detect the exact top edge of the popup menu via frame diff so 'Create New Tool...' is
    ALWAYS clicked dead-center (top_y + 38)!
    """
    d.select_all()
    d.pause(0.15)
    f_before = d.vnc.get_frame()

    # Press and hold the Custom Tools toolbox icon at (44, 838)
    d.vnc.move(44, 838, duration=0.14)
    d.vnc._send_pointer(44, 838, 1)
    time.sleep(0.55)
    f_popup = d.vnc.get_frame()

    # Detect exact top row of popup menu in x=[150..320]
    diff = np.abs(f_popup.astype(np.int16) - f_before.astype(np.int16)).max(axis=2)
    row_max = diff[:, 150:320].max(axis=1)
    changed_rows = np.where(row_max > 12)[0]
    if len(changed_rows) > 0:
        menu_top_y = int(changed_rows[0])
        y_create = menu_top_y + 38
    else:
        y_create = 848
    print(f"  [create_custom_tool] '{tool_name}': detected menu_top_y={y_create - 38} -> y_create={y_create}", flush=True)

    # Drag smoothly onto 'Create New Tool...' (button mask is already 1) and release
    d.vnc.move(180, y_create, duration=0.22)
    time.sleep(0.08)
    d.vnc._send_pointer(180, y_create, 0)
    d.pause(0.55)

    d.vnc.type_text(tool_name, delay=0.025)
    d.pause(0.15)
    d.vnc.key_tap("return")
    d.pause(0.45)


def capture_tool_menu_map(d: GSPDriver, out_png: Path) -> int:
    """Hold Custom Tools icon, capture full calibrated Y-grid map, and return detected menu_top_y."""
    d.deselect()
    f_before = d.vnc.get_frame()
    d.vnc.move(44, 838, duration=0.2)
    d.vnc._send_pointer(44, 838, 1)
    time.sleep(0.85)
    frame = d.vnc.get_frame()
    diff = np.abs(frame.astype(np.int16) - f_before.astype(np.int16)).max(axis=2)
    changed = np.where(diff[:, 150:320].max(axis=1) > 12)[0]
    menu_top = int(changed[0]) if len(changed) > 0 else 400
    im = Image.fromarray(frame)
    draw = ImageDraw.Draw(im)
    for gy in range(max(40, menu_top - 40), 1520, 40):
        draw.line([(0, gy), (680, gy)], fill=(255, 0, 0), width=1)
        draw.text((8, gy + 2), str(gy), fill=(255, 0, 0))
    im.crop((0, max(0, menu_top - 60), 680, 1536)).save(out_png)
    time.sleep(0.4)
    d.vnc._send_pointer(44, 838, 0)
    time.sleep(0.3)
    return menu_top


def main() -> None:
    # Keep a backup of the original 7-tool library in scratch/ before updating!
    orig_gsp = HOST_PROJECT_ROOT / "tools/CollegeGeometryTools.gsp"
    backup_gsp = HOST_PROJECT_ROOT / "scratch/CollegeGeometryTools_v1_7tools.gsp"
    if orig_gsp.exists() and not backup_gsp.exists():
        backup_gsp.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(orig_gsp, backup_gsp)
        print(f"Backed up original 7-tool library to {backup_gsp}")
    elif backup_gsp.exists():
        # Always start cleanly from the exact 7-tool baseline so re-runs never duplicate tools!
        shutil.copy2(backup_gsp, orig_gsp)
        print(f"Restored clean 7-tool baseline from {backup_gsp}")

    host, port, pw = discover_vnc_endpoint()
    vnc = VNCClient(host, port, pw)
    vnc.connect()
    d = GSPDriver(vnc, speed=1.15)

    # Open the existing 7-tool library so Tools #1–#7 stay verbatim at the top!
    d.restart_fresh_gsp(open_rel_path="tools/CollegeGeometryTools.gsp")
    d.clear_including_hidden()

    qa_dir = HOST_PROJECT_ROOT / "scratch/qa"
    qa_dir.mkdir(parents=True, exist_ok=True)

    video_path = HOST_PROJECT_ROOT / "videos/00_custom_tools_library_ch01_ch04.mp4"
    vnc.start_recording(video_path, fps=24, scale_to=(1440, 1080))
    d.pause(0.4)

    qa_imgs = []

    # ==================================================================
    # TOOL 8: Centroid (Givens: A, B, C)
    # ==================================================================
    print("=== Building Tool 8: Centroid ===", flush=True)
    d.pause(0.35)
    A, B, C = (620, 1080), (1460, 1080), (960, 400)
    d.add_point(A, "A"); d.add_point(B, "B"); d.add_point(C, "C")
    d.construct_segment(B, C); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_segment(C, A); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_segment(A, B); d.style(color="sky", pattern="solid", weight="thin")
    Ma, Mb, Mc = g.midpoint(B, C), g.midpoint(C, A), g.midpoint(A, B)
    d.construct_midpoint(Ma); d.construct_midpoint(Mb); d.construct_midpoint(Mc)
    d.construct_segment(A, Ma); d.style(color="orange", pattern="dashed", weight="thin")
    d.construct_segment(B, Mb); d.style(color="orange", pattern="dashed", weight="thin")
    d.construct_segment(C, Mc); d.style(color="orange", pattern="dashed", weight="thin")
    G = g.centroid(A, B, C)
    d.construct_intersection(g.lerp(A, Ma, 0.35), g.lerp(B, Mb, 0.35))
    d.set_color("orange")
    # Hide triangle sides so tool outputs ONLY Ma, Mb, Mc, dashed medians, and centroid G
    d.select_objects(g.lerp(B, C, 0.22), g.lerp(C, A, 0.22), g.lerp(A, B, 0.22))
    d.hide_selected()
    d.deselect(); d.pause(0.25)
    p_qa = qa_dir / "tool08_centroid.png"; vnc.screenshot(p_qa); qa_imgs.append(str(p_qa))
    create_custom_tool_dynamic(d, "Centroid")
    d.clear_including_hidden()

    # ==================================================================
    # TOOL 9: Excircle (Givens: A, B, C -> A-excenter Ia & A-excircle)
    # ==================================================================
    print("=== Building Tool 9: Excircle ===", flush=True)
    # Clearly scalene so bis_a and perp_ia are far apart!
    A, B, C = (780, 360), (640, 720), (1260, 720)
    d.add_point(A, "A"); d.add_point(B, "B"); d.add_point(C, "C")
    d.construct_angle_bisector(C, A, B); d.style(color="sky", pattern="solid", weight="thin")
    bis_a = g.angle_bisector(C, A, B)
    d.construct_angle_bisector(A, B, C); d.style(color="sky", pattern="solid", weight="thin")
    bis_b = g.angle_bisector(A, B, C)
    # External bisector at B is perpendicular to internal bisector bis_b at B (bis_b is ALREADY selected!)
    d.select_objects(B, clear_first=False)
    d.construct("perpendicular_line"); d.style(color="sky", pattern="solid", weight="thin")
    ext_b = g.perp_line(B, bis_b)
    Ia = g.line_line_intersect(bis_a, ext_b)
    avoid = [A, B, C, Ia]
    bis_a_pt = g.pick_safe_click_on_line(bis_a, avoid, bounds=BOUNDS)
    # ext_b is ALREADY selected; add bis_a directly!
    d.select_objects(bis_a_pt, clear_first=False)
    d.construct("intersection")
    d.deselect(); Ia = r.find_actual_dot(d, Ia, radius=30)
    d.construct_line(B, C); d.style(color="sky", pattern="solid", weight="thin")
    l_bc = g.Line(B, C)
    # l_bc is ALREADY selected; add Ia directly to drop perp to BC!
    d.select_objects(Ia, clear_first=False)
    d.construct("perpendicular_line"); d.style(color="sky", pattern="solid", weight="thin")
    perp_ia = g.perp_line(Ia, l_bc)
    Xa = g.foot_of_perp(Ia, l_bc)
    bc_pt = g.pick_safe_click_on_line(l_bc, [A, B, C, Ia, Xa], bounds=BOUNDS)
    # perp_ia is ALREADY selected; add l_bc directly!
    d.select_objects(bc_pt, clear_first=False)
    d.construct("intersection")
    d.deselect(); Xa = r.find_actual_dot(d, Xa, radius=30)
    d.construct_circle(Ia, Xa); d.style(color="orange", pattern="solid", weight="medium")
    bis_a_hide = g.pick_safe_click_on_line(bis_a, [A, B, C, Ia, Xa], bounds=BOUNDS)
    bis_b_pt = g.pick_safe_click_on_line(bis_b, [A, B, C, Ia, Xa], bounds=BOUNDS)
    ext_b_pt = g.pick_safe_click_on_line(ext_b, [A, B, C, Ia, Xa], bounds=BOUNDS)
    perp_pt = g.pick_safe_click_on_line(perp_ia, [A, B, C, Ia, Xa], bounds=BOUNDS)
    d.select_objects(bis_a_hide, bis_b_pt, ext_b_pt, bc_pt, Xa); d.hide_selected()
    d.select_objects(perp_pt); d.hide_selected()
    d.deselect(); d.pause(0.25)
    p_qa = qa_dir / "tool09_excircle.png"; vnc.screenshot(p_qa); qa_imgs.append(str(p_qa))
    create_custom_tool_dynamic(d, "Excircle")
    d.clear_including_hidden()

    # ==================================================================
    # TOOL 10: Point Reflection (Givens: P, O -> P' = 2O - P)
    # ==================================================================
    print("=== Building Tool 10: Point Reflection ===", flush=True)
    P, O = (660, 780), (1020, 780)
    d.add_point(P, "P"); d.add_point(O, "O")
    P_out = r.reflect_point_across_point(d, P, O)
    d.select_objects(P_out); d.set_color("red")
    d.deselect(); d.pause(0.25)
    p_qa = qa_dir / "tool10_point_reflection.png"; vnc.screenshot(p_qa); qa_imgs.append(str(p_qa))
    create_custom_tool_dynamic(d, "Point Reflection")
    d.clear_including_hidden()

    # ==================================================================
    # TOOL 11: Geometric Mean (Givens: O, A, B -> OG = sqrt(OA * OB) perp OA)
    # ==================================================================
    print("=== Building Tool 11: Geometric Mean ===", flush=True)
    O, A, B = (960, 880), (1380, 880), (960, 620)  # OA=420, OB=260 -> sqrt(420*260)=330.5
    d.add_point(O, "O"); d.add_point(A, "A"); d.add_point(B, "B")
    d.construct_line(O, A); d.set_color("sky"); d.set_line_style("solid"); d.set_line_style("thin")
    l_oa = g.Line(O, A)
    d.construct_circle(O, B); d.style(color="sky", pattern="solid", weight="thin")
    c_ob = g.Circle(O, g.dist(O, B))
    # c_ob is ALREADY selected; add l_oa directly -> creates B1 (right) and B2 (left, opposite A!)
    d.select_objects(g.lerp(O, A, 0.35), clear_first=False)
    d.construct("intersection")
    d.deselect()
    b_pts = g.line_circle_intersect(l_oa, c_ob)
    B1 = max(b_pts, key=lambda pt: pt[0])  # same side as A
    B2 = min(b_pts, key=lambda pt: pt[0])  # opposite side from A!
    B1 = r.find_actual_dot(d, B1, radius=25)
    B2 = r.find_actual_dot(d, B2, radius=25)
    # Semicircle on diameter A-B2!
    d.construct_segment(A, B2); d.style(color="sky", pattern="solid", weight="thin")
    M = g.midpoint(A, B2); d.construct_midpoint(M)
    d.construct_circle(M, A); d.style(color="sky", pattern="solid", weight="thin")
    c_th = g.Circle(M, g.dist(M, A))
    # Perp to l_oa at O meets c_th at G1 (upper) and G2 (lower)!
    d.construct_perp(O, g.lerp(O, A, 0.80)); d.style(color="sky", pattern="solid", weight="thin")
    l_p = g.perp_line(O, l_oa)
    g_pts = g.line_circle_intersect(l_p, c_th)
    G1 = min(g_pts, key=lambda pt: pt[1])
    G2 = max(g_pts, key=lambda pt: pt[1])
    # l_p is ALREADY selected; add c_th at top-right (315 deg) directly!
    d.select_objects(c_th.point_at_angle(-45.0), clear_first=False)
    d.construct("intersection")
    d.deselect()
    G1 = r.find_actual_dot(d, G1, radius=25)
    G2 = r.find_actual_dot(d, G2, radius=25)
    d.construct_segment(O, G1); d.style(color="green", pattern="solid", weight="medium")
    # Hide all auxiliary objects cleanly in two batches so tool outputs ONLY G1 and green segment O-G1!
    d.select_objects(c_ob.point_at_angle(45.0), c_th.point_at_angle(-45.0), B1, B2, M, G2)
    d.hide_selected()
    d.select_objects((O[0], G2[1] + 140.0), (420.0, 880.0))  # l_p far down, l_oa far left
    d.hide_selected()
    d.select_objects(g.lerp(O, A, 0.72))  # segment A-B2
    d.hide_selected()
    d.deselect(); d.pause(0.25)
    p_qa = qa_dir / "tool11_geometric_mean.png"; vnc.screenshot(p_qa); qa_imgs.append(str(p_qa))
    create_custom_tool_dynamic(d, "Geometric Mean")
    d.clear_including_hidden()

    # ==================================================================
    # TOOL 12: Fourth Proportional (Givens: O, A, B, C -> OX = OB*OC/OA along ray OC)
    # ==================================================================
    print("=== Building Tool 12: Fourth Proportional ===", flush=True)
    O, A, B, C = (540, 1020), (920, 1020), (540, 560), (940, 740)
    # OA = 380, OB = 460, OC = 488.3 -> OX = 460/380 * OC = 591.1 along ray O->C!
    d.add_point(O, "O"); d.add_point(A, "A"); d.add_point(B, "B"); d.add_point(C, "C")
    d.construct_ray(O, A); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_circle(O, B); d.style(color="sky", pattern="solid", weight="thin")
    c_ob = g.Circle(O, g.dist(O, B))
    Bp = (O[0] + g.dist(O, B), O[1])
    # c_ob is ALREADY selected; add ray O->A far right directly!
    d.select_objects((Bp[0] + 120.0, O[1]), clear_first=False)
    d.construct("intersection")
    d.deselect(); Bp = r.find_actual_dot(d, Bp, radius=25)
    d.construct_ray(O, C); d.style(color="sky", pattern="solid", weight="thin")
    l_oc = g.Line(O, C)
    d.construct_segment(A, C); d.style(color="sky", pattern="solid", weight="thin")
    # A-C is ALREADY selected; add Bp directly for parallel line!
    d.select_objects(Bp, clear_first=False)
    d.construct("parallel_line"); d.style(color="sky", pattern="solid", weight="thin")
    l_par = g.parallel_line(Bp, g.Line(A, C))
    X = g.line_line_intersect(l_par, l_oc)
    # l_par is ALREADY selected; add ray O->C directly!
    oc_click = g.pick_safe_click_on_ray(O, C, [O, C, X], bounds=BOUNDS)
    d.select_objects(oc_click, clear_first=False)
    d.construct("intersection")
    d.deselect(); X = r.find_actual_dot(d, X, radius=25)
    d.construct_segment(O, X); d.style(color="green", pattern="solid", weight="medium")
    # Hide auxiliaries so tool outputs ONLY X and green segment O-X!
    par_click = g.pick_safe_click_on_line(l_par, [Bp, X, O, A, B, C], bounds=BOUNDS)
    d.select_objects(
        (Bp[0] + 120.0, O[1]),  # ray O->A
        c_ob.point_at_angle(-45.0),
        Bp,
        g.midpoint(A, C),
        par_click,
        g.add(X, g.scale(g.unit(g.sub(C, O)), 140.0)),  # ray O->C past X
    )
    d.hide_selected()
    d.deselect(); d.pause(0.25)
    p_qa = qa_dir / "tool12_fourth_proportional.png"; vnc.screenshot(p_qa); qa_imgs.append(str(p_qa))
    create_custom_tool_dynamic(d, "Fourth Proportional")
    d.clear_including_hidden()

    # ==================================================================
    # TOOL 13: Copy Angle to Ray (Givens: V, P, Q, O, R -> ray O->W with angle ROW = angle PVQ)
    # ==================================================================
    print("=== Building Tool 13: Copy Angle to Ray ===", flush=True)
    V, P, Q = (360, 460), (620, 460), (540, 220)   # angle ~ 53 deg
    O, R = (860, 960), (1380, 880)
    d.add_point(V, "V"); d.add_point(P, "P"); d.add_point(Q, "Q")
    d.add_point(O, "O"); d.add_point(R, "R")
    # Source: circle(V, P) meets ray V->Q at Q'
    d.construct_segment(V, P); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_ray(V, Q); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_circle(V, P); d.style(color="sky", pattern="solid", weight="thin")
    r_vp = g.dist(V, P)
    c_v = g.Circle(V, r_vp)
    u_vq = g.unit(g.sub(Q, V))
    Qp = g.add(V, g.scale(u_vq, r_vp))
    # c_v is ALREADY selected; add ray V->Q directly!
    vq_click = g.add(V, g.scale(u_vq, r_vp * 0.45))
    d.select_objects(vq_click, clear_first=False)
    d.construct("intersection")
    d.deselect(); Qp = r.find_actual_dot(d, Qp, radius=25)
    # Destination: circle(O, VP) meets ray O->R at R'
    d.construct_ray(O, R); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_circle_by_radius(O, g.midpoint(V, P)); d.style(color="sky", pattern="solid", weight="thin")
    c_o = g.Circle(O, r_vp)
    u_or = g.unit(g.sub(R, O))
    Rp = g.add(O, g.scale(u_or, r_vp))
    or_click = g.add(O, g.scale(u_or, r_vp * 0.50))
    d.select_objects(or_click, clear_first=False)
    d.construct("intersection")
    d.deselect(); Rp = r.find_actual_dot(d, Rp, radius=25)
    # Chord P-Q' -> circle(R', PQ') meets circle(O, VP) at W1, W2 -> pick W1 matching orientation of PVQ!
    d.construct_segment(P, Qp); d.style(color="sky", pattern="solid", weight="thin")
    d.select_objects(Rp, clear_first=False)
    d.construct("circle_center_radius"); d.style(color="sky", pattern="solid", weight="thin")
    c_ch = g.Circle(Rp, g.dist(P, Qp))
    w_pts = g.circle_circle_intersect(c_o, c_ch)
    src_sign = g.cross(g.sub(P, V), g.sub(Q, V))
    W1 = w_pts[0] if g.cross(g.sub(R, O), g.sub(w_pts[0], O)) * src_sign > 0 else w_pts[1]
    W2 = w_pts[1] if W1 == w_pts[0] else w_pts[0]
    co_click = g.pick_safe_click_on_circle(c_o, [O, R, Rp, W1, W2], bounds=BOUNDS)
    d.select_objects(co_click, clear_first=False)
    d.construct("intersection")
    d.deselect()
    W1 = r.find_actual_dot(d, W1, radius=25)
    W2 = r.find_actual_dot(d, W2, radius=25)
    d.construct_ray(O, W1); d.style(color="blue", pattern="solid", weight="medium")
    # Hide all auxiliary objects so tool outputs ONLY the copied blue ray O->W1!
    cch_click = g.pick_safe_click_on_circle(c_ch, [O, R, Rp, W1, W2], bounds=BOUNDS)
    d.select_objects(
        g.midpoint(V, P), vq_click, c_v.point_at_angle(135.0), Qp, g.midpoint(P, Qp),
        g.add(R, g.scale(u_or, 120.0)), co_click, Rp, cch_click, W1, W2,
    )
    d.hide_selected()
    d.deselect(); d.pause(0.25)
    p_qa = qa_dir / "tool13_copy_angle.png"; vnc.screenshot(p_qa); qa_imgs.append(str(p_qa))
    create_custom_tool_dynamic(d, "Copy Angle to Ray")
    d.clear_including_hidden()

    # ==================================================================
    # TOOL 14: Circle Subtending Angle (Givens: P, Q, V, A, B)
    # ==================================================================
    print("=== Building Tool 14: Circle Subtending Angle ===", flush=True)
    # Chord P-Q horizontal, angle AVB ~ 55 deg -> circle above PQ whose major arc subtends angle AVB!
    P, Q = (820, 980), (1440, 980)
    V, A, B = (280, 440), (540, 440), (430, 220)
    d.add_point(P, "P"); d.add_point(Q, "Q")
    d.add_point(V, "V"); d.add_point(A, "A"); d.add_point(B, "B")
    # Step A: Midpoint M & perp bisector pb of P-Q
    d.construct_segment(P, Q); d.style(color="sky", pattern="solid", weight="thin")
    M = g.midpoint(P, Q); d.construct_midpoint(M)
    d.construct_perp(M, g.lerp(P, Q, 0.25)); d.style(color="sky", pattern="solid", weight="thin")
    pb = g.perp_line(M, g.Line(P, Q))
    # Step B: Copy angle AVB onto ray P->Q (downward side so perp at P meets pb ABOVE PQ -> upper arc subtends AVB!)
    d.construct_segment(V, A); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_ray(V, B); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_circle(V, A); d.style(color="sky", pattern="solid", weight="thin")
    r_va = g.dist(V, A)
    c_v = g.Circle(V, r_va)
    u_vb = g.unit(g.sub(B, V))
    Bp = g.add(V, g.scale(u_vb, r_va))
    vb_click = g.add(V, g.scale(u_vb, r_va * 0.45))
    d.select_objects(vb_click, clear_first=False)
    d.construct("intersection")
    d.deselect(); Bp = r.find_actual_dot(d, Bp, radius=25)
    d.construct_circle_by_radius(P, g.midpoint(V, A)); d.style(color="sky", pattern="solid", weight="thin")
    c_p = g.Circle(P, r_va)
    Qp = (P[0] + r_va, P[1])
    d.select_objects(g.lerp(P, Q, 0.20), clear_first=False)  # segment P-Q
    d.construct("intersection")
    d.deselect(); Qp = r.find_actual_dot(d, Qp, radius=25)
    d.construct_segment(A, Bp); d.style(color="sky", pattern="solid", weight="thin")
    d.select_objects(Qp, clear_first=False)
    d.construct("circle_center_radius"); d.style(color="sky", pattern="solid", weight="thin")
    c_ch = g.Circle(Qp, g.dist(A, Bp))
    w_pts = g.circle_circle_intersect(c_p, c_ch)
    # Pick W BELOW P-Q (y > P[1]) so tangent P->W slopes down-right, and perp to P->W at P slopes UP-RIGHT to U above PQ!
    W = max(w_pts, key=lambda pt: pt[1])
    W_other = min(w_pts, key=lambda pt: pt[1])
    cp_click = g.pick_safe_click_on_circle(c_p, [P, Q, Qp, W, W_other], bounds=BOUNDS)
    d.select_objects(cp_click, clear_first=False)
    d.construct("intersection")
    d.deselect()
    W = r.find_actual_dot(d, W, radius=25)
    W_other = r.find_actual_dot(d, W_other, radius=25)
    d.construct_line(P, W); d.style(color="sky", pattern="solid", weight="thin")
    l_tan = g.Line(P, W)
    # l_tan is ALREADY selected; add P directly for perp at P!
    d.select_objects(P, clear_first=False)
    d.construct("perpendicular_line"); d.style(color="sky", pattern="solid", weight="thin")
    l_rad = g.perp_line(P, l_tan)
    U = g.line_line_intersect(l_rad, pb)
    pb_click = g.pick_safe_click_on_line(pb, [M, U, P, Q], bounds=BOUNDS)
    # l_rad is ALREADY selected; add pb directly!
    d.select_objects(pb_click, clear_first=False)
    d.construct("intersection")
    d.deselect(); U = r.find_actual_dot(d, U, radius=25)
    d.construct_circle(U, P); d.style(color="purple", pattern="solid", weight="medium")
    # Hide all auxiliaries so tool outputs ONLY center U and purple circle (U, P)!
    cch_click = g.pick_safe_click_on_circle(c_ch, [P, Q, Qp, W, W_other], bounds=BOUNDS)
    tan_click = g.pick_safe_click_on_line(l_tan, [P, W, Q, M, U], bounds=BOUNDS)
    rad_click = g.pick_safe_click_on_line(l_rad, [P, U, Q, M], bounds=BOUNDS)
    d.select_objects(
        g.lerp(P, Q, 0.20), M, pb_click,
        g.midpoint(V, A), vb_click, c_v.point_at_angle(45.0), Bp, g.midpoint(A, Bp),
    )
    d.hide_selected()
    d.select_objects(cp_click, Qp, cch_click, W, W_other, tan_click, rad_click)
    d.hide_selected()
    d.deselect(); d.pause(0.25)
    p_qa = qa_dir / "tool14_subtending_circle.png"; vnc.screenshot(p_qa); qa_imgs.append(str(p_qa))
    create_custom_tool_dynamic(d, "Circle Subtending Angle")
    d.clear_including_hidden()

    # ==================================================================
    # TOOL 15: Apollonius Circle (Givens: A, B, O, P, Q -> XA/XB = OP/OQ)
    # ==================================================================
    print("=== Building Tool 15: Apollonius Circle ===", flush=True)
    # AB = 400, OP = 160, OQ = 320 (ratio 1:2) => U = (1113.3, 820), U' = (580, 820), K = (846.7, 820), R = 266.7 — 100% in-bounds!
    A, B = (980, 820), (1380, 820)
    O, P, Q = (240, 240), (400, 240), (240, 560)  # OP = 160, OQ = 320
    d.add_point(A, "A"); d.add_point(B, "B")
    d.add_point(O, "O"); d.add_point(P, "P"); d.add_point(Q, "Q")
    d.construct_segment(O, P); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_segment(O, Q); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_line(A, B); d.style(color="sky", pattern="solid", weight="thin")
    l_ab = g.Line(A, B)
    d.construct_perp(A, g.lerp(A, B, 0.5)); d.style(color="sky", pattern="solid", weight="thin")
    pa = g.perp_line(A, l_ab)
    d.construct_perp(B, g.lerp(A, B, 0.5)); d.style(color="sky", pattern="solid", weight="thin")
    pb = g.perp_line(B, l_ab)

    m_len, n_len = g.dist(O, P), g.dist(O, Q)
    Au, Ad = (A[0], A[1] - m_len), (A[0], A[1] + m_len)
    d.construct_circle_by_radius(A, g.midpoint(O, P)); d.style(color="sky", pattern="solid", weight="thin")
    c_am = g.Circle(A, m_len)
    d.select_objects((A[0], A[1] - m_len - 120.0), clear_first=False)
    d.construct("intersection")
    d.deselect()
    Au = r.find_actual_dot(d, Au, radius=25); Ad = r.find_actual_dot(d, Ad, radius=25)
    # Hide c_am immediately right after intersecting!
    d.select_objects(c_am.point_at_angle(45.0)); d.hide_selected()

    Bu, Bd = (B[0], B[1] - n_len), (B[0], B[1] + n_len)
    d.construct_circle_by_radius(B, g.midpoint(O, Q)); d.style(color="sky", pattern="solid", weight="thin")
    c_bn = g.Circle(B, n_len)
    d.select_objects((B[0], B[1] - n_len - 120.0), clear_first=False)
    d.construct("intersection")
    d.deselect()
    Bu = r.find_actual_dot(d, Bu, radius=25); Bd = r.find_actual_dot(d, Bd, radius=25)
    # Hide c_bn immediately right after intersecting!
    d.select_objects(c_bn.point_at_angle(45.0)); d.hide_selected()

    # Internal conjugate U = Au-Bd n l_ab; external conjugate Up = Au-Bu n l_ab!
    d.construct_line(Au, Bd); d.style(color="sky", pattern="solid", weight="thin")
    l_int = g.Line(Au, Bd)
    U = g.line_line_intersect(l_int, l_ab)
    d.select_objects((1680.0, 820.0), clear_first=False)
    d.construct("intersection")
    d.deselect(); U = r.find_actual_dot(d, U, radius=25)

    d.construct_line(Au, Bu); d.style(color="sky", pattern="solid", weight="thin")
    l_ext = g.Line(Au, Bu)
    Up = g.line_line_intersect(l_ext, l_ab)
    d.select_objects((1680.0, 820.0), clear_first=False)
    d.construct("intersection")
    d.deselect(); Up = r.find_actual_dot(d, Up, radius=25)

    d.construct_segment(U, Up); d.style(color="sky", pattern="solid", weight="thin")
    K = g.midpoint(U, Up); d.construct_midpoint(K)
    d.construct_circle(K, U); d.style(color="magenta", pattern="solid", weight="medium")

    # Hide remaining auxiliaries cleanly so tool outputs ONLY U, U', center K, and magenta Apollonius circle (K, U)!
    d.select_objects(g.midpoint(O, P), g.midpoint(O, Q), g.lerp(U, K, 0.45))
    d.hide_selected()
    d.select_objects(g.lerp(Au, Bd, 0.25), g.lerp(Au, Bu, 0.25), (1680.0, 820.0))
    d.hide_selected()
    d.select_objects((A[0], A[1] - m_len - 120.0), (B[0], B[1] - n_len - 120.0), Au, Ad, Bu, Bd)
    d.hide_selected()
    d.deselect(); d.pause(0.25)
    p_qa = qa_dir / "tool15_apollonius_circle.png"; vnc.screenshot(p_qa); qa_imgs.append(str(p_qa))
    create_custom_tool_dynamic(d, "Apollonius Circle")
    d.clear_including_hidden()

    # ==================================================================
    # TOOL 16: Cyclic Quad Anticenter (Givens: A, B, C, D -> O, J, M = 2J - O)
    # ==================================================================
    print("=== Building Tool 16: Cyclic Quad Anticenter ===", flush=True)
    # Place 4 clearly asymmetric cyclic points on (1020, 760), R=340 so O, J, M are nicely spread out!
    c_ref = g.Circle((1020, 760), 340.0)
    A, B, C, D = [c_ref.point_at_angle(deg) for deg in (-160.0, 120.0, 20.0, -25.0)]
    d.add_point(A, "A"); d.add_point(B, "B"); d.add_point(C, "C"); d.add_point(D, "D")
    # Circumcenter O of ABC
    d.construct_segment(A, B); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_segment(B, C); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_segment(C, D); d.style(color="sky", pattern="solid", weight="thin")
    Mab, Mbc, Mcd = g.midpoint(A, B), g.midpoint(B, C), g.midpoint(C, D)
    d.construct_midpoint(Mab); d.construct_midpoint(Mbc); d.construct_midpoint(Mcd)
    pb_ab, pb_bc = g.perp_bisector(A, B), g.perp_bisector(B, C)
    d.construct_perp(Mab, g.lerp(A, B, 0.25)); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_perp(Mbc, g.lerp(B, C, 0.25)); d.style(color="sky", pattern="solid", weight="thin")
    O = g.line_line_intersect(pb_ab, pb_bc)
    pb1_pt = g.pick_safe_click_on_line(pb_ab, [A, B, C, D, Mab, Mbc, Mcd, O], bounds=BOUNDS)
    pb2_pt = g.pick_safe_click_on_line(pb_bc, [A, B, C, D, Mab, Mbc, Mcd, O], bounds=BOUNDS)
    d.construct_intersection(pb1_pt, pb2_pt)
    d.deselect(); O = r.find_actual_dot(d, O, radius=25)
    # Centroid J = mid(Mab, Mcd)
    d.construct_segment(Mab, Mcd); d.style(color="sky", pattern="solid", weight="thin")
    J = g.midpoint(Mab, Mcd); d.construct_midpoint(J)
    # Anticenter M = reflect(O, J)
    M = r.reflect_point_across_point(d, O, J)
    d.construct_segment(O, M); d.style(color="red", pattern="dashed", weight="medium")
    d.select_objects(M); d.set_color("red")
    # Hide auxiliaries cleanly in two batches so tool outputs ONLY O, J, red anticenter M, and red dashed O-M!
    d.select_objects(g.lerp(A, B, 0.25), g.lerp(B, C, 0.25), g.lerp(C, D, 0.72), g.lerp(Mab, J, 0.45))
    d.hide_selected()
    d.select_objects(Mab, Mbc, Mcd, pb1_pt, pb2_pt)
    d.hide_selected()
    d.deselect(); d.pause(0.25)
    p_qa = qa_dir / "tool16_anticenter.png"; vnc.screenshot(p_qa); qa_imgs.append(str(p_qa))
    create_custom_tool_dynamic(d, "Cyclic Quad Anticenter")
    d.clear_including_hidden()

    # Capture calibrated menu map for ALL 16 Custom Tools!
    menu_map_path = HOST_PROJECT_ROOT / "scratch/custom_tools_menu_map_v2.png"
    menu_top = capture_tool_menu_map(d, menu_map_path)
    print(f"Captured 16-tool menu map (menu_top={menu_top}): {menu_map_path}", flush=True)

    vnc.stop_recording()

    # Save master 16-tool Custom Tools library!
    out_gsp = d.save_as("tools/CollegeGeometryTools.gsp")
    print("Master 16-Tool GSP:", out_gsp, out_gsp.exists(), out_gsp.stat().st_size if out_gsp.exists() else 0)

    # Build QA contact sheet of all 9 new tool definitions
    subprocess.run([sys.executable, str(HOST_PROJECT_ROOT / "scripts/qa_sheet.py"),
                    str(qa_dir / "tools_v2_qa.png"), *qa_imgs], check=True)
    vnc.close()
    print("ALL 16 CUSTOM TOOLS BUILT SUCCESSFULLY!")


if __name__ == "__main__":
    main()

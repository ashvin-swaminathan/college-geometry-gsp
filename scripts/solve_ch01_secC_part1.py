"""
Chapter I, Section C — Geometric Loci (§11 p. 17 Exercises 1-4 & §14 p. 20-21)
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


# §11 Ex. 1 (p. 17): Variable parallel DE to base BC of triangle ABC;
# locus of M = (BE, CD) is the median AM_a (a straight line)!
def build_c11_ex01(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_secC_s11_ex01_locus_parallel_diagonals.mp4")
    A, B, C = (940, 320), (520, 1140), (1520, 1140)
    d.add_point(A, "A"); d.add_point(B, "B"); d.add_point(C, "C")
    r.draw_triangle(d, A, B, C, color="black", weight="thick")

    # Median AMa (blue dashed) — this IS the exact locus!
    Ma = g.midpoint(B, C)
    d.construct_midpoint(Ma, "Ma")
    d.construct_segment(A, Ma); d.style(color="blue", pattern="dashed", weight="medium")

    # Movable point D on side AB -> parallel DE to BC meets AC at E!
    D = g.lerp(A, B, 0.45)
    d.add_point(D, "D")  # snaps directly onto segment AB!
    d.construct_parallel(D, g.lerp(B, C, 0.25)); d.style(color="sky", pattern="dashed", weight="thin")
    par_d = g.parallel_line(D, g.Line(B, C))
    E = g.line_line_intersect(par_d, g.Line(A, C))
    d.construct_intersection(g.midpoint(D, E), g.lerp(A, C, 0.2), "E")

    # Diagonals BE and CD meet at M; trace M in crimson red -> glides straight along median AMa!
    d.construct_segment(B, E); d.style(color="green", pattern="solid", weight="medium")
    d.construct_segment(C, D); d.style(color="green", pattern="solid", weight="medium")
    M = g.line_line_intersect(g.Line(B, E), g.Line(C, D))
    d.construct_intersection(g.lerp(B, M, 0.4), g.lerp(C, M, 0.4), "M")
    d.style(color="red")
    d.display("trace")

    d.deselect(); d.pause(0.25)
    d.drag_vertex(D, [g.lerp(A, B, 0.20), g.lerp(A, B, 0.80), g.lerp(A, B, 0.45)], step_dur=0.75)
    d.deselect(); d.pause(0.25)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/secC_s11_ex01.png")
    d.finish_problem("sketches/ch01/secC_s11_ex01_locus_parallel_diagonals.gsp")


# §11 Ex. 2 (p. 17): Equal segments AB' = AC' on sides AB, AC; perpendiculars at B', C' meet at D.
# Locus of D (and projection of D on B'C') is the internal angle bisector of <A!
def build_c11_ex02(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_secC_s11_ex02_locus_equal_perps.mp4")
    A, B, C = (660, 780), (1580, 1100), (1480, 420)
    d.add_point(A, "A"); d.add_point(B, "B"); d.add_point(C, "C")
    d.construct_ray(A, B); d.style(color="black", pattern="solid", weight="thick")
    d.construct_ray(A, C); d.style(color="black", pattern="solid", weight="thick")

    # Angle bisector of <BAC (blue dashed) = exact locus of D!
    d.construct_angle_bisector(B, A, C); d.style(color="blue", pattern="dashed", weight="medium")

    # Movable B' on ray AB -> circle (A, B') meets ray AC at C' (so AB' = AC'!)
    Bp = g.lerp(A, B, 0.42)
    d.add_point(Bp, "B'")
    d.construct_circle(A, Bp); d.style(color="sky", pattern="dashed", weight="thin")
    rad = g.dist(A, Bp)
    c_a = g.Circle(A, rad)
    ux, uy = g.Line(A, C).direction()
    Cp = (A[0] + ux * rad, A[1] + uy * rad)
    d.construct_intersection(g.pick_safe_click_on_circle(c_a, [A, Bp, Cp], bounds=BOUNDS),
                             (A[0] + ux * (rad + 140), A[1] + uy * (rad + 140)), "C'")

    # Perps at B' to AB and at C' to AC meet at D -> trace D in red along angle bisector!
    d.construct_perp(Bp, g.lerp(A, B, 0.85)); d.style(color="green", pattern="dashed", weight="medium")
    d.construct_perp(Cp, g.lerp(A, C, 0.85)); d.style(color="green", pattern="dashed", weight="medium")
    p1 = g.perp_line(Bp, g.Line(A, B))
    p2 = g.perp_line(Cp, g.Line(A, C))
    D = g.line_line_intersect(p1, p2)
    d.construct_intersection(g.midpoint(Bp, D), g.midpoint(Cp, D), "D")
    d.style(color="red")
    d.display("trace")

    d.deselect(); d.pause(0.25)
    d.drag_vertex(Bp, [g.lerp(A, B, 0.24), g.lerp(A, B, 0.62), g.lerp(A, B, 0.42)], step_dur=0.75)
    d.deselect(); d.pause(0.25)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/secC_s11_ex02.png")
    d.finish_problem("sketches/ch01/secC_s11_ex02_locus_equal_perps.gsp")


# §11 Ex. 3 (p. 17): Locus of P at which consecutive collinear segments AB, BC subtend equal angles
# (By Angle Bisector Theorem, PA : PC = AB : BC = const -> Apollonian circle!)
def build_c11_ex03(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_secC_s11_ex03_apollonian_locus.mp4")
    # A=(560, 820), B=(800, 820), C=(1280, 820) -> AB = 240, BC = 480 (ratio 1:2!)
    # Internal harmonic conjugate of B w.r.t. A, C is B; external harmonic conjugate D satisfies DA:DC = 1:2 -> D = (320, 820)?
    # Check: DA = 560-320 = 240, DC = 1280-320 = 960 -> ratio 1:4! For 1:2: (560-x)/(1280-x)=1/2 -> 1120-2x=1280-x -> x=-160 (off screen!).
    # Use AB = 200, BC = 300 (ratio 2:3), A=(780, 820), B=(980, 820), C=(1280, 820):
    # External D: (780-x)/(1280-x) = 2/3 -> 2340 - 3x = 2560 - 2x -> x = -220? Wait: 2340 - 2560 = -220 -> x = -220? No, 3(780-x)=2(1280-x) => 2340-3x=2560-2x => x=-220!
    # Wait: make AB > BC (ratio 3:2) with A=(520,820), B=(880,820), C=(1120,820) -> AB=360, BC=240 (3:2):
    # External D on C side: (x-520)/(x-1120) = 3/2 -> 2x-1040 = 3x-3360 -> x = 2320 (too far).
    # Make ratio 2:1 with smaller segments: A=(540,820), B=(860,820), C=(1020,820) -> AB=320, BC=160 (2:1):
    # External D: (x-540)/(x-1020) = 2 -> x - 540 = 2x - 2040 -> x = 1500! Diameter BD = [860..1500], center = (1180, 820), R = 320!!
    A, B, C = (540, 820), (860, 820), (1020, 820)
    d.add_point(A, "A"); d.add_point(B, "B"); d.add_point(C, "C")
    d.construct_line(A, C); d.style(color="black", pattern="solid", weight="medium")

    # Construct external division point D of AC in ratio AB : BC (using BC-02!)
    U = (540, 420)
    d.add_point(U)
    d.construct_ray(A, U); d.style(color="sky", pattern="dashed", weight="thin")
    d.construct_segment(A, B); d.construct_segment(B, C)
    P1 = r.lay_off_on_ray(d, A, U, g.midpoint(A, B), 320.0, hide_ray=False, hide_dir_pt=True, ray_already_exists=True)
    d.construct_parallel(C, g.midpoint(A, P1)); d.style(color="sky", pattern="dashed", weight="thin")
    d.construct_circle_by_radius(C, g.midpoint(B, C))
    c_bc = g.Circle(C, 160.0)
    Q1 = (C[0], C[1] - 160.0)
    Q2 = (C[0], C[1] + 160.0)
    c_bc_pt = g.pick_safe_click_on_circle(c_bc, [A, B, C, Q1, Q2], bounds=BOUNDS)
    d.construct_intersection(c_bc_pt, (C[0], Q1[1] - 90))
    d.select_objects(c_bc_pt, Q2); d.hide_selected()

    d.construct_line(P1, Q1); d.style(color="sky", pattern="dashed", weight="thin")
    D = (1500.0, 820.0)
    d.construct_intersection(g.midpoint(Q1, D), (1700, 820), "D")

    # Apollonian circle on diameter BD!
    d.construct_segment(B, D)
    M = g.midpoint(B, D)
    d.construct_midpoint(M, "O")
    d.construct_circle(M, B); d.style(color="blue", pattern="solid", weight="thick")
    apoll = g.Circle(M, 320.0)

    # Place movable point P on the Apollonian circle -> PB bisects <APC (<APB == <BPC)!
    P = apoll.point_at_angle(-125)
    d.add_point(P, "P")
    d.construct_segment(P, A); d.style(color="red", pattern="solid", weight="medium")
    d.construct_segment(P, C); d.style(color="red", pattern="solid", weight="medium")
    d.construct_angle_bisector(A, P, C); d.style(color="green", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.25)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/secC_s11_ex03.png")
    # Slide P around the Apollonian circle -> green bisector of <APC stays glued to B!
    d.drag_vertex(P, [apoll.point_at_angle(-65), apoll.point_at_angle(-155), apoll.point_at_angle(-125)], step_dur=0.7)
    d.finish_problem("sketches/ch01/secC_s11_ex03_apollonian_locus.gsp")


# §14 Ex. 19 (p. 21): In a given circle (O) inscribe a right triangle whose legs pass through P and Q!
def build_c14_ex19(d: GSPDriver) -> None:
    d.begin_problem("videos/ch01_secC_s14_ex19_right_tri_in_circle.mp4")
    O, Rpt = (980, 820), (1320, 820)  # R = 340
    P, Q = (780, 630), (1180, 650)    # strictly interior to (O), Thales circle cleanly crosses (O)!
    d.add_point(O, "O"); d.add_point(Rpt); d.add_point(P, "P"); d.add_point(Q, "Q")
    c_o = g.Circle(O, 340.0)
    d.construct_circle(O, Rpt); d.style(color="black", pattern="solid", weight="thick")

    # Right vertex A lies on BOTH (O) and the Thales circle on diameter PQ!
    d.construct_segment(P, Q); d.style(color="sky", pattern="dashed", weight="thin")
    M = g.midpoint(P, Q)
    d.construct_midpoint(M, "M")
    d.construct_circle(M, P); d.style(color="green", pattern="dashed", weight="medium")
    thales = g.Circle(M, g.dist(M, P))
    a_pts = g.circle_circle_intersect(c_o, thales)
    A = a_pts[0] if a_pts[0][1] < a_pts[1][1] else a_pts[1]
    A2 = a_pts[1] if A == a_pts[0] else a_pts[0]
    avoid = [O, Rpt, P, Q, M, A, A2]
    d.construct_intersection(g.pick_safe_click_on_circle(c_o, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_circle(thales, avoid, bounds=BOUNDS))
    d.label_point(A, "A")
    d.select_objects(A2); d.hide_selected()

    # Lines AP and AQ meet (O) again at B and C (branch-swap-free via reflections!)
    d.construct_line(A, P); d.style(color="sky", pattern="dashed", weight="thin")
    d.construct_line(A, Q); d.style(color="sky", pattern="dashed", weight="thin")
    l_ap, l_aq = g.Line(A, P), g.Line(A, Q)
    b_pts = g.line_circle_intersect(l_ap, c_o)
    B = b_pts[0] if g.dist(b_pts[0], A) > g.dist(b_pts[1], A) else b_pts[1]
    c_pts = g.line_circle_intersect(l_aq, c_o)
    C = c_pts[0] if g.dist(c_pts[0], A) > g.dist(c_pts[1], A) else c_pts[1]
    avoid2 = avoid + [B, C]

    p1 = g.perp_line(O, l_ap); p1_pt = g.pick_safe_click_on_line(p1, avoid2, bounds=BOUNDS)
    d.construct_perp(O, g.pick_safe_click_on_line(l_ap, avoid2, bounds=BOUNDS))
    d.transform("mark_mirror"); d.select_objects(A); d.transform("reflect")
    d.show_labels(); d.rename_selected_label("B")
    d.select_objects(p1_pt); d.hide_selected()

    p2 = g.perp_line(O, l_aq); p2_pt = g.pick_safe_click_on_line(p2, avoid2, bounds=BOUNDS)
    d.construct_perp(O, g.pick_safe_click_on_line(l_aq, avoid2, bounds=BOUNDS))
    d.transform("mark_mirror"); d.select_objects(A); d.transform("reflect")
    d.show_labels(); d.rename_selected_label("C")
    d.select_objects(p2_pt); d.hide_selected()

    r.draw_triangle(d, A, B, C, color="blue", weight="thick")
    d.deselect(); d.pause(0.25)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/secC_s14_ex19.png")
    d.drag_vertex(P, [(820, 600), (740, 660), (780, 630)], step_dur=0.6)
    d.finish_problem("sketches/ch01/secC_s14_ex19_right_tri_in_circle.gsp")


def main() -> None:
    which = sys.argv[1:] or ["s11_01", "s11_02", "s11_03", "s14_19"]
    host, port, pw = discover_vnc_endpoint()
    vnc = VNCClient(host, port, pw)
    vnc.connect()
    d = GSPDriver(vnc, speed=1.20)
    jobs = {"s11_01": build_c11_ex01, "s11_02": build_c11_ex02, "s11_03": build_c11_ex03, "s14_19": build_c14_ex19}
    for key in which:
        print(f"=== Running {key} ===", flush=True)
        jobs[key](d)
    vnc.close()
    print("SEC C PART 1 COMPLETE!", flush=True)


if __name__ == "__main__":
    main()

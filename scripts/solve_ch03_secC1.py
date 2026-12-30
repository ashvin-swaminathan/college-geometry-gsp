#!/usr/bin/env python3
"""
Chapter III — Section C Part 1: Medians §95 (pp. 67–68, Exercises 1–15)
15 dynamic Euclidean constructions built live in Geometer's Sketchpad 5.11.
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


def _trisect_segment(d: GSPDriver, P: g.Pt, Q: g.Pt, dy: float = 140.0) -> tuple[g.Pt, g.Pt]:
    """Trisect segment PQ purely via compass & straightedge; returns (T1, T2) at 1/3 and 2/3 from P."""
    R1 = (P[0] + 60.0, P[1] + dy * 0.45)
    d.add_point(R1)
    d.construct_ray(P, R1); d.style(color="sky", pattern="solid", weight="thin")
    R2 = r.reflect_point_across_point(d, P, R1)
    R3 = r.reflect_point_across_point(d, R1, R2)
    d.construct_segment(R3, Q); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_parallel(R1, g.midpoint(R3, Q)); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_parallel(R2, g.midpoint(R3, Q)); d.style(color="sky", pattern="solid", weight="thin")
    par1 = g.parallel_line(R1, g.Line(R3, Q))
    par2 = g.parallel_line(R2, g.Line(R3, Q))
    T1 = g.lerp(P, Q, 1.0 / 3.0)
    T2 = g.lerp(P, Q, 2.0 / 3.0)
    l_pq = g.Line(P, Q)
    avoid = [P, Q, R1, R2, R3, T1, T2]
    d.construct_intersection(g.pick_safe_click_on_line(par1, avoid, bounds=BOUNDS),
                             g.lerp(P, T1, 0.5))
    d.construct_intersection(g.pick_safe_click_on_line(par2, avoid, bounds=BOUNDS),
                             g.lerp(T2, Q, 0.5))
    # Hide helper points, auxiliary ray P->R1, parallel lines, AND original segment PQ so sub-segments have zero overlap!
    ray_hide = g.pick_safe_click_on_ray(P, R1, avoid, bounds=BOUNDS)
    d.select_objects(R1, R2, R3, ray_hide, g.midpoint(R3, Q), g.lerp(T2, Q, 0.5),
                     g.pick_safe_click_on_line(par1, avoid, bounds=BOUNDS),
                     g.pick_safe_click_on_line(par2, avoid, bounds=BOUNDS))
    d.hide_selected()
    return T1, T2


def _extend_twice(d: GSPDriver, A: g.Pt, B: g.Pt, label: str | None = None) -> g.Pt:
    """Construct C on ray A -> B with BC = 2*AB (so AC = 3*AB): C = reflect(B, reflect(A, B))."""
    M = r.reflect_point_across_point(d, A, B)  # BM = AB
    C = r.reflect_point_across_point(d, B, M, label=label)  # MC = BM => BC = 2*AB
    d.select_objects(M); d.hide_selected()
    return C


def _construct_centroid(d: GSPDriver, A: g.Pt, B: g.Pt, C: g.Pt, show_all: bool = True) -> tuple[g.Pt, g.Pt, g.Pt, g.Pt]:
    """Construct midpoints A', B', C' and centroid G of triangle ABC."""
    Ap, Bp, Cp = g.midpoint(B, C), g.midpoint(C, A), g.midpoint(A, B)
    d.construct_midpoint(Ap, "A'"); d.construct_midpoint(Bp, "B'"); d.construct_midpoint(Cp, "C'")
    d.construct_segment(A, Ap); d.style(color="green", pattern="solid", weight="thin")
    d.construct_segment(B, Bp); d.style(color="green", pattern="solid", weight="thin")
    if show_all:
        d.construct_segment(C, Cp); d.style(color="green", pattern="solid", weight="thin")
    G = ((A[0] + B[0] + C[0]) / 3.0, (A[1] + B[1] + C[1]) / 3.0)
    d.construct_intersection(g.lerp(A, G, 0.5), g.lerp(B, G, 0.5), "G")
    return G, Ap, Bp, Cp


def build_s95_01(d: GSPDriver) -> None:
    """§95 Ex. 1: Line joining midpoint M of median AA' to B trisects AC."""
    d.begin_problem("videos/ch03_s95_ex01_median_midpoint_trisects_side.mp4")
    A, B, C = (940, 340), (540, 1080), (1480, 1040)
    d.add_point(A, "A"); d.add_point(B, "B"); d.add_point(C, "C")
    for U, V in [(A, B), (B, C), (C, A)]:
        d.construct_segment(U, V); d.style(color="blue", pattern="solid", weight="thick")
    Ap = g.midpoint(B, C)
    d.construct_midpoint(Ap, "A'")
    d.construct_segment(A, Ap); d.style(color="green", pattern="solid", weight="medium")
    M = g.midpoint(A, Ap)
    d.construct_midpoint(M, "M")
    d.construct_line(B, M); d.style(color="red", pattern="solid", weight="medium")
    P = g.lerp(A, C, 1.0 / 3.0)
    d.construct_intersection(g.midpoint(M, P), g.midpoint(A, C), "P")
    # Parallel through A' to BP meets AC at Q -> AP = PQ = QC!
    d.construct_parallel(Ap, g.midpoint(B, M)); d.style(color="purple", pattern="solid", weight="medium")
    Q = g.lerp(A, C, 2.0 / 3.0)
    d.construct_intersection(g.midpoint(Ap, Q), g.lerp(P, C, 0.5), "Q")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s95_ex01.png")
    d.drag_vertex(A, [(1080, 320), (800, 390), (940, 340)], step_dur=0.55)
    d.finish_problem("sketches/ch03/s95_ex01_median_midpoint_trisects_side.gsp")


def build_s95_02(d: GSPDriver) -> None:
    """§95 Ex. 2: Construct triangle ABC given B, C, and centroid G."""
    d.begin_problem("videos/ch03_s95_ex02_given_B_C_G.mp4")
    B, C, G = (600, 1040), (1440, 1020), (1000, 780)
    d.add_point(B, "B"); d.add_point(C, "C"); d.add_point(G, "G")
    d.construct_segment(B, C); d.style(color="blue", pattern="solid", weight="thick")
    Ap = g.midpoint(B, C)
    d.construct_midpoint(Ap, "A'")
    A = _extend_twice(d, Ap, G, label="A")
    d.construct_segment(A, B); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_segment(C, A); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_segment(A, Ap); d.style(color="green", pattern="solid", weight="medium")
    Bp, Cp = g.midpoint(C, A), g.midpoint(A, B)
    d.construct_midpoint(Bp, "B'"); d.construct_midpoint(Cp, "C'")
    d.construct_segment(B, Bp); d.style(color="green", pattern="solid", weight="thin")
    d.construct_segment(C, Cp); d.style(color="green", pattern="solid", weight="thin")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s95_ex02.png")
    d.drag_vertex(G, [(1120, 740), (880, 820), (1000, 780)], step_dur=0.55)
    d.finish_problem("sketches/ch03/s95_ex02_given_B_C_G.gsp")


def build_s95_03(d: GSPDriver) -> None:
    """§95 Ex. 3: Construct triangle ABC whose medians lie on three given concurrent lines through G."""
    d.begin_problem("videos/ch03_s95_ex03_medians_on_three_concurrent_lines.mp4")
    G = (1020, 780)
    P1, P2, P3 = (1020, 420), (700, 980), (1380, 960)
    d.add_point(G, "G"); d.add_point(P1); d.add_point(P2); d.add_point(P3)
    d.construct_line(G, P1); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_line(G, P2); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_line(G, P3); d.style(color="sky", pattern="solid", weight="thin")
    la, lb, lc = g.Line(G, P1), g.Line(G, P2), g.Line(G, P3)

    # Arbitrary A on line la -> K = reflect(A, G) -> parallel to lc through K meets lb at B; parallel to lb through K meets lc at C!
    A = (1020, 320)
    d.add_point(A, "A")
    K = r.reflect_point_across_point(d, A, G, label="K")
    d.construct_parallel(K, g.midpoint(G, P3)); d.style(color="green", pattern="solid", weight="medium")
    d.construct_parallel(K, g.midpoint(G, P2)); d.style(color="green", pattern="solid", weight="medium")
    par_b = g.parallel_line(K, lc)
    par_c = g.parallel_line(K, lb)
    B = g.line_line_intersect(par_b, lb)
    C = g.line_line_intersect(par_c, lc)
    avoid = [G, P1, P2, P3, A, K, B, C]
    d.construct_intersection(g.pick_safe_click_on_line(par_b, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_line(lb, avoid, bounds=BOUNDS), "B")
    d.construct_intersection(g.pick_safe_click_on_line(par_c, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_line(lc, avoid, bounds=BOUNDS), "C")
    d.construct_segment(A, B); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_segment(B, C); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_segment(C, A); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_midpoint(g.midpoint(B, C), "A'")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s95_ex03.png")
    d.drag_vertex(A, [(1020, 460), (1020, 260), (1020, 320)], step_dur=0.55)
    d.finish_problem("sketches/ch03/s95_ex03_medians_on_three_concurrent_lines.gsp")


def build_s95_04(d: GSPDriver) -> None:
    """§95 Ex. 4: Parallel to BC through centroid G divides area in ratio 4 : 5."""
    d.begin_problem("videos/ch03_s95_ex04_parallel_through_G_area_4_5.mp4")
    A, B, C = (960, 300), (540, 1100), (1500, 1080)
    d.add_point(A, "A"); d.add_point(B, "B"); d.add_point(C, "C")
    for U, V in [(A, B), (B, C), (C, A)]:
        d.construct_segment(U, V); d.style(color="blue", pattern="solid", weight="thick")
    G, Ap, Bp, Cp = _construct_centroid(d, A, B, C)
    d.construct_parallel(G, g.lerp(B, C, 0.25)); d.style(color="red", pattern="solid", weight="thick")
    P, Q = g.lerp(A, B, 2.0 / 3.0), g.lerp(A, C, 2.0 / 3.0)
    d.construct_intersection(g.midpoint(P, G), g.lerp(A, B, 0.4), "P")
    d.construct_intersection(g.midpoint(G, Q), g.lerp(A, C, 0.4), "Q")
    # Also draw the 1/3 parallel through midpoints of AP, AQ to visibly display the 4 vs 5 congruent sub-triangles!
    P1, Q1 = g.midpoint(A, P), g.midpoint(A, Q)
    d.construct_midpoint(P1); d.construct_midpoint(Q1)
    d.construct_segment(P1, Q1); d.style(color="purple", pattern="solid", weight="thin")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s95_ex04.png")
    d.drag_vertex(A, [(1120, 280), (800, 340), (960, 300)], step_dur=0.55)
    d.finish_problem("sketches/ch03/s95_ex04_parallel_through_G_area_4_5.gsp")


def build_s95_05(d: GSPDriver) -> None:
    """§95 Ex. 5: Midpoint lines divide triangle ABC into four congruent triangles."""
    d.begin_problem("videos/ch03_s95_ex05_four_congruent_medial_triangles.mp4")
    A, B, C = (980, 310), (540, 1100), (1500, 1060)
    d.add_point(A, "A"); d.add_point(B, "B"); d.add_point(C, "C")
    for U, V in [(A, B), (B, C), (C, A)]:
        d.construct_segment(U, V); d.style(color="blue", pattern="solid", weight="thick")
    Ap, Bp, Cp = g.midpoint(B, C), g.midpoint(C, A), g.midpoint(A, B)
    d.construct_midpoint(Ap, "A'"); d.construct_midpoint(Bp, "B'"); d.construct_midpoint(Cp, "C'")
    for U, V in [(Ap, Bp), (Bp, Cp), (Cp, Ap)]:
        d.construct_segment(U, V); d.style(color="green", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s95_ex05.png")
    d.drag_vertex(A, [(1160, 290), (780, 360), (980, 310)], step_dur=0.55)
    d.finish_problem("sketches/ch03/s95_ex05_four_congruent_medial_triangles.gsp")


def build_s95_06(d: GSPDriver) -> None:
    """§95 Ex. 6: Lines GA, GB, GC divide triangle ABC into three equivalent triangles."""
    d.begin_problem("videos/ch03_s95_ex06_centroid_three_equal_areas.mp4")
    A, B, C = (940, 310), (540, 1100), (1500, 1050)
    d.add_point(A, "A"); d.add_point(B, "B"); d.add_point(C, "C")
    for U, V in [(A, B), (B, C), (C, A)]:
        d.construct_segment(U, V); d.style(color="blue", pattern="solid", weight="thick")
    G, Ap, Bp, Cp = _construct_centroid(d, A, B, C)
    for V in (A, B, C):
        d.construct_segment(G, V); d.style(color="red", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s95_ex06.png")
    d.drag_vertex(A, [(1140, 300), (760, 370), (940, 310)], step_dur=0.55)
    d.finish_problem("sketches/ch03/s95_ex06_centroid_three_equal_areas.gsp")


def build_s95_07(d: GSPDriver) -> None:
    """§95 Ex. 7: Equal medians characterize isosceles triangles (and smaller median to greater side)."""
    d.begin_problem("videos/ch03_s95_ex07_equal_medians_isosceles.mp4")
    # Build dynamically isosceles triangle ABC with A on perp bisector of BC -> BB' = CC'!
    B, C = (620, 1080), (1420, 1080)
    d.add_point(B, "B"); d.add_point(C, "C")
    d.construct_segment(B, C); d.style(color="blue", pattern="solid", weight="thick")
    Ap = g.midpoint(B, C)
    d.construct_midpoint(Ap, "A'")
    d.construct_perp(Ap, g.lerp(B, C, 0.25)); d.style(color="sky", pattern="solid", weight="thin")
    A = (1020, 360)
    d.add_point(A, "A")  # snaps onto perp bisector!
    d.construct_segment(A, B); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_segment(A, C); d.style(color="blue", pattern="solid", weight="thick")
    Bp, Cp = g.midpoint(A, C), g.midpoint(A, B)
    d.construct_midpoint(Bp, "B'"); d.construct_midpoint(Cp, "C'")
    d.construct_segment(B, Bp); d.style(color="green", pattern="solid", weight="thick")
    d.construct_segment(C, Cp); d.style(color="green", pattern="solid", weight="thick")
    G = ((A[0] + B[0] + C[0]) / 3.0, (A[1] + B[1] + C[1]) / 3.0)
    d.construct_intersection(g.lerp(B, G, 0.5), g.lerp(C, G, 0.5), "G")
    # Circle (G, B) passes right through C, and circle (G, B') passes right through C'!
    d.construct_circle(G, B); d.style(color="purple", pattern="solid", weight="thin")
    d.construct_circle(G, Bp); d.style(color="purple", pattern="solid", weight="thin")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s95_ex07.png")
    d.drag_vertex(A, [(1020, 260), (1020, 560), (1020, 360)], step_dur=0.55)
    d.finish_problem("sketches/ch03/s95_ex07_equal_medians_isosceles.gsp")


def build_s95_08(d: GSPDriver) -> None:
    """§95 Ex. 8: Distances of a point P on median AA' from AB and AC are inversely proportional to AB, AC."""
    d.begin_problem("videos/ch03_s95_ex08_median_point_side_distances.mp4")
    A, B, C = (900, 300), (540, 1080), (1520, 1020)
    d.add_point(A, "A"); d.add_point(B, "B"); d.add_point(C, "C")
    for U, V in [(A, B), (B, C), (C, A)]:
        d.construct_segment(U, V); d.style(color="blue", pattern="solid", weight="thick")
    Ap = g.midpoint(B, C)
    d.construct_midpoint(Ap, "A'")
    d.construct_segment(A, Ap); d.style(color="green", pattern="solid", weight="medium")
    P = g.lerp(A, Ap, 0.55)
    d.add_point(P, "P")
    E = g.Line(A, B).project(P)
    F = g.Line(A, C).project(P)
    d.construct_perp(P, g.midpoint(A, B)); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_intersection(g.midpoint(P, E), g.lerp(A, B, 0.25), "E")
    d.construct_perp(P, g.midpoint(A, C)); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_intersection(g.midpoint(P, F), g.lerp(A, C, 0.25), "F")
    d.construct_segment(P, E); d.style(color="red", pattern="solid", weight="thick")
    d.construct_segment(P, F); d.style(color="red", pattern="solid", weight="thick")
    d.construct_segment(P, B); d.style(color="purple", pattern="solid", weight="thin")
    d.construct_segment(P, C); d.style(color="purple", pattern="solid", weight="thin")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s95_ex08.png")
    d.drag_vertex(P, [g.lerp(A, Ap, 0.30), g.lerp(A, Ap, 0.80), P], step_dur=0.55)
    d.finish_problem("sketches/ch03/s95_ex08_median_point_side_distances.gsp")


def build_s95_09(d: GSPDriver) -> None:
    """§95 Ex. 9: Line through G has AA1 = BB1 + CC1 (distances to vertices on opposite sides)."""
    d.begin_problem("videos/ch03_s95_ex09_line_through_centroid_distances.mp4")
    A, B, C = (940, 320), (540, 1080), (1480, 1020)
    d.add_point(A, "A"); d.add_point(B, "B"); d.add_point(C, "C")
    for U, V in [(A, B), (B, C), (C, A)]:
        d.construct_segment(U, V); d.style(color="blue", pattern="solid", weight="thick")
    G, Ap, Bp, Cp = _construct_centroid(d, A, B, C, show_all=False)

    # Movable direction point Ldir so line G-Ldir separates A from B, C!
    Ldir = (1560, 740)
    d.add_point(Ldir, "L")
    d.construct_line(G, Ldir); d.style(color="black", pattern="solid", weight="thick")
    l_g = g.Line(G, Ldir)

    for V, lbl, col in [(A, "A1", "red"), (B, "B1", "purple"), (C, "C1", "purple"), (Ap, "M1", "green")]:
        foot = l_g.project(V)
        d.construct_perp(V, g.pick_safe_click_on_line(l_g, [G, Ldir, foot], bounds=BOUNDS))
        d.style(color="sky", pattern="solid", weight="thin")
        d.construct_intersection(
            g.midpoint(V, foot),
            g.pick_safe_click_on_line(l_g, [G, Ldir, foot], bounds=BOUNDS),
            lbl,
        )
        d.construct_segment(V, foot); d.style(color=col, pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s95_ex09.png")
    d.drag_vertex(Ldir, [(1560, 620), (1560, 860), (1560, 740)], step_dur=0.55)
    d.finish_problem("sketches/ch03/s95_ex09_line_through_centroid_distances.gsp")


def build_s95_10(d: GSPDriver) -> None:
    """§95 Ex. 10: Sum of distances of vertices A, B, C from any line equals sum of distances of midpoints A', B', C'."""
    d.begin_problem("videos/ch03_s95_ex10_vertex_midpoint_distance_sums.mp4")
    A, B, C = (940, 300), (580, 860), (1440, 780)
    L1, L2 = (420, 1140), (1600, 1080)
    d.add_point(A, "A"); d.add_point(B, "B"); d.add_point(C, "C")
    for U, V in [(A, B), (B, C), (C, A)]:
        d.construct_segment(U, V); d.style(color="blue", pattern="solid", weight="thick")
    Ap, Bp, Cp = g.midpoint(B, C), g.midpoint(C, A), g.midpoint(A, B)
    d.construct_midpoint(Ap, "A'"); d.construct_midpoint(Bp, "B'"); d.construct_midpoint(Cp, "C'")

    d.add_point(L1); d.add_point(L2)
    d.construct_line(L1, L2); d.style(color="black", pattern="solid", weight="thick")
    l_base = g.Line(L1, L2)

    for V, col in [(A, "blue"), (B, "blue"), (C, "blue"), (Ap, "green"), (Bp, "green"), (Cp, "green")]:
        foot = l_base.project(V)
        d.construct_perp(V, g.pick_safe_click_on_line(l_base, [L1, L2, foot], bounds=BOUNDS))
        d.style(color="sky", pattern="solid", weight="thin")
        d.construct_intersection(g.midpoint(V, foot), g.pick_safe_click_on_line(l_base, [L1, L2, foot], bounds=BOUNDS))
        d.construct_segment(V, foot); d.style(color=col, pattern="solid", weight="medium")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s95_ex10.png")
    d.drag_vertex(L2, [(1600, 980), (1600, 1180), (1600, 1080)], step_dur=0.55)
    d.finish_problem("sketches/ch03/s95_ex10_vertex_midpoint_distance_sums.gsp")


def build_s95_11(d: GSPDriver) -> None:
    """§95 Ex. 11: Sum of medians lies strictly between 3/4 and 1 times the perimeter."""
    d.begin_problem("videos/ch03_s95_ex11_sum_of_medians_bounds.mp4")
    A, B, C = (940, 290), (580, 840), (1440, 800)
    d.add_point(A, "A"); d.add_point(B, "B"); d.add_point(C, "C")
    for U, V in [(A, B), (B, C), (C, A)]:
        d.construct_segment(U, V); d.style(color="blue", pattern="solid", weight="thick")
    G, Ap, Bp, Cp = _construct_centroid(d, A, B, C)
    # Parallelogram ABKC (K = reflect(A, A')) proves 2*m_a < b + c; while GB + GC > a proves (2/3)*(m_b+m_c) > a!
    K = r.reflect_point_across_point(d, A, Ap, label="K")
    d.construct_segment(B, K); d.style(color="purple", pattern="solid", weight="medium")
    d.construct_segment(C, K); d.style(color="purple", pattern="solid", weight="medium")
    d.construct_segment(A, K); d.style(color="green", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s95_ex11.png")
    d.drag_vertex(A, [(1120, 280), (760, 340), (940, 290)], step_dur=0.55)
    d.finish_problem("sketches/ch03/s95_ex11_sum_of_medians_bounds.gsp")


def build_s95_12(d: GSPDriver) -> None:
    """§95 Ex. 12: Construct triangle ABC given b, c, m_a."""
    d.begin_problem("videos/ch03_s95_ex12_b_c_ma.mp4")
    b1, b2, b_mid, lb = r.add_given_segment(d, (220, 220), (600, 220), labels=("b1", "b2"))  # b = 380
    c1, c2, c_mid, lc = r.add_given_segment(d, (220, 290), (540, 290), labels=("c1", "c2"))  # c = 320
    m1, m2, m_mid, lm = r.add_given_segment(d, (220, 360), (500, 360), labels=("m1", "m2"))  # m_a = 280 -> 2*m_a = 560 < 700!

    # Construct triangle ABK with AK = 2*m_a, AB = c, BK = b!
    A = (1020, 360)
    Adir = (1020, 1200)
    d.add_point(A, "A"); d.add_point(Adir)
    d.construct_ray(A, Adir); d.style(color="sky", pattern="solid", weight="thin")
    Ap = r.lay_off_on_ray(d, A, Adir, m_mid, lm, label="A'", hide_ray=True, hide_dir_pt=True, ray_already_exists=True)
    K = r.reflect_point_across_point(d, A, Ap, label="K")
    d.construct_segment(A, K); d.style(color="green", pattern="solid", weight="medium")

    d.construct_circle_by_radius(A, c_mid); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_circle_by_radius(K, b_mid); d.style(color="sky", pattern="solid", weight="thin")
    ca, ck = g.Circle(A, lc), g.Circle(K, lb)
    b_pts = g.circle_circle_intersect(ca, ck)
    B = b_pts[0] if b_pts[0][0] < b_pts[1][0] else b_pts[1]
    d.construct_intersection(
        g.pick_safe_click_on_circle(ca, [A, Ap, K, b_pts[0], b_pts[1]], bounds=BOUNDS),
        g.pick_safe_click_on_circle(ck, [A, Ap, K, b_pts[0], b_pts[1]], bounds=BOUNDS),
    )
    d.label_point(B, "B")
    d.select_objects(
        g.pick_safe_click_on_circle(ca, [A, Ap, K, b_pts[0], b_pts[1]], bounds=BOUNDS),
        g.pick_safe_click_on_circle(ck, [A, Ap, K, b_pts[0], b_pts[1]], bounds=BOUNDS),
    )
    d.hide_selected()

    # C = reflect(B, A')!
    C = r.reflect_point_across_point(d, B, Ap, label="C")
    for U, V in [(A, B), (B, C), (C, A)]:
        d.construct_segment(U, V); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_segment(B, K); d.style(color="purple", pattern="solid", weight="thin")
    d.construct_segment(C, K); d.style(color="purple", pattern="solid", weight="thin")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s95_ex12.png")
    d.drag_vertex(m2, [(530, 360), (470, 360), (500, 360)], step_dur=0.55)
    d.finish_problem("sketches/ch03/s95_ex12_b_c_ma.gsp")


def build_s95_13(d: GSPDriver) -> None:
    """§95 Ex. 13: Construct triangle ABC given m_b, m_c, b."""
    d.begin_problem("videos/ch03_s95_ex13_mb_mc_b.mp4")
    # Triangle GCB' has sides B'C = b/2, GB' = m_b/3, GC = 2*m_c/3!
    # b = 480 (b/2=240), m_b = 450 (m_b/3=150), m_c = 420 (2*m_c/3=280): 150+240=390>280!
    b1, b2, b_mid, lb = r.add_given_segment(d, (210, 210), (690, 210), labels=("b1", "b2"))
    mb1, mb2, mb_mid, lmb = r.add_given_segment(d, (210, 290), (660, 290), labels=("mb1", "mb2"))
    mc1, mc2, mc_mid, lmc = r.add_given_segment(d, (210, 370), (630, 370), labels=("mc1", "mc2"))

    # Midpoint of b -> b/2; trisect m_b -> m_b/3; trisect m_c -> 2*m_c/3
    d.construct_midpoint(b_mid)
    d.select_objects(g.lerp(b_mid, b2, 0.5)); d.hide_selected()  # hide full b1-b2 so b1-b_mid has zero overlap!
    d.construct_segment(b1, b_mid); d.style(color="green", pattern="solid", weight="medium")
    hb_mid = g.midpoint(b1, b_mid)

    tmb1, tmb2 = _trisect_segment(d, mb1, mb2, dy=90)
    d.construct_segment(mb1, tmb1); d.style(color="green", pattern="solid", weight="medium")
    mb3_mid = g.midpoint(mb1, tmb1)

    tmc1, tmc2 = _trisect_segment(d, mc1, mc2, dy=90)
    d.construct_segment(mc1, tmc2); d.style(color="green", pattern="solid", weight="medium")
    mc23_mid = g.lerp(tmc1, tmc2, 0.5)  # strictly between T1 and T2 (never collides with T1!)

    # Place B'C = b/2 at center-right, construct G from circles(B', m_b/3) and (C, 2*m_c/3)!
    Bp = (1180, 680)
    Bpdir = (1560, 960)
    d.add_point(Bp, "B'"); d.add_point(Bpdir)
    d.construct_ray(Bp, Bpdir); d.style(color="sky", pattern="solid", weight="thin")
    C = r.lay_off_on_ray(d, Bp, Bpdir, hb_mid, lb / 2.0, label="C", hide_ray=True, hide_dir_pt=True, ray_already_exists=True)

    d.construct_circle_by_radius(Bp, mb3_mid); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_circle_by_radius(C, mc23_mid); d.style(color="sky", pattern="solid", weight="thin")
    cb, cc = g.Circle(Bp, lmb / 3.0), g.Circle(C, 2.0 * lmc / 3.0)
    g_pts = g.circle_circle_intersect(cb, cc)
    G = g_pts[0] if g_pts[0][0] < g_pts[1][0] else g_pts[1]
    d.construct_intersection(
        g.pick_safe_click_on_circle(cb, [Bp, C, g_pts[0], g_pts[1]], bounds=BOUNDS),
        g.pick_safe_click_on_circle(cc, [Bp, C, g_pts[0], g_pts[1]], bounds=BOUNDS),
    )
    d.label_point(G, "G")
    d.select_objects(
        g.pick_safe_click_on_circle(cb, [Bp, C, g_pts[0], g_pts[1]], bounds=BOUNDS),
        g.pick_safe_click_on_circle(cc, [Bp, C, g_pts[0], g_pts[1]], bounds=BOUNDS),
    )
    d.hide_selected()

    # A = reflect(C, B'); B = extend_twice(B', G)!
    A = r.reflect_point_across_point(d, C, Bp, label="A")
    B = _extend_twice(d, Bp, G, label="B")
    for U, V in [(A, B), (B, C), (C, A)]:
        d.construct_segment(U, V); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_segment(B, Bp); d.style(color="green", pattern="solid", weight="medium")
    Cp = g.midpoint(A, B); d.construct_midpoint(Cp, "C'")
    d.construct_segment(C, Cp); d.style(color="green", pattern="solid", weight="medium")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s95_ex13.png")
    d.drag_vertex(b2, [(730, 210), (650, 210), (690, 210)], step_dur=0.55)
    d.finish_problem("sketches/ch03/s95_ex13_mb_mc_b.gsp")


def build_s95_14(d: GSPDriver) -> None:
    """§95 Ex. 14: Construct triangle ABC given a, m_b, m_c."""
    d.begin_problem("videos/ch03_s95_ex14_a_mb_mc.mp4")
    a1, a2, a_mid, la = r.add_given_segment(d, (210, 210), (650, 210), labels=("a1", "a2"))       # a = 440
    mb1, mb2, mb_mid, lmb = r.add_given_segment(d, (210, 290), (660, 290), labels=("mb1", "mb2")) # m_b = 450 -> 2/3 = 300
    mc1, mc2, mc_mid, lmc = r.add_given_segment(d, (210, 370), (600, 370), labels=("mc1", "mc2")) # m_c = 390 -> 2/3 = 260

    tmb1, tmb2 = _trisect_segment(d, mb1, mb2, dy=90)
    d.construct_segment(mb1, tmb2); d.style(color="green", pattern="solid", weight="medium")
    mb23_mid = g.lerp(tmb1, tmb2, 0.5)

    tmc1, tmc2 = _trisect_segment(d, mc1, mc2, dy=90)
    d.construct_segment(mc1, tmc2); d.style(color="green", pattern="solid", weight="medium")
    mc23_mid = g.lerp(tmc1, tmc2, 0.5)

    # Construct triangle GBC with BC = a, GB = 2/3 m_b, GC = 2/3 m_c!
    B = (940, 1080)
    Bdir = (1580, 1080)
    d.add_point(B, "B"); d.add_point(Bdir)
    d.construct_ray(B, Bdir); d.style(color="sky", pattern="solid", weight="thin")
    C = r.lay_off_on_ray(d, B, Bdir, a_mid, la, label="C", hide_ray=True, hide_dir_pt=True, ray_already_exists=True)

    d.construct_circle_by_radius(B, mb23_mid); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_circle_by_radius(C, mc23_mid); d.style(color="sky", pattern="solid", weight="thin")
    cb, cc = g.Circle(B, 2.0 * lmb / 3.0), g.Circle(C, 2.0 * lmc / 3.0)
    g_pts = g.circle_circle_intersect(cb, cc)
    G = g_pts[0] if g_pts[0][1] < g_pts[1][1] else g_pts[1]
    d.construct_intersection(
        g.pick_safe_click_on_circle(cb, [B, C, g_pts[0], g_pts[1]], bounds=BOUNDS),
        g.pick_safe_click_on_circle(cc, [B, C, g_pts[0], g_pts[1]], bounds=BOUNDS),
    )
    d.label_point(G, "G")
    d.select_objects(
        g.pick_safe_click_on_circle(cb, [B, C, g_pts[0], g_pts[1]], bounds=BOUNDS),
        g.pick_safe_click_on_circle(cc, [B, C, g_pts[0], g_pts[1]], bounds=BOUNDS),
    )
    d.hide_selected()

    # Midpoint A' of BC -> A = extend_twice(A', G)!
    d.construct_segment(B, C); d.style(color="blue", pattern="solid", weight="thick")
    Ap = g.midpoint(B, C)
    d.construct_midpoint(Ap, "A'")
    A = _extend_twice(d, Ap, G, label="A")
    d.construct_segment(A, B); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_segment(C, A); d.style(color="blue", pattern="solid", weight="thick")
    Bp, Cp = g.midpoint(C, A), g.midpoint(A, B)
    d.construct_midpoint(Bp, "B'"); d.construct_midpoint(Cp, "C'")
    d.construct_segment(B, Bp); d.style(color="green", pattern="solid", weight="medium")
    d.construct_segment(C, Cp); d.style(color="green", pattern="solid", weight="medium")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s95_ex14.png")
    d.drag_vertex(a2, [(690, 210), (610, 210), (650, 210)], step_dur=0.55)
    d.finish_problem("sketches/ch03/s95_ex14_a_mb_mc.gsp")


def build_s95_15(d: GSPDriver) -> None:
    """§95 Ex. 15: Construct triangle ABC given m_b, m_c, h_a (distance of G from BC is h_a / 3)."""
    d.begin_problem("videos/ch03_s95_ex15_mb_mc_ha.mp4")
    h1, h2, h_mid, lh = r.add_given_segment(d, (210, 210), (660, 210), labels=("h1", "h2"))       # h_a = 450 -> h_a/3 = 150
    mb1, mb2, mb_mid, lmb = r.add_given_segment(d, (210, 290), (660, 290), labels=("mb1", "mb2")) # m_b = 450 -> 2/3 = 300
    mc1, mc2, mc_mid, lmc = r.add_given_segment(d, (210, 370), (600, 370), labels=("mc1", "mc2")) # m_c = 390 -> 2/3 = 260

    th1, th2 = _trisect_segment(d, h1, h2, dy=90)
    d.construct_segment(h1, th1); d.style(color="green", pattern="solid", weight="medium")
    h3_mid = g.midpoint(h1, th1)

    tmb1, tmb2 = _trisect_segment(d, mb1, mb2, dy=90)
    d.construct_segment(mb1, tmb2); d.style(color="green", pattern="solid", weight="medium")
    mb23_mid = g.lerp(tmb1, tmb2, 0.5)

    tmc1, tmc2 = _trisect_segment(d, mc1, mc2, dy=90)
    d.construct_segment(mc1, tmc2); d.style(color="green", pattern="solid", weight="medium")
    mc23_mid = g.lerp(tmc1, tmc2, 0.5)

    # Horizontal line BC at y = 1080; place foot F=(1140, 1080), lay off G above F at height h_a/3 = 150!
    F = (1140, 1080)
    Fdir = (1700, 1080)
    d.add_point(F, "F"); d.add_point(Fdir)
    d.construct_line(F, Fdir); d.style(color="sky", pattern="solid", weight="thin")
    l_bc = g.Line(F, Fdir)
    d.construct_perp(F, g.midpoint(F, Fdir)); d.style(color="sky", pattern="solid", weight="thin")
    l_fg = g.perp_line(F, l_bc)
    G = (F[0], F[1] - lh / 3.0)
    d.construct_circle_by_radius(F, h3_mid); d.style(color="sky", pattern="solid", weight="thin")
    c_h3 = g.Circle(F, lh / 3.0)
    d.construct_intersection(g.pick_safe_click_on_line(l_fg, [F, Fdir, G], bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_h3, [F, Fdir, G], bounds=BOUNDS))
    d.label_point(G, "G")
    d.select_objects(g.pick_safe_click_on_circle(c_h3, [F, Fdir, G], bounds=BOUNDS)); d.hide_selected()

    # Circle(G, 2/3 m_b) meets l_bc on left at B; Circle(G, 2/3 m_c) meets l_bc on right at C!
    d.construct_circle_by_radius(G, mb23_mid); d.style(color="sky", pattern="solid", weight="thin")
    c_gb = g.Circle(G, 2.0 * lmb / 3.0)
    b_pts = g.line_circle_intersect(l_bc, c_gb)
    B = b_pts[0] if b_pts[0][0] < b_pts[1][0] else b_pts[1]
    d.construct_intersection(g.pick_safe_click_on_line(l_bc, [F, Fdir, b_pts[0], b_pts[1]], bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_gb, [G, F, b_pts[0], b_pts[1]], bounds=BOUNDS))
    d.label_point(B, "B")
    d.select_objects(g.pick_safe_click_on_circle(c_gb, [G, F, b_pts[0], b_pts[1]], bounds=BOUNDS)); d.hide_selected()

    d.construct_circle_by_radius(G, mc23_mid); d.style(color="sky", pattern="solid", weight="thin")
    c_gc = g.Circle(G, 2.0 * lmc / 3.0)
    c_pts = g.line_circle_intersect(l_bc, c_gc)
    C = c_pts[0] if c_pts[0][0] > c_pts[1][0] else c_pts[1]
    d.construct_intersection(g.pick_safe_click_on_line(l_bc, [F, Fdir, B, c_pts[0], c_pts[1]], bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_gc, [G, F, B, c_pts[0], c_pts[1]], bounds=BOUNDS))
    d.label_point(C, "C")
    d.select_objects(g.pick_safe_click_on_circle(c_gc, [G, F, B, c_pts[0], c_pts[1]], bounds=BOUNDS)); d.hide_selected()

    d.construct_segment(B, C); d.style(color="blue", pattern="solid", weight="thick")
    Ap = g.midpoint(B, C)
    d.construct_midpoint(Ap, "A'")
    A = _extend_twice(d, Ap, G, label="A")
    d.construct_segment(A, B); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_segment(C, A); d.style(color="blue", pattern="solid", weight="thick")
    Bp, Cp = g.midpoint(C, A), g.midpoint(A, B)
    d.construct_midpoint(Bp, "B'"); d.construct_midpoint(Cp, "C'")
    d.construct_segment(B, Bp); d.style(color="green", pattern="solid", weight="medium")
    d.construct_segment(C, Cp); d.style(color="green", pattern="solid", weight="medium")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s95_ex15.png")
    d.drag_vertex(h2, [(700, 210), (610, 210), (660, 210)], step_dur=0.55)
    d.finish_problem("sketches/ch03/s95_ex15_mb_mc_ha.gsp")


ALL_BUILDERS = {
    "s95_01": build_s95_01,
    "s95_02": build_s95_02,
    "s95_03": build_s95_03,
    "s95_04": build_s95_04,
    "s95_05": build_s95_05,
    "s95_06": build_s95_06,
    "s95_07": build_s95_07,
    "s95_08": build_s95_08,
    "s95_09": build_s95_09,
    "s95_10": build_s95_10,
    "s95_11": build_s95_11,
    "s95_12": build_s95_12,
    "s95_13": build_s95_13,
    "s95_14": build_s95_14,
    "s95_15": build_s95_15,
}


def main():
    host, port, pw = discover_vnc_endpoint()
    vnc = VNCClient(host, port, pw)
    vnc.connect()
    d = GSPDriver(vnc, speed=1.75)
    targets = sys.argv[1:] if len(sys.argv) > 1 else list(ALL_BUILDERS.keys())
    (HOST_PROJECT_ROOT / "sketches/ch03").mkdir(parents=True, exist_ok=True)
    for name in targets:
        print(f"=== Building {name} ===", flush=True)
        try:
            ALL_BUILDERS[name](d)
            print(f"=== Done {name} ===", flush=True)
        except Exception as e:
            print(f"!!! FAILED {name}: {e}", flush=True)
            d.vnc.stop_recording()
            d._problems_since_restart = 999
    vnc.close()


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""
Chapter III — Section C Part 2: Medians §105 (Ex. 1–13) & §110 (Ex. 1–7)
20 dynamic Euclidean constructions completing 100% of Section C (Medians)!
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


def _trisect_segment(d: GSPDriver, P: g.Pt, Q: g.Pt, dy: float = 100.0, hide_orig: bool = False) -> tuple[g.Pt, g.Pt]:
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
    avoid = [P, Q, R1, R2, R3, T1, T2]
    d.construct_intersection(g.pick_safe_click_on_line(par1, avoid, bounds=BOUNDS), g.lerp(P, T1, 0.5))
    d.construct_intersection(g.pick_safe_click_on_line(par2, avoid, bounds=BOUNDS), g.lerp(T2, Q, 0.5))
    ray_hide = g.pick_safe_click_on_ray(P, R1, avoid, bounds=BOUNDS)
    to_hide = [R1, R2, R3, ray_hide, g.midpoint(R3, Q),
               g.pick_safe_click_on_line(par1, avoid, bounds=BOUNDS),
               g.pick_safe_click_on_line(par2, avoid, bounds=BOUNDS)]
    if hide_orig:
        to_hide.append(g.lerp(T2, Q, 0.5))
    d.select_objects(*to_hide)
    d.hide_selected()
    return T1, T2


def _extend_twice(d: GSPDriver, A: g.Pt, B: g.Pt, label: str | None = None) -> g.Pt:
    M = r.reflect_point_across_point(d, A, B)
    C = r.reflect_point_across_point(d, B, M, label=label)
    d.select_objects(M); d.hide_selected()
    return C


def _construct_centroid(d: GSPDriver, A: g.Pt, B: g.Pt, C: g.Pt, labels: bool = True) -> tuple[g.Pt, g.Pt, g.Pt, g.Pt]:
    Ap, Bp, Cp = g.midpoint(B, C), g.midpoint(C, A), g.midpoint(A, B)
    d.construct_midpoint(Ap, "A'" if labels else None)
    d.construct_midpoint(Bp, "B'" if labels else None)
    d.construct_midpoint(Cp, "C'" if labels else None)
    d.construct_segment(A, Ap); d.style(color="green", pattern="solid", weight="thin")
    d.construct_segment(B, Bp); d.style(color="green", pattern="solid", weight="thin")
    d.construct_segment(C, Cp); d.style(color="green", pattern="solid", weight="thin")
    G = g.centroid(A, B, C)
    d.construct_intersection(g.lerp(A, G, 0.5), g.lerp(B, G, 0.5), "G" if labels else None)
    return G, Ap, Bp, Cp


# ============================================================================
# §105 (pp. 69–70, Exercises 1–13)
# ============================================================================

def build_s105_01(d: GSPDriver) -> None:
    """§105 Ex. 1: Construct triangle ABC given m_b, m_c, h_b."""
    d.begin_problem("videos/ch03_s105_ex01_mb_mc_hb.mp4")
    hb1, hb2, hb_mid, lhb = r.add_given_segment(d, (210, 210), (540, 210), labels=("h1", "h2"))   # h_b = 330
    mb1, mb2, mb_mid, lmb = r.add_given_segment(d, (210, 290), (630, 290), labels=("mb1", "mb2")) # m_b = 420
    mc1, mc2, mc_mid, lmc = r.add_given_segment(d, (210, 370), (600, 370), labels=("mc1", "mc2")) # m_c = 390 -> 2/3 = 260

    tmc1, tmc2 = _trisect_segment(d, mc1, mc2, dy=90, hide_orig=True)
    d.construct_segment(mc1, tmc2); d.style(color="green", pattern="solid", weight="medium")
    mc23_mid = g.lerp(tmc1, tmc2, 0.5)

    # Horizontal line AC at y = 1040, foot H = (1040, 1040), B directly above H at height h_b!
    H = (1040, 1040)
    Hdir = (1680, 1040)
    d.add_point(H, "H"); d.add_point(Hdir)
    d.construct_line(H, Hdir); d.style(color="sky", pattern="solid", weight="thin")
    l_ac = g.Line(H, Hdir)
    d.construct_perp(H, g.midpoint(H, Hdir)); d.style(color="sky", pattern="solid", weight="thin")
    l_bh = g.perp_line(H, l_ac)
    B = (H[0], H[1] - lhb)
    d.construct_circle_by_radius(H, hb_mid); d.style(color="sky", pattern="solid", weight="thin")
    c_h = g.Circle(H, lhb)
    d.construct_intersection(g.pick_safe_click_on_line(l_bh, [H, Hdir, B], bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_h, [H, Hdir, B], bounds=BOUNDS))
    d.label_point(B, "B")
    d.select_objects(g.pick_safe_click_on_circle(c_h, [H, Hdir, B], bounds=BOUNDS)); d.hide_selected()

    # Circle(B, m_b) meets line AC on right at B'!
    d.construct_circle_by_radius(B, mb_mid); d.style(color="sky", pattern="solid", weight="thin")
    c_mb = g.Circle(B, lmb)
    bp_pts = g.line_circle_intersect(l_ac, c_mb)
    Bp = bp_pts[0] if bp_pts[0][0] > bp_pts[1][0] else bp_pts[1]
    d.construct_intersection(g.pick_safe_click_on_line(l_ac, [H, Hdir, bp_pts[0], bp_pts[1]], bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_mb, [B, H, bp_pts[0], bp_pts[1]], bounds=BOUNDS))
    d.label_point(Bp, "B'")
    d.select_objects(g.pick_safe_click_on_circle(c_mb, [B, H, bp_pts[0], bp_pts[1]], bounds=BOUNDS)); d.hide_selected()
    d.construct_segment(B, Bp); d.style(color="green", pattern="solid", weight="medium")

    # Trisect BB' -> G at 2/3 from B!
    _, G = _trisect_segment(d, B, Bp, dy=-120)
    d.label_point(G, "G")

    # Circle(G, 2/3 m_c) meets line AC at C (right of B') -> A = reflect(C, B')!
    d.construct_circle_by_radius(G, mc23_mid); d.style(color="sky", pattern="solid", weight="thin")
    c_gc = g.Circle(G, 2.0 * lmc / 3.0)
    c_pts = g.line_circle_intersect(l_ac, c_gc)
    C = c_pts[0] if c_pts[0][0] > c_pts[1][0] else c_pts[1]
    d.construct_intersection(g.pick_safe_click_on_line(l_ac, [H, Hdir, Bp, c_pts[0], c_pts[1]], bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_gc, [G, Bp, c_pts[0], c_pts[1]], bounds=BOUNDS))
    d.label_point(C, "C")
    d.select_objects(g.pick_safe_click_on_circle(c_gc, [G, Bp, c_pts[0], c_pts[1]], bounds=BOUNDS)); d.hide_selected()

    A = r.reflect_point_across_point(d, C, Bp, label="A")
    for U, V in [(A, B), (B, C), (C, A)]:
        d.construct_segment(U, V); d.style(color="blue", pattern="solid", weight="thick")
    Cp = g.midpoint(A, B); d.construct_midpoint(Cp, "C'")
    d.construct_segment(C, Cp); d.style(color="green", pattern="solid", weight="medium")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s105_ex01.png")
    d.drag_vertex(hb2, [(580, 210), (495, 210), (540, 210)], step_dur=0.55)
    d.finish_problem("sketches/ch03/s105_ex01_mb_mc_hb.gsp")


def build_s105_02(d: GSPDriver) -> None:
    """§105 Ex. 2: Construct triangle ABC given b, c, m_b."""
    d.begin_problem("videos/ch03_s105_ex02_b_c_mb.mp4")
    b1, b2, b_mid, lb = r.add_given_segment(d, (210, 220), (750, 220), labels=("b1", "b2"))   # b = 540
    c1, c2, c_mid, lc = r.add_given_segment(d, (210, 290), (630, 290), labels=("c1", "c2"))   # c = 420
    m1, m2, m_mid, lmb = r.add_given_segment(d, (210, 360), (600, 360), labels=("m1", "m2"))  # m_b = 390

    A = (740, 980)
    Adir = (1580, 980)
    d.add_point(A, "A"); d.add_point(Adir)
    d.construct_ray(A, Adir); d.style(color="sky", pattern="solid", weight="thin")
    C = r.lay_off_on_ray(d, A, Adir, b_mid, lb, label="C", hide_ray=True, hide_dir_pt=True, ray_already_exists=True)
    d.construct_segment(A, C); d.style(color="blue", pattern="solid", weight="thick")
    Bp = g.midpoint(A, C)
    d.construct_midpoint(Bp, "B'")

    d.construct_circle_by_radius(A, c_mid); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_circle_by_radius(Bp, m_mid); d.style(color="green", pattern="solid", weight="medium")
    ca, cbp = g.Circle(A, lc), g.Circle(Bp, lmb)
    b_pts = g.circle_circle_intersect(ca, cbp)
    B = b_pts[0] if b_pts[0][1] < b_pts[1][1] else b_pts[1]
    d.construct_intersection(
        g.pick_safe_click_on_circle(ca, [A, C, Bp, b_pts[0], b_pts[1]], bounds=BOUNDS),
        g.pick_safe_click_on_circle(cbp, [A, C, Bp, b_pts[0], b_pts[1]], bounds=BOUNDS),
    )
    d.label_point(B, "B")
    d.construct_segment(A, B); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_segment(B, C); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_segment(B, Bp); d.style(color="green", pattern="solid", weight="medium")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s105_ex02.png")
    d.drag_vertex(m2, [(645, 360), (555, 360), (600, 360)], step_dur=0.55)
    d.finish_problem("sketches/ch03/s105_ex02_b_c_mb.gsp")


def build_s105_03(d: GSPDriver) -> None:
    """§105 Ex. 3: Construct triangle ABC given a, A, m_b."""
    d.begin_problem("videos/ch03_s105_ex03_a_A_mb.mp4")
    a1, a2, a_mid, la = r.add_given_segment(d, (210, 220), (650, 220), labels=("a1", "a2"))   # a = 440
    m1, m2, m_mid, lmb = r.add_given_segment(d, (210, 290), (600, 290), labels=("m1", "m2"))  # m_b = 390
    vA, ag1, ag2 = r.add_given_angle(d, (230, 500), len_ray=150.0, deg1=0.0, deg2=-56.0, label="A0")

    B = (940, 1040)
    Bdir = (1600, 1040)
    d.add_point(B, "B"); d.add_point(Bdir)
    d.construct_ray(B, Bdir); d.style(color="sky", pattern="solid", weight="thin")
    C = r.lay_off_on_ray(d, B, Bdir, a_mid, la, label="C", hide_ray=True, hide_dir_pt=True, ray_already_exists=True)
    d.construct_segment(B, C); d.style(color="blue", pattern="solid", weight="thick")

    # Circumcircle (O, R) subtending angle A on chord BC
    l_tan = r.copy_angle_to_ray(d, vA, ag1, ag2, B, C, same_orientation=False, ray_dst_exists=True)
    d.style(color="sky", pattern="solid", weight="thin")
    d.construct_perp(B, g.pick_safe_click_on_line(l_tan, [B, C], bounds=BOUNDS)); d.style(color="sky", pattern="solid", weight="thin")
    l_bo = g.perp_line(B, l_tan)
    M = g.midpoint(B, C); d.construct_midpoint(M)
    d.construct_perp(M, g.lerp(B, C, 0.25)); d.style(color="sky", pattern="solid", weight="thin")
    pb = g.perp_line(M, g.Line(B, C))
    O = g.line_line_intersect(l_bo, pb)
    R = g.dist(O, B)
    d.construct_intersection(g.pick_safe_click_on_line(l_bo, [B, C, M, O], bounds=BOUNDS),
                             g.pick_safe_click_on_line(pb, [B, C, M, O], bounds=BOUNDS), "O")
    d.construct_circle(O, B); d.style(color="purple", pattern="solid", weight="medium")
    c_o = g.Circle(O, R)

    # Homothetic circle H(C, 1/2)(O, R): center N = mid(C, O), passes through C -> meets circle(B, m_b) at B'!
    d.construct_segment(C, O); d.style(color="sky", pattern="solid", weight="thin")
    N = g.midpoint(C, O)
    d.construct_midpoint(N, "N")
    d.construct_circle(N, C); d.style(color="green", pattern="solid", weight="medium")
    c_n = g.Circle(N, R / 2.0)

    d.construct_circle_by_radius(B, m_mid); d.style(color="sky", pattern="solid", weight="thin")
    c_mb = g.Circle(B, lmb)
    bp_pts = g.circle_circle_intersect(c_n, c_mb)
    Bp = bp_pts[0] if bp_pts[0][1] < bp_pts[1][1] else bp_pts[1]
    d.construct_intersection(g.pick_safe_click_on_circle(c_n, [O, B, C, N, bp_pts[0], bp_pts[1]], bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_mb, [O, B, C, N, bp_pts[0], bp_pts[1]], bounds=BOUNDS))
    d.label_point(Bp, "B'")
    d.select_objects(g.pick_safe_click_on_circle(c_mb, [O, B, C, N, bp_pts[0], bp_pts[1]], bounds=BOUNDS)); d.hide_selected()

    # Line CB' meets (O, R) at A!
    d.construct_line(C, Bp); d.style(color="sky", pattern="solid", weight="thin")
    l_cb = g.Line(C, Bp)
    a_pts = g.line_circle_intersect(l_cb, c_o)
    A = a_pts[0] if g.dist(a_pts[0], C) > g.dist(a_pts[1], C) else a_pts[1]
    d.construct_intersection(g.pick_safe_click_on_line(l_cb, [O, B, C, Bp, A], bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_o, [O, B, C, Bp, A], bounds=BOUNDS))
    d.label_point(A, "A")
    d.construct_segment(A, B); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_segment(A, C); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_segment(B, Bp); d.style(color="green", pattern="solid", weight="medium")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s105_ex03.png")
    d.drag_vertex(m2, [(640, 290), (555, 290), (600, 290)], step_dur=0.55)
    d.finish_problem("sketches/ch03/s105_ex03_a_A_mb.gsp")


def build_s105_04(d: GSPDriver) -> None:
    """§105 Ex. 4: Construct triangle ABC given a, h_a, and ratio m_b : m_c."""
    d.begin_problem("videos/ch03_s105_ex04_a_ha_ratio_mb_mc.mp4")
    # Place BC = a = 320; G lies on parallel at height h_a/3 = 120 AND on Apollonius circle of (B,C) for ratio p:q = 240:120!
    a1, a2, a_mid, la = r.add_given_segment(d, (210, 200), (530, 200), labels=("a1", "a2"))
    h1, h2, h_mid, lh = r.add_given_segment(d, (210, 270), (570, 270), labels=("h1", "h2"))  # h_a = 360 -> h_a/3 = 120
    p1, p2, p_mid, lp = r.add_given_segment(d, (210, 340), (450, 340), labels=("p1", "p2"))  # p = 240
    q1, q2, q_mid, lq = r.add_given_segment(d, (210, 410), (330, 410), labels=("q1", "q2"))  # q = 120

    th1, _ = _trisect_segment(d, h1, h2, dy=65)
    d.construct_segment(h1, th1); d.style(color="green", pattern="solid", weight="medium")
    h3_mid = g.midpoint(h1, th1)

    B = (780, 1020)
    Bdir = (1500, 1020)
    d.add_point(B, "B"); d.add_point(Bdir)
    d.construct_ray(B, Bdir); d.style(color="sky", pattern="solid", weight="thin")
    C = r.lay_off_on_ray(d, B, Bdir, a_mid, la, label="C", hide_ray=True, hide_dir_pt=True, ray_already_exists=True)
    d.construct_segment(B, C); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_line(B, C); d.style(color="sky", pattern="solid", weight="thin")
    l_bc = g.Line(B, C)

    # Parallel to BC at height h_a/3
    d.construct_perp(B, g.lerp(B, C, 0.35)); d.style(color="sky", pattern="solid", weight="thin")
    l_bp = g.perp_line(B, l_bc)
    H3 = (B[0], B[1] - lh / 3.0)
    d.construct_circle_by_radius(B, h3_mid); d.style(color="sky", pattern="solid", weight="thin")
    c_h3 = g.Circle(B, lh / 3.0)
    d.construct_intersection(g.pick_safe_click_on_line(l_bp, [B, C, H3], bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_h3, [B, C, H3], bounds=BOUNDS))
    d.select_objects(g.pick_safe_click_on_circle(c_h3, [B, C, H3], bounds=BOUNDS)); d.hide_selected()
    d.construct_parallel(H3, g.lerp(B, C, 0.35)); d.style(color="green", pattern="solid", weight="medium")
    l_g = g.parallel_line(H3, l_bc)

    # Apollonius circle of B, C for ratio p : q (internal U & external U' via parallel segments p at B, ±q at C!)
    # Perp at B (up p) -> Bp; perp at C (down q -> Cd for internal U, up q -> Cu for external U')!
    Bp = (B[0], B[1] - lp)
    d.construct_circle_by_radius(B, p_mid); d.style(color="sky", pattern="solid", weight="thin")
    c_p = g.Circle(B, lp)
    d.construct_intersection(g.pick_safe_click_on_line(l_bp, [B, C, H3, Bp], bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_p, [B, C, H3, Bp], bounds=BOUNDS))
    d.select_objects(g.pick_safe_click_on_circle(c_p, [B, C, H3, Bp], bounds=BOUNDS)); d.hide_selected()

    d.construct_perp(C, g.lerp(B, C, 0.65)); d.style(color="sky", pattern="solid", weight="thin")
    l_cp = g.perp_line(C, l_bc)
    Cu = (C[0], C[1] - lq)
    Cd = (C[0], C[1] + lq)
    d.construct_circle_by_radius(C, q_mid); d.style(color="sky", pattern="solid", weight="thin")
    c_q = g.Circle(C, lq)
    d.construct_intersection(g.pick_safe_click_on_line(l_cp, [B, C, Cu, Cd], bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_q, [B, C, Cu, Cd], bounds=BOUNDS))
    d.select_objects(g.pick_safe_click_on_circle(c_q, [B, C, Cu, Cd], bounds=BOUNDS)); d.hide_selected()

    # Line Bp-Cd meets BC at U; line Bp-Cu meets BC at U'!
    d.construct_line(Bp, Cd); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_line(Bp, Cu); d.style(color="sky", pattern="solid", weight="thin")
    U = g.line_line_intersect(g.Line(Bp, Cd), l_bc)
    Up = g.line_line_intersect(g.Line(Bp, Cu), l_bc)
    d.construct_intersection(g.midpoint(Bp, U), g.lerp(B, U, 0.5), "U")
    d.construct_intersection(g.midpoint(Cu, Up), g.lerp(C, Up, 0.5), "U'")

    # Circle on diameter UU' is the Apollonius circle -> meets l_g at G!
    d.construct_segment(U, Up); d.style(color="sky", pattern="solid", weight="thin")
    K = g.midpoint(U, Up); d.construct_midpoint(K)
    d.construct_circle(K, U); d.style(color="purple", pattern="solid", weight="medium")
    c_ap = g.Circle(K, g.dist(K, U))
    g_pts = g.line_circle_intersect(l_g, c_ap)
    G = g_pts[0] if g_pts[0][0] < g_pts[1][0] else g_pts[1]
    d.construct_intersection(g.pick_safe_click_on_line(l_g, [H3, g_pts[0], g_pts[1]], bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_ap, [K, U, Up, g_pts[0], g_pts[1]], bounds=BOUNDS))
    d.label_point(G, "G")

    Ap = g.midpoint(B, C); d.construct_midpoint(Ap, "A'")
    A = _extend_twice(d, Ap, G, label="A")
    d.construct_segment(A, B); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_segment(A, C); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_segment(A, Ap); d.style(color="green", pattern="solid", weight="thin")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s105_ex04.png")
    d.drag_vertex(q2, [(390, 410), (330, 410), (360, 410)], step_dur=0.55)
    d.finish_problem("sketches/ch03/s105_ex04_a_ha_ratio_mb_mc.gsp")


def build_s105_05(d: GSPDriver) -> None:
    """§105 Ex. 5: Harmonic conjugate L of centroid G wrt A, A' satisfies LA' = A'A."""
    d.begin_problem("videos/ch03_s105_ex05_harmonic_conjugate_centroid.mp4")
    A, B, C = (960, 260), (580, 780), (1440, 740)
    d.add_point(A, "A"); d.add_point(B, "B"); d.add_point(C, "C")
    for U, V in [(A, B), (B, C), (C, A)]:
        d.construct_segment(U, V); d.style(color="blue", pattern="solid", weight="thick")
    G, Ap, Bp, Cp = _construct_centroid(d, A, B, C)
    # Construct L by pure harmonic quadrangle (BC, B'C' || BC -> join B to B'? Even better: reflect A across A' -> L, AND show complete quadrangle C'B'BC!)
    # Notice in trapezoid B'C'BC (B'C' || BC), diagonals BB' and CC' meet at G, and non-parallel sides AB, AC meet at A;
    # Wait: the parallel to BC through A meets B'C' at infinity, while L = reflect(A, A') satisfies BL || AC and CL || AB!
    L = r.reflect_point_across_point(d, A, Ap, label="L")
    d.construct_segment(A, L); d.style(color="red", pattern="solid", weight="thick")
    d.construct_segment(B, L); d.style(color="purple", pattern="solid", weight="medium")
    d.construct_segment(C, L); d.style(color="purple", pattern="solid", weight="medium")
    d.construct_circle(Ap, A); d.style(color="green", pattern="solid", weight="thin")  # passes through L!

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s105_ex05.png")
    d.drag_vertex(A, [(1120, 260), (820, 310), (960, 260)], step_dur=0.55)
    d.finish_problem("sketches/ch03/s105_ex05_harmonic_conjugate_centroid.gsp")


def build_s105_06(d: GSPDriver) -> None:
    """§105 Ex. 6: Construct triangle ABC given centroid G, vertex A, and side lines AB, AC."""
    d.begin_problem("videos/ch03_s105_ex06_given_G_A_side_lines.mp4")
    A = (960, 240)
    L1, L2 = (600, 920), (1440, 860)
    G = (1000, 580)
    d.add_point(A, "A"); d.add_point(L1); d.add_point(L2); d.add_point(G, "G")
    d.construct_line(A, L1); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_line(A, L2); d.style(color="sky", pattern="solid", weight="thin")
    l1, l2 = g.Line(A, L1), g.Line(A, L2)

    # A' = midpoint(G, K) where AG = 2 GA' -> mid(A, G) reflected across G gives A', and reflect(A, A') gives K!
    d.construct_segment(A, G); d.style(color="green", pattern="solid", weight="medium")
    M = g.midpoint(A, G); d.construct_midpoint(M)
    Ap = r.reflect_point_across_point(d, M, G, label="A'")
    K = r.reflect_point_across_point(d, A, Ap, label="K")

    # Parallel to l1 through K meets l2 at C; parallel to l2 through K meets l1 at B!
    d.construct_parallel(K, g.lerp(A, L1, 0.45)); d.style(color="purple", pattern="solid", weight="medium")
    d.construct_parallel(K, g.lerp(A, L2, 0.45)); d.style(color="purple", pattern="solid", weight="medium")
    p1 = g.parallel_line(K, l1)
    p2 = g.parallel_line(K, l2)
    C = g.line_line_intersect(p1, l2)
    B = g.line_line_intersect(p2, l1)
    avoid = [A, L1, L2, G, M, Ap, K, B, C]
    d.construct_intersection(g.pick_safe_click_on_line(p1, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_line(l2, avoid, bounds=BOUNDS), "C")
    d.construct_intersection(g.pick_safe_click_on_line(p2, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_line(l1, avoid, bounds=BOUNDS), "B")
    for U, V in [(A, B), (B, C), (C, A)]:
        d.construct_segment(U, V); d.style(color="blue", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s105_ex06.png")
    d.drag_vertex(G, [(1070, 550), (930, 610), (1000, 580)], step_dur=0.55)
    d.finish_problem("sketches/ch03/s105_ex06_given_G_A_side_lines.gsp")


def build_s105_07(d: GSPDriver) -> None:
    """§105 Ex. 7: Locus of centroid G of variable triangle ABC with fixed base BC and fixed circumcircle."""
    d.begin_problem("videos/ch03_s105_ex07_locus_centroid_fixed_base_circumcircle.mp4")
    O = (1020, 760)
    R = 340.0
    Rpt = (O[0] + R, O[1])
    d.add_point(O, "O"); d.add_point(Rpt)
    d.construct_circle(O, Rpt); d.style(color="purple", pattern="solid", weight="medium")
    c_o = g.Circle(O, R)

    B = c_o.point_at_angle(142.0)
    C = c_o.point_at_angle(38.0)
    A = c_o.point_at_angle(-112.0)
    d.add_point(B, "B"); d.add_point(C, "C"); d.add_point(A, "A")
    for U, V in [(A, B), (B, C), (C, A)]:
        d.construct_segment(U, V); d.style(color="blue", pattern="solid", weight="thick")
    G, Ap, Bp, Cp = _construct_centroid(d, A, B, C)

    # Dynamic locus of G as A moves around circle (O, R) -> homothetic circle H(A', 1/3)(O, R)!
    d.select_objects(G, A)
    d.construct("locus")
    d.style(color="red", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s105_ex07.png")
    d.drag_vertex(A, [c_o.point_at_angle(-45.0), c_o.point_at_angle(-155.0), A], step_dur=0.6)
    d.finish_problem("sketches/ch03/s105_ex07_locus_centroid_fixed_base_circumcircle.gsp")


def build_s105_08(d: GSPDriver) -> None:
    """§105 Ex. 8: Complementary triangle A'B'C' and anticomplementary triangle A''B''C'' are homothetic (G, 1:4)."""
    d.begin_problem("videos/ch03_s105_ex08_complementary_anticomplementary_homothecy.mp4")
    A, B, C = (980, 560), (780, 920), (1260, 890)
    d.add_point(A, "A"); d.add_point(B, "B"); d.add_point(C, "C")
    for U, V in [(A, B), (B, C), (C, A)]:
        d.construct_segment(U, V); d.style(color="blue", pattern="solid", weight="thick")
    G, Ap, Bp, Cp = _construct_centroid(d, A, B, C)

    # Complementary triangle A'B'C' (green)
    for U, V in [(Ap, Bp), (Bp, Cp), (Cp, Ap)]:
        d.construct_segment(U, V); d.style(color="green", pattern="solid", weight="thick")

    # Anticomplementary triangle A''B''C'' via parallels through A, B, C to opposite sides!
    d.construct_parallel(A, g.lerp(B, C, 0.3)); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_parallel(B, g.lerp(C, A, 0.3)); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_parallel(C, g.lerp(A, B, 0.3)); d.style(color="sky", pattern="solid", weight="thin")
    la = g.parallel_line(A, g.Line(B, C))
    lb = g.parallel_line(B, g.Line(C, A))
    lc = g.parallel_line(C, g.Line(A, B))
    App = g.line_line_intersect(lb, lc)
    Bpp = g.line_line_intersect(lc, la)
    Cpp = g.line_line_intersect(la, lb)
    avoid = [A, B, C, Ap, Bp, Cp, G, App, Bpp, Cpp]
    d.construct_intersection(g.pick_safe_click_on_line(lb, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_line(lc, avoid, bounds=BOUNDS), "A''")
    d.construct_intersection(g.pick_safe_click_on_line(lc, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_line(la, avoid, bounds=BOUNDS), "B''")
    d.construct_intersection(g.pick_safe_click_on_line(la, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_line(lb, avoid, bounds=BOUNDS), "C''")
    for U, V in [(App, Bpp), (Bpp, Cpp), (Cpp, App)]:
        d.construct_segment(U, V); d.style(color="purple", pattern="solid", weight="thick")
    # Homothecy rays A'-G-A'', B'-G-B'', C'-G-C''
    for U, V in [(Ap, App), (Bp, Bpp), (Cp, Cpp)]:
        d.construct_segment(U, V); d.style(color="red", pattern="solid", weight="thin")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s105_ex08.png")
    d.drag_vertex(A, [(1060, 540), (900, 600), (980, 560)], step_dur=0.55)
    d.finish_problem("sketches/ch03/s105_ex08_complementary_anticomplementary_homothecy.gsp")


def build_s105_09(d: GSPDriver) -> None:
    """§105 Ex. 9: Centroids of the 4 sub-triangles of a quadrilateral form a homothetic quad (center O, ratio -1:3)."""
    d.begin_problem("videos/ch03_s105_ex09_quad_four_centroids_homothecy.mp4")
    A, B, C, D = (620, 420), (1440, 360), (1540, 1040), (560, 1100)
    d.add_point(A, "A"); d.add_point(B, "B"); d.add_point(C, "C"); d.add_point(D, "D")
    for U, V in [(A, B), (B, C), (C, D), (D, A)]:
        d.construct_segment(U, V); d.style(color="blue", pattern="solid", weight="thick")
    # Diagonals AC, BD (thin)
    d.construct_segment(A, C); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_segment(B, D); d.style(color="sky", pattern="solid", weight="thin")

    # Midpoints of all 4 sides + 2 diagonals -> 4 centroids!
    Mab, Mbc, Mcd, Mda = g.midpoint(A, B), g.midpoint(B, C), g.midpoint(C, D), g.midpoint(D, A)
    d.construct_midpoint(Mab); d.construct_midpoint(Mbc); d.construct_midpoint(Mcd); d.construct_midpoint(Mda)

    # G_A = centroid(B, C, D) = (B-Mcd) n (D-Mbc)
    d.construct_segment(B, Mcd); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_segment(D, Mbc); d.style(color="sky", pattern="solid", weight="thin")
    Ga = g.centroid(B, C, D)
    d.construct_intersection(g.lerp(B, Ga, 0.5), g.lerp(D, Ga, 0.5), "Ga")

    # G_B = centroid(C, D, A) = (C-Mda) n (A-Mcd)
    d.construct_segment(C, Mda); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_segment(A, Mcd); d.style(color="sky", pattern="solid", weight="thin")
    Gb = g.centroid(C, D, A)
    d.construct_intersection(g.lerp(C, Gb, 0.5), g.lerp(A, Gb, 0.5), "Gb")

    # G_C = centroid(D, A, B) = (D-Mab) n (B-Mda)
    d.construct_segment(D, Mab); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_segment(B, Mda); d.style(color="sky", pattern="solid", weight="thin")
    Gc = g.centroid(D, A, B)
    d.construct_intersection(g.lerp(D, Gc, 0.5), g.lerp(B, Gc, 0.5), "Gc")

    # G_D = centroid(A, B, C) = (A-Mbc) n (C-Mab)
    d.construct_segment(A, Mbc); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_segment(C, Mab); d.style(color="sky", pattern="solid", weight="thin")
    Gd = g.centroid(A, B, C)
    d.construct_intersection(g.lerp(A, Gd, 0.5), g.lerp(C, Gd, 0.5), "Gd")

    # Centroid quad Ga-Gb-Gc-Gd (thick red) + concurrent homothecy rays A-Ga, B-Gb, C-Gc, D-Gd!
    for U, V in [(Ga, Gb), (Gb, Gc), (Gc, Gd), (Gd, Ga)]:
        d.construct_segment(U, V); d.style(color="red", pattern="solid", weight="thick")
    for U, V in [(A, Ga), (B, Gb), (C, Gc), (D, Gd)]:
        d.construct_segment(U, V); d.style(color="green", pattern="solid", weight="medium")
    O = ((A[0] + B[0] + C[0] + D[0]) / 4.0, (A[1] + B[1] + C[1] + D[1]) / 4.0)
    d.construct_intersection(g.lerp(A, O, 0.5), g.lerp(B, O, 0.5), "O")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s105_ex09.png")
    d.drag_vertex(B, [(1520, 440), (1320, 290), (1440, 360)], step_dur=0.55)
    d.finish_problem("sketches/ch03/s105_ex09_quad_four_centroids_homothecy.gsp")


def build_s105_10(d: GSPDriver) -> None:
    """§105 Ex. 10: Perps from midpoints of sides of pedal triangle of P onto sides of ABC are concurrent."""
    d.begin_problem("videos/ch03_s105_ex10_pedal_midpoints_perps_concurrent.mp4")
    A, B, C = (960, 260), (540, 1120), (1500, 1080)
    P = (1040, 740)
    d.add_point(A, "A"); d.add_point(B, "B"); d.add_point(C, "C"); d.add_point(P, "P")
    for U, V in [(A, B), (B, C), (C, A)]:
        d.construct_segment(U, V); d.style(color="blue", pattern="solid", weight="thick")

    # Pedal triangle A'B'C' of P
    Ap = g.Line(B, C).project(P)
    Bp = g.Line(C, A).project(P)
    Cp = g.Line(A, B).project(P)
    for (U, V, ft, lbl) in [(B, C, Ap, "A'"), (C, A, Bp, "B'"), (A, B, Cp, "C'")]:
        d.construct_perp(P, g.lerp(U, V, 0.3)); d.style(color="sky", pattern="solid", weight="thin")
        d.construct_intersection(g.midpoint(P, ft), g.lerp(U, V, 0.3), lbl)
        d.construct_segment(P, ft); d.style(color="sky", pattern="solid", weight="thin")
    for U, V in [(Ap, Bp), (Bp, Cp), (Cp, Ap)]:
        d.construct_segment(U, V); d.style(color="green", pattern="solid", weight="medium")

    # Midpoints A'', B'', C'' of B'C', C'A', A'B' -> perps to BC, CA, AB concur at Q!
    App, Bpp, Cpp = g.midpoint(Bp, Cp), g.midpoint(Cp, Ap), g.midpoint(Ap, Bp)
    d.construct_midpoint(App, "A''"); d.construct_midpoint(Bpp, "B''"); d.construct_midpoint(Cpp, "C''")
    d.construct_perp(App, g.lerp(B, C, 0.2)); d.style(color="red", pattern="solid", weight="medium")
    d.construct_perp(Bpp, g.lerp(C, A, 0.2)); d.style(color="red", pattern="solid", weight="medium")
    d.construct_perp(Cpp, g.lerp(A, B, 0.2)); d.style(color="red", pattern="solid", weight="medium")
    la = g.perp_line(App, g.Line(B, C))
    lb = g.perp_line(Bpp, g.Line(C, A))
    Q = g.line_line_intersect(la, lb)
    d.construct_intersection(g.midpoint(App, Q), g.midpoint(Bpp, Q), "Q")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s105_ex10.png")
    d.drag_vertex(P, [(1140, 820), (880, 790), (1040, 740)], step_dur=0.55)
    d.finish_problem("sketches/ch03/s105_ex10_pedal_midpoints_perps_concurrent.gsp")


def build_s105_11(d: GSPDriver) -> None:
    """§105 Ex. 11: Isotomic points K, K' on BC; K'' = AK n B'C' => K'K'' passes through G with K'G:GK'' = 2:1."""
    d.begin_problem("videos/ch03_s105_ex11_isotomic_line_through_centroid.mp4")
    A, B, C = (940, 290), (540, 1100), (1520, 1080)
    d.add_point(A, "A"); d.add_point(B, "B"); d.add_point(C, "C")
    for U, V in [(A, B), (B, C), (C, A)]:
        d.construct_segment(U, V); d.style(color="blue", pattern="solid", weight="thick")
    G, Ap, Bp, Cp = _construct_centroid(d, A, B, C)
    d.construct_segment(Bp, Cp); d.style(color="green", pattern="solid", weight="medium")

    # Movable K on BC -> isotomic K' = reflect(K, A') -> K'' = AK n B'C' -> segment K'K'' passes right through G!
    K = g.lerp(B, C, 0.28)
    d.add_point(K, "K")
    Kp = r.reflect_point_across_point(d, K, Ap, label="K'")
    d.construct_segment(A, K); d.style(color="purple", pattern="solid", weight="medium")
    Kpp = g.midpoint(A, K)
    d.construct_intersection(g.lerp(A, Kpp, 0.5), g.lerp(Cp, Kpp, 0.5), "K''")
    d.construct_segment(Kp, Kpp); d.style(color="red", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s105_ex11.png")
    d.drag_vertex(K, [g.lerp(B, C, 0.14), g.lerp(B, C, 0.42), K], step_dur=0.55)
    d.finish_problem("sketches/ch03/s105_ex11_isotomic_line_through_centroid.gsp")


def build_s105_12(d: GSPDriver) -> None:
    """§105 Ex. 12: Isotomic pairs L,L' on AC and M,M' on AB -> triangles AL'M' and A'L''M'' are inversely homothetic (G, -2:1)."""
    d.begin_problem("videos/ch03_s105_ex12_isotomic_inversely_homothetic_triangles.mp4")
    A, B, C = (960, 270), (540, 1120), (1520, 1080)
    d.add_point(A, "A"); d.add_point(B, "B"); d.add_point(C, "C")
    for U, V in [(A, B), (B, C), (C, A)]:
        d.construct_segment(U, V); d.style(color="blue", pattern="solid", weight="thick")
    G, Ap, Bp, Cp = _construct_centroid(d, A, B, C)
    for U, V in [(Ap, Bp), (Bp, Cp), (Cp, Ap)]:
        d.construct_segment(U, V); d.style(color="green", pattern="solid", weight="medium")

    # Movable L on AC, M on AB -> isotomic L', M' -> L'' = BL n A'C', M'' = CM n A'B'!
    L = g.lerp(A, C, 0.30)
    M = g.lerp(A, B, 0.26)
    d.add_point(L, "L"); d.add_point(M, "M")
    Lp = r.reflect_point_across_point(d, L, Bp, label="L'")
    Mp = r.reflect_point_across_point(d, M, Cp, label="M'")
    d.construct_segment(B, L); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_segment(C, M); d.style(color="sky", pattern="solid", weight="thin")
    Lpp = g.midpoint(B, L)
    Mpp = g.midpoint(C, M)
    d.construct_intersection(g.lerp(B, Lpp, 0.5), g.lerp(Ap, Lpp, 0.5), "L''")
    d.construct_intersection(g.lerp(C, Mpp, 0.5), g.lerp(Ap, Mpp, 0.5), "M''")

    # Draw triangle AL'M' (red) and inversely homothetic triangle A'L''M'' (purple) + rays L'L'', M'M'' through G!
    for U, V in [(A, Lp), (Lp, Mp), (Mp, A)]:
        d.construct_segment(U, V); d.style(color="red", pattern="solid", weight="thick")
    for U, V in [(Ap, Lpp), (Lpp, Mpp), (Mpp, Ap)]:
        d.construct_segment(U, V); d.style(color="purple", pattern="solid", weight="thick")
    d.construct_segment(Lp, Lpp); d.style(color="green", pattern="solid", weight="thin")
    d.construct_segment(Mp, Mpp); d.style(color="green", pattern="solid", weight="thin")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s105_ex12.png")
    d.drag_vertex(L, [g.lerp(A, C, 0.16), g.lerp(A, C, 0.44), L], step_dur=0.55)
    d.finish_problem("sketches/ch03/s105_ex12_isotomic_inversely_homothetic_triangles.gsp")


def build_s105_13(d: GSPDriver) -> None:
    """§105 Ex. 13: Construct triangle ABC given A, b + c, m_c (via homothecy centered at D!)."""
    d.begin_problem("videos/ch03_s105_ex13_A_b_plus_c_mc.mp4")
    # b+c = 620, m_c = 420, A = 64 deg -> A/2 = 32 deg!
    s1, s2, s_mid, ls = r.add_given_segment(d, (210, 220), (830, 220), labels=("s1", "s2"))
    m1, m2, m_mid, lmc = r.add_given_segment(d, (210, 290), (630, 290), labels=("m1", "m2"))
    vA, ag1, ag2 = r.add_given_angle(d, (230, 520), len_ray=150.0, deg1=0.0, deg2=-64.0, label="A0")

    # Bisect angle A -> half-angle A/2!
    d.construct_angle_bisector(ag1, vA, ag2); d.style(color="sky", pattern="solid", weight="thin")
    bx, by = g.Line(vA, g.midpoint(ag1, ag2)).direction()
    Ub = (vA[0] + bx * 150.0, vA[1] + by * 150.0)
    d.add_point(Ub)

    # Place segment DC = b + c horizontally at bottom (D=(560, 1140), C=(1180, 1140))
    D = (560, 1140)
    Ddir = (1400, 1140)
    d.add_point(D, "D"); d.add_point(Ddir)
    d.construct_ray(D, Ddir); d.style(color="sky", pattern="solid", weight="thin")
    C = r.lay_off_on_ray(d, D, Ddir, s_mid, ls, label="C", hide_ray=True, hide_dir_pt=True, ray_already_exists=True)
    d.construct_segment(D, C); d.style(color="sky", pattern="solid", weight="thin")

    # Ray l_B from D upward-right at angle A/2 (since DA=AB => angle ADB = A/2)!
    l_B = r.copy_angle_to_ray(d, vA, ag1, Ub, D, C, same_orientation=True, ray_dst_exists=True)
    d.style(color="sky", pattern="solid", weight="thin")

    # Auxiliary trial A0 on DC (at dist 280 from D) -> circle(A0, D) meets l_B at B0 -> midpoint C0' of A0B0!
    A0 = (D[0] + 280.0, D[1])
    d.add_point(A0, "A0")
    d.construct_circle(A0, D); d.style(color="sky", pattern="solid", weight="thin")
    c_a0 = g.Circle(A0, 280.0)
    b0_pts = g.line_circle_intersect(l_B, c_a0)
    B0 = b0_pts[0] if g.dist(b0_pts[0], D) > g.dist(b0_pts[1], D) else b0_pts[1]
    d.construct_intersection(g.pick_safe_click_on_line(l_B, [D, b0_pts[0], b0_pts[1]], bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_a0, [D, A0, b0_pts[0], b0_pts[1]], bounds=BOUNDS))
    d.label_point(B0, "B0")
    d.select_objects(g.pick_safe_click_on_circle(c_a0, [D, A0, b0_pts[0], b0_pts[1]], bounds=BOUNDS)); d.hide_selected()
    d.construct_segment(A0, B0); d.style(color="sky", pattern="solid", weight="thin")
    Cp0 = g.midpoint(A0, B0); d.construct_midpoint(Cp0, "C0'")

    # Homothecy ray D -> C0' meets circle(C, m_c) at true midpoint C'!
    d.construct_ray(D, Cp0); d.style(color="green", pattern="solid", weight="medium")
    l_hom = g.Line(D, Cp0)
    d.construct_circle_by_radius(C, m_mid); d.style(color="purple", pattern="solid", weight="medium")
    c_mc = g.Circle(C, lmc)
    cp_pts = g.line_circle_intersect(l_hom, c_mc)
    Cp = cp_pts[0] if cp_pts[0][0] > cp_pts[1][0] else cp_pts[1]
    d.construct_intersection(g.pick_safe_click_on_line(l_hom, [D, Cp0, cp_pts[0], cp_pts[1]], bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_mc, [C, cp_pts[0], cp_pts[1]], bounds=BOUNDS))
    d.label_point(Cp, "C'")

    # Parallel to A0B0 through C' meets DC at A and l_B at B!
    d.construct_parallel(Cp, g.lerp(A0, B0, 0.28)); d.style(color="sky", pattern="solid", weight="thin")
    l_ab = g.parallel_line(Cp, g.Line(A0, B0))
    A = g.line_line_intersect(l_ab, g.Line(D, C))
    B = g.line_line_intersect(l_ab, l_B)
    avoid = [D, C, A0, B0, Cp0, Cp, A, B]
    d.construct_intersection(g.pick_safe_click_on_line(l_ab, avoid, bounds=BOUNDS), g.lerp(A, C, 0.5), "A")
    d.construct_intersection(g.pick_safe_click_on_line(l_ab, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_line(l_B, avoid, bounds=BOUNDS), "B")
    for U, V in [(A, B), (B, C), (C, A)]:
        d.construct_segment(U, V); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_segment(C, Cp); d.style(color="green", pattern="solid", weight="medium")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s105_ex13.png")
    d.drag_vertex(m2, [(670, 290), (590, 290), (630, 290)], step_dur=0.55)
    d.finish_problem("sketches/ch03/s105_ex13_A_b_plus_c_mc.gsp")


# ============================================================================
# §110 (p. 71, Exercises 1–7)
# ============================================================================

def build_s110_01(d: GSPDriver) -> None:
    """§110 Ex. 1: Two points equidistant from G have equal sums of squares of distances to A, B, C."""
    d.begin_problem("videos/ch03_s110_ex01_equidistant_from_centroid_sum_squares.mp4")
    A, B, C = (980, 280), (540, 1100), (1500, 1060)
    d.add_point(A, "A"); d.add_point(B, "B"); d.add_point(C, "C")
    for U, V in [(A, B), (B, C), (C, A)]:
        d.construct_segment(U, V); d.style(color="blue", pattern="solid", weight="thick")
    G, Ap, Bp, Cp = _construct_centroid(d, A, B, C)
    R = 175.0
    M = (G[0] + R * math.cos(math.radians(-30)), G[1] + R * math.sin(math.radians(-30)))
    d.add_point(M, "M")
    d.construct_circle(G, M); d.style(color="purple", pattern="solid", weight="medium")
    c_g = g.Circle(G, R)
    N = c_g.point_at_angle(145.0)
    d.add_point(N, "N")
    for V in (A, B, C):
        d.construct_segment(M, V); d.style(color="red", pattern="solid", weight="medium")
        d.construct_segment(N, V); d.style(color="purple", pattern="solid", weight="medium")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s110_ex01.png")
    d.drag_vertex(N, [c_g.point_at_angle(90.0), c_g.point_at_angle(210.0), N], step_dur=0.6)
    d.finish_problem("sketches/ch03/s110_ex01_equidistant_from_centroid_sum_squares.gsp")


def build_s110_02(d: GSPDriver) -> None:
    """§110 Ex. 2: Construct triangle ABC given a, m_a, b + c (via (b+c)^2 + (b-c)^2 = a^2 + (2m_a)^2!)."""
    d.begin_problem("videos/ch03_s110_ex02_a_ma_b_plus_c.mp4")
    # a = 420, m_a = 310 -> h = sqrt(420^2 + 620^2) = 748.9; b+c = 710 -> b-c = sqrt(748.9^2 - 710^2) = 238.2 -> b=474, c=236!
    a1, a2, a_mid, la = r.add_given_segment(d, (210, 210), (630, 210), labels=("a1", "a2"))
    m1, m2, m_mid, lma = r.add_given_segment(d, (210, 280), (520, 280), labels=("m1", "m2"))
    s1, s2, s_mid, ls = r.add_given_segment(d, (210, 350), (920, 350), labels=("s1", "s2"))

    # Step 1: Right triangle P0-P1-P2 with legs P0P1 = 2*m_a (horizontal) and P0P2 = a (vertical down) -> P1P2 = h!
    P0 = (220, 500)
    Pdir = (960, 500)
    d.add_point(P0); d.add_point(Pdir)
    d.construct_ray(P0, Pdir); d.style(color="sky", pattern="solid", weight="thin")
    Pm = r.lay_off_on_ray(d, P0, Pdir, m_mid, lma, hide_ray=False, hide_dir_pt=False, ray_already_exists=True)
    P1 = r.lay_off_on_ray(d, Pm, Pdir, m_mid, lma, label="P1", hide_ray=True, hide_dir_pt=True, ray_already_exists=True)
    d.construct_segment(P0, P1); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_perp(P0, g.midpoint(P0, Pm)); d.style(color="sky", pattern="solid", weight="thin")
    p_v = g.perp_line(P0, g.Line(P0, P1))
    P2 = (P0[0], P0[1] + la)
    d.construct_circle_by_radius(P0, a_mid); d.style(color="sky", pattern="solid", weight="thin")
    c_a = g.Circle(P0, la)
    d.construct_intersection(g.pick_safe_click_on_line(p_v, [P0, P1, P2], bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_a, [P0, P1, P2], bounds=BOUNDS))
    d.label_point(P2, "P2")
    d.select_objects(g.pick_safe_click_on_circle(c_a, [P0, P1, P2], bounds=BOUNDS)); d.hide_selected()
    d.construct_segment(P1, P2); d.style(color="green", pattern="solid", weight="medium")

    # Step 2: Circle on diameter P1-P2 meets circle(P2, b+c) at W -> P1-W = b - c!
    Mh = g.midpoint(P1, P2); d.construct_midpoint(Mh)
    d.construct_circle(Mh, P1); d.style(color="sky", pattern="solid", weight="thin")
    c_h = g.Circle(Mh, g.dist(P1, P2) / 2.0)
    d.construct_circle_by_radius(P2, s_mid); d.style(color="sky", pattern="solid", weight="thin")
    c_s = g.Circle(P2, ls)
    w_pts = g.circle_circle_intersect(c_h, c_s)
    W = w_pts[0] if w_pts[0][1] > w_pts[1][1] else w_pts[1]
    d.construct_intersection(g.pick_safe_click_on_circle(c_h, [P1, P2, Mh, w_pts[0], w_pts[1]], bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_s, [P1, P2, Mh, w_pts[0], w_pts[1]], bounds=BOUNDS))
    d.label_point(W, "W")
    d.select_objects(g.pick_safe_click_on_circle(c_h, [P1, P2, Mh, w_pts[0], w_pts[1]], bounds=BOUNDS),
                     g.pick_safe_click_on_circle(c_s, [P1, P2, Mh, w_pts[0], w_pts[1]], bounds=BOUNDS))
    d.hide_selected()
    d.construct_segment(P1, W); d.style(color="purple", pattern="solid", weight="medium")
    l_diff = g.dist(P1, W)

    # Step 3: Lay off (b-c) on s1-s2 from s1 -> Q; midpoint R of Q-s2 gives s1-R = b and R-s2 = c!
    d.construct_circle_by_radius(s1, g.midpoint(P1, W)); d.style(color="sky", pattern="solid", weight="thin")
    c_df = g.Circle(s1, l_diff)
    Q = (s1[0] + l_diff, s1[1])
    d.construct_intersection(g.pick_safe_click_on_circle(c_df, [s1, s2, Q], bounds=BOUNDS), g.lerp(Q, s2, 0.5), "Q")
    d.select_objects(g.pick_safe_click_on_circle(c_df, [s1, s2, Q], bounds=BOUNDS)); d.hide_selected()
    d.construct_segment(Q, s2); d.style(color="sky", pattern="solid", weight="thin")
    R = g.midpoint(Q, s2); d.construct_midpoint(R, "R")
    d.construct_segment(s1, R); d.style(color="green", pattern="solid", weight="medium")  # b!
    d.construct_segment(R, s2); d.style(color="purple", pattern="solid", weight="medium") # c!
    lb_c = g.dist(s1, R)
    lc_c = g.dist(R, s2)

    # Step 4: Construct triangle ABC by SSS (a, b, c)!
    B = (1120, 1080)
    Bdir = (1700, 1080)
    d.add_point(B, "B"); d.add_point(Bdir)
    d.construct_ray(B, Bdir); d.style(color="sky", pattern="solid", weight="thin")
    C = r.lay_off_on_ray(d, B, Bdir, a_mid, la, label="C", hide_ray=True, hide_dir_pt=True, ray_already_exists=True)
    d.construct_circle_by_radius(B, g.midpoint(R, s2)); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_circle_by_radius(C, g.lerp(s1, R, 0.22)); d.style(color="sky", pattern="solid", weight="thin")
    cb, cc = g.Circle(B, lc_c), g.Circle(C, lb_c)
    a_pts = g.circle_circle_intersect(cb, cc)
    A = a_pts[0] if a_pts[0][1] < a_pts[1][1] else a_pts[1]
    d.construct_intersection(g.pick_safe_click_on_circle(cb, [B, C, a_pts[0], a_pts[1]], bounds=BOUNDS),
                             g.pick_safe_click_on_circle(cc, [B, C, a_pts[0], a_pts[1]], bounds=BOUNDS))
    d.label_point(A, "A")
    d.select_objects(g.pick_safe_click_on_circle(cb, [B, C, a_pts[0], a_pts[1]], bounds=BOUNDS),
                     g.pick_safe_click_on_circle(cc, [B, C, a_pts[0], a_pts[1]], bounds=BOUNDS))
    d.hide_selected()
    for U, V in [(A, B), (B, C), (C, A)]:
        d.construct_segment(U, V); d.style(color="blue", pattern="solid", weight="thick")
    Ap = g.midpoint(B, C); d.construct_midpoint(Ap, "A'")
    d.construct_segment(A, Ap); d.style(color="green", pattern="solid", weight="medium")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s110_ex02.png")
    d.drag_vertex(s2, [(940, 350), (880, 350), (920, 350)], step_dur=0.55)
    d.finish_problem("sketches/ch03/s110_ex02_a_ma_b_plus_c.gsp")


def build_s110_03(d: GSPDriver) -> None:
    """§110 Ex. 3: Locus of M such that MB^2 + MC^2 = MA^2 (circle centered at K = B+C-A of radius sqrt(2*b*c*cos A))."""
    d.begin_problem("videos/ch03_s110_ex03_locus_MB2_plus_MC2_eq_MA2.mp4")
    # Acute-at-A triangle: A=(740, 360), B=(640, 800), C=(1160, 740) -> K = (1060, 1180)
    # Check 2*B_vec*C_vec = 2*((-100)*(420) + (440)*(380)) = 2*(-42000 + 167200) = 250400 -> rho = 500.4!
    # Shrink slightly so circle(K, rho) fits 100% inside BOUNDS:
    # A=(880, 420), B=(760, 740), C=(1180, 700) -> K=(1060, 1020):
    # B-A=(-120, 320), C-A=(300, 280) -> dot = -36000+89600 = 53600 -> rho = sqrt(107200) = 327.4! (y in [693..1347], x in [733..1387] — PERFECT!)
    A, B, C = (880, 420), (760, 740), (1180, 700)
    d.add_point(A, "A"); d.add_point(B, "B"); d.add_point(C, "C")
    for U, V in [(A, B), (B, C), (C, A)]:
        d.construct_segment(U, V); d.style(color="blue", pattern="solid", weight="thick")

    Ap = g.midpoint(B, C); d.construct_midpoint(Ap, "A'")
    K = r.reflect_point_across_point(d, A, Ap, label="K")
    d.construct_segment(B, K); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_segment(C, K); d.style(color="sky", pattern="solid", weight="thin")

    # Drop altitude BD onto AC -> AD = c*cos(A), so 2*AD*AC = 2bc*cos(A) = rho^2!
    d.construct_perp(B, g.midpoint(A, C)); d.style(color="sky", pattern="solid", weight="thin")
    D = g.Line(A, C).project(B)
    d.construct_intersection(g.midpoint(B, D), g.midpoint(A, C), "D")
    # Reflect A across D -> D2 so AD2 = 2*AD! Circle on diameter D2-C (wait: we want mean prop of AD2 and AC -> reflect C across A -> C2 so D2-A-C2 has segments AD2 and AC2=AC -> semicircle on D2-C2 + perp at A -> rho!)
    D2 = r.reflect_point_across_point(d, A, D, label="D2")
    C2 = r.reflect_point_across_point(d, C, A)
    d.construct_segment(D2, C2); d.style(color="sky", pattern="solid", weight="thin")
    Ms = g.midpoint(D2, C2); d.construct_midpoint(Ms)
    d.construct_circle(Ms, D2); d.style(color="sky", pattern="solid", weight="thin")
    c_s = g.Circle(Ms, g.dist(Ms, D2))
    d.construct_perp(A, g.midpoint(A, C)); d.style(color="sky", pattern="solid", weight="thin")
    p_a = g.perp_line(A, g.Line(A, C))
    r_pts = g.line_circle_intersect(p_a, c_s)
    Rp = r_pts[0] if r_pts[0][1] < r_pts[1][1] else r_pts[1]
    d.construct_intersection(g.pick_safe_click_on_line(p_a, [A, C, D2, C2, r_pts[0], r_pts[1]], bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_s, [A, C, D2, C2, Ms, r_pts[0], r_pts[1]], bounds=BOUNDS))
    d.select_objects(g.pick_safe_click_on_circle(c_s, [A, C, D2, C2, Ms, r_pts[0], r_pts[1]], bounds=BOUNDS)); d.hide_selected()
    d.construct_segment(A, Rp); d.style(color="green", pattern="solid", weight="medium")  # radius rho!

    # Locus circle (K, rho)!
    d.construct_circle_by_radius(K, g.midpoint(A, Rp)); d.style(color="red", pattern="solid", weight="thick")
    c_loc = g.Circle(K, g.dist(A, Rp))
    M = c_loc.point_at_angle(-25.0)
    d.add_point(M, "M")
    for V in (A, B, C):
        d.construct_segment(M, V); d.style(color="purple", pattern="solid", weight="medium")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s110_ex03.png")
    d.drag_vertex(M, [c_loc.point_at_angle(35.0), c_loc.point_at_angle(-90.0), M], step_dur=0.6)
    d.finish_problem("sketches/ch03/s110_ex03_locus_MB2_plus_MC2_eq_MA2.gsp")


def build_s110_04(d: GSPDriver) -> None:
    """§110 Ex. 4: Variable chord PQ subtending right angle at fixed A => locus of midpoint M of PQ is a circle."""
    d.begin_problem("videos/ch03_s110_ex04_right_angle_chord_midpoint_locus.mp4")
    O = (1020, 760)
    R = 350.0
    Rpt = (O[0] + R, O[1])
    A = (880, 680)
    d.add_point(O, "O"); d.add_point(Rpt); d.add_point(A, "A")
    d.construct_circle(O, Rpt); d.style(color="black", pattern="solid", weight="thick")
    c_o = g.Circle(O, R)

    # Movable P on (O, R) -> perp to AP at A meets (O, R) at Q -> midpoint M of PQ -> Locus of M!
    P = c_o.point_at_angle(-125.0)
    d.add_point(P, "P")
    d.construct_segment(A, P); d.style(color="blue", pattern="solid", weight="medium")
    d.construct_perp(A, g.midpoint(A, P)); d.style(color="sky", pattern="solid", weight="thin")
    l_aq = g.perp_line(A, g.Line(A, P))
    q_pts = g.line_circle_intersect(l_aq, c_o)
    Q = q_pts[0] if q_pts[0][0] > q_pts[1][0] else q_pts[1]
    d.construct_intersection(g.pick_safe_click_on_line(l_aq, [A, q_pts[0], q_pts[1]], bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_o, [O, Rpt, P, q_pts[0], q_pts[1]], bounds=BOUNDS))
    d.label_point(Q, "Q")
    d.construct_segment(A, Q); d.style(color="blue", pattern="solid", weight="medium")
    d.construct_segment(P, Q); d.style(color="green", pattern="solid", weight="thick")
    M = g.midpoint(P, Q); d.construct_midpoint(M, "M")

    # Center N of locus circle is midpoint of OA!
    d.construct_segment(O, A); d.style(color="sky", pattern="solid", weight="thin")
    N = g.midpoint(O, A); d.construct_midpoint(N, "N")
    d.select_objects(M, P)
    d.construct("locus")
    d.style(color="red", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s110_ex04.png")
    d.drag_vertex(P, [c_o.point_at_angle(-65.0), c_o.point_at_angle(165.0), P], step_dur=0.6)
    d.finish_problem("sketches/ch03/s110_ex04_right_angle_chord_midpoint_locus.gsp")


def build_s110_05(d: GSPDriver) -> None:
    """§110 Ex. 5: Pedal triangle DEF of centroid G (area = 4 S^3 (a^2+b^2+c^2) / 9 a^2 b^2 c^2)."""
    d.begin_problem("videos/ch03_s110_ex05_centroid_pedal_triangle_area.mp4")
    A, B, C = (960, 280), (540, 1100), (1500, 1060)
    d.add_point(A, "A"); d.add_point(B, "B"); d.add_point(C, "C")
    for U, V in [(A, B), (B, C), (C, A)]:
        d.construct_segment(U, V); d.style(color="blue", pattern="solid", weight="thick")
    G, Ap, Bp, Cp = _construct_centroid(d, A, B, C)

    D = g.Line(B, C).project(G)
    E = g.Line(C, A).project(G)
    F = g.Line(A, B).project(G)
    for (U, V, ft, lbl) in [(B, C, D, "D"), (C, A, E, "E"), (A, B, F, "F")]:
        d.construct_perp(G, g.lerp(U, V, 0.25)); d.style(color="sky", pattern="solid", weight="thin")
        d.construct_intersection(g.midpoint(G, ft), g.lerp(U, V, 0.25), lbl)
        d.construct_segment(G, ft); d.style(color="purple", pattern="solid", weight="medium")
    for U, V in [(D, E), (E, F), (F, D)]:
        d.construct_segment(U, V); d.style(color="red", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s110_ex05.png")
    d.drag_vertex(A, [(1140, 290), (780, 340), (960, 280)], step_dur=0.55)
    d.finish_problem("sketches/ch03/s110_ex05_centroid_pedal_triangle_area.gsp")


def build_s110_06(d: GSPDriver) -> None:
    """§110 Ex. 6: Construct triangle ABC given ratios a:b, b:c, and sum of medians m_a + m_b + m_c."""
    d.begin_problem("videos/ch03_s110_ex06_side_ratios_sum_medians.mp4")
    # Given side-ratio segments p=220, q=190, r=160 and target sum of medians s = 740!
    p1, p2, p_mid, lp = r.add_given_segment(d, (210, 200), (430, 200), labels=("p1", "p2"))
    q1, q2, q_mid, lq = r.add_given_segment(d, (210, 265), (400, 265), labels=("q1", "q2"))
    r1, r2, r_mid, lr = r.add_given_segment(d, (210, 330), (370, 330), labels=("r1", "r2"))
    s1, s2, s_mid, ls = r.add_given_segment(d, (210, 400), (950, 400), labels=("s1", "s2"))

    # Auxiliary triangle A0 B0 C0 with sides p, q, r at center (B0=(1140, 1080), C0=(1360, 1080))
    B0 = (1140, 1080)
    Bdir = (1760, 1080)
    d.add_point(B0, "B0"); d.add_point(Bdir)
    d.construct_ray(B0, Bdir); d.style(color="sky", pattern="solid", weight="thin")
    C0 = r.lay_off_on_ray(d, B0, Bdir, p_mid, lp, label="C0", hide_ray=False, hide_dir_pt=False, ray_already_exists=True)
    d.construct_circle_by_radius(B0, r_mid); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_circle_by_radius(C0, q_mid); d.style(color="sky", pattern="solid", weight="thin")
    cb, cc = g.Circle(B0, lr), g.Circle(C0, lq)
    a0_pts = g.circle_circle_intersect(cb, cc)
    A0 = a0_pts[0] if a0_pts[0][1] < a0_pts[1][1] else a0_pts[1]
    d.construct_intersection(g.pick_safe_click_on_circle(cb, [B0, C0, a0_pts[0], a0_pts[1]], bounds=BOUNDS),
                             g.pick_safe_click_on_circle(cc, [B0, C0, a0_pts[0], a0_pts[1]], bounds=BOUNDS))
    d.label_point(A0, "A0")
    d.select_objects(g.pick_safe_click_on_circle(cb, [B0, C0, a0_pts[0], a0_pts[1]], bounds=BOUNDS),
                     g.pick_safe_click_on_circle(cc, [B0, C0, a0_pts[0], a0_pts[1]], bounds=BOUNDS))
    d.hide_selected()
    for U, V in [(A0, B0), (B0, C0), (C0, A0)]:
        d.construct_segment(U, V); d.style(color="purple", pattern="solid", weight="medium")

    # Medians of A0B0C0
    Ap0, Bp0, Cp0 = g.midpoint(B0, C0), g.midpoint(C0, A0), g.midpoint(A0, B0)
    d.construct_midpoint(Ap0); d.construct_midpoint(Bp0); d.construct_midpoint(Cp0)
    d.construct_segment(A0, Ap0); d.style(color="green", pattern="solid", weight="thin")
    d.construct_segment(B0, Bp0); d.style(color="green", pattern="solid", weight="thin")
    d.construct_segment(C0, Cp0); d.style(color="green", pattern="solid", weight="thin")
    lma0, lmb0, lmc0 = g.dist(A0, Ap0), g.dist(B0, Bp0), g.dist(C0, Cp0)

    # Sum s0 = m_a0 + m_b0 + m_c0 on fresh single-direction rays toward Sdir=(1020, 600), and target s from S0!
    S0 = (210, 600)
    Sdir = (1020, 600)
    d.add_point(S0); d.add_point(Sdir)
    M1 = r.lay_off_on_ray(d, S0, Sdir, g.midpoint(A0, Ap0), lma0, hide_ray=True, hide_dir_pt=False, ray_already_exists=False)
    M1 = r.find_actual_dot(d, M1, radius=24)
    M2 = r.lay_off_on_ray(d, M1, Sdir, g.midpoint(B0, Bp0), lmb0, hide_ray=True, hide_dir_pt=False, ray_already_exists=False)
    M2 = r.find_actual_dot(d, M2, radius=24)
    S_cur = r.lay_off_on_ray(d, M2, Sdir, g.midpoint(C0, Cp0), lmc0, label="S0", hide_ray=True, hide_dir_pt=False, ray_already_exists=False)
    S_cur = r.find_actual_dot(d, S_cur, radius=24)
    S_tgt = r.lay_off_on_ray(d, S0, Sdir, s_mid, ls, label="S", hide_ray=True, hide_dir_pt=True, ray_already_exists=False)
    S_tgt = r.find_actual_dot(d, S_tgt, radius=24)

    # Fourth proportional a_true = p * (S / S0) along second ray from S0!
    X2 = (380, 1080)
    d.add_point(X2)
    d.construct_ray(S0, X2); d.style(color="sky", pattern="solid", weight="thin")
    P_p = r.lay_off_on_ray(d, S0, X2, p_mid, lp, hide_ray=False, hide_dir_pt=False, ray_already_exists=True)
    d.construct_segment(S_cur, P_p); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_parallel(S_tgt, g.midpoint(S_cur, P_p)); d.style(color="sky", pattern="solid", weight="thin")
    par = g.parallel_line(S_tgt, g.Line(S_cur, P_p))
    P_a = g.line_line_intersect(par, g.Line(S0, X2))
    ray2_click = g.pick_safe_click_on_ray(S0, X2, [S0, X2, P_p, P_a], bounds=BOUNDS)
    d.construct_intersection(g.pick_safe_click_on_line(par, [S0, S_cur, S_tgt, P_p, P_a], bounds=BOUNDS), ray2_click)
    P_a = r.find_actual_dot(d, P_a, radius=24)
    la_true = g.dist(S0, P_a)
    d.select_objects(X2, ray2_click); d.hide_selected()
    d.construct_segment(S0, P_a); d.style(color="green", pattern="solid", weight="medium")

    # Homothecy at B0: circle(B0, a_true) meets ray B0 -> Bdir strictly past C0 at C!
    f_b_a = d.vnc.get_frame() if hasattr(d.vnc, "get_frame") else None
    d.construct_circle_by_radius(B0, g.midpoint(S0, P_a)); d.style(color="sky", pattern="solid", weight="thin")
    c_a = g.Circle(B0, la_true)
    C = (B0[0] + la_true, B0[1])
    ca_click = r.pick_clean_click_on_circle(d, c_a, [B0, C0, C, Bdir], f_before=f_b_a)
    ray_b_click = g.lerp(C, Bdir, 0.5)
    d.construct_intersection(ca_click, ray_b_click, "C")
    C = r.find_actual_dot(d, C, radius=24)
    d.select_objects(ca_click, ray_b_click, Bdir); d.hide_selected()
    d.construct_ray(B0, A0); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_parallel(C, g.lerp(A0, C0, 0.28)); d.style(color="sky", pattern="solid", weight="thin")
    par_ac = g.parallel_line(C, g.Line(A0, C0))
    A = g.line_line_intersect(par_ac, g.Line(B0, A0))
    d.construct_intersection(g.midpoint(C, A), g.midpoint(A0, A), "A")
    A = r.find_actual_dot(d, A, radius=24)
    d.label_point(B0, "B")
    for U, V in [(A, B0), (B0, C), (C, A)]:
        d.construct_segment(U, V); d.style(color="blue", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s110_ex06.png")
    d.drag_vertex(s2, [(1000, 400), (880, 400), (950, 400)], step_dur=0.55)
    d.finish_problem("sketches/ch03/s110_ex06_side_ratios_sum_medians.gsp")


def build_s110_07(d: GSPDriver) -> None:
    """§110 Ex. 7: Anticomplementary triangle A''B''C'' and midpoint A' of BC satisfy A'B''^2 - A'C''^2 = 2(AB^2 - AC^2)."""
    d.begin_problem("videos/ch03_s110_ex07_anticomplementary_midpoint_squares.mp4")
    A, B, C = (940, 560), (760, 920), (1260, 880)
    d.add_point(A, "A"); d.add_point(B, "B"); d.add_point(C, "C")
    for U, V in [(A, B), (B, C), (C, A)]:
        d.construct_segment(U, V); d.style(color="blue", pattern="solid", weight="thick")
    Ap = g.midpoint(B, C); d.construct_midpoint(Ap, "A'")

    d.construct_parallel(A, g.lerp(B, C, 0.3)); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_parallel(B, g.lerp(C, A, 0.3)); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_parallel(C, g.lerp(A, B, 0.3)); d.style(color="sky", pattern="solid", weight="thin")
    la = g.parallel_line(A, g.Line(B, C))
    lb = g.parallel_line(B, g.Line(C, A))
    lc = g.parallel_line(C, g.Line(A, B))
    App = g.line_line_intersect(lb, lc)
    Bpp = g.line_line_intersect(lc, la)
    Cpp = g.line_line_intersect(la, lb)
    avoid = [A, B, C, Ap, App, Bpp, Cpp]
    d.construct_intersection(g.pick_safe_click_on_line(lb, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_line(lc, avoid, bounds=BOUNDS), "A''")
    d.construct_intersection(g.pick_safe_click_on_line(lc, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_line(la, avoid, bounds=BOUNDS), "B''")
    d.construct_intersection(g.pick_safe_click_on_line(la, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_line(lb, avoid, bounds=BOUNDS), "C''")
    for U, V in [(App, Bpp), (Bpp, Cpp), (Cpp, App)]:
        d.construct_segment(U, V); d.style(color="purple", pattern="solid", weight="medium")
    d.construct_segment(Ap, Bpp); d.style(color="red", pattern="solid", weight="thick")
    d.construct_segment(Ap, Cpp); d.style(color="green", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_s110_ex07.png")
    d.drag_vertex(A, [(1050, 530), (850, 610), (940, 560)], step_dur=0.55)
    d.finish_problem("sketches/ch03/s110_ex07_anticomplementary_midpoint_squares.gsp")


ALL_BUILDERS = {
    "s105_01": build_s105_01,
    "s105_02": build_s105_02,
    "s105_03": build_s105_03,
    "s105_04": build_s105_04,
    "s105_05": build_s105_05,
    "s105_06": build_s105_06,
    "s105_07": build_s105_07,
    "s105_08": build_s105_08,
    "s105_09": build_s105_09,
    "s105_10": build_s105_10,
    "s105_11": build_s105_11,
    "s105_12": build_s105_12,
    "s105_13": build_s105_13,
    "s110_01": build_s110_01,
    "s110_02": build_s110_02,
    "s110_03": build_s110_03,
    "s110_04": build_s110_04,
    "s110_05": build_s110_05,
    "s110_06": build_s110_06,
    "s110_07": build_s110_07,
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

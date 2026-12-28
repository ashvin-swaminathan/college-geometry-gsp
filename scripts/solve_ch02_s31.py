"""
Chapter II, Section A — Similitude (§30/§31 Exercises 1-5, 7-18; Ex. 6 already done!)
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


def _fourth_prop(
    d: GSPDriver, origin: g.Pt,
    seg_a: g.Pt, la: float,
    seg_b: g.Pt, lb: float,
    seg_c: g.Pt, lc: float,
) -> tuple[g.Pt, g.Pt, float]:
    X1 = (origin[0] + 480.0, origin[1])
    X2 = (origin[0] + 240.0, origin[1] + 480.0)  # len=537px (~63.4 deg), well past Xab and clear of circle clicks!
    d.add_point(origin); d.add_point(X1)
    d.construct_ray(origin, X1); d.style(color="sky", pattern="dashed", weight="thin")
    A = r.lay_off_on_ray(d, origin, X1, seg_a, la, hide_ray=False, hide_dir_pt=False, ray_already_exists=True)
    B = r.lay_off_on_ray(d, origin, X1, seg_b, lb, hide_ray=False, hide_dir_pt=True, ray_already_exists=True)
    d.add_point(X2)
    d.construct_ray(origin, X2); d.style(color="sky", pattern="dashed", weight="thin")
    C = r.lay_off_on_ray(d, origin, X2, seg_c, lc, hide_ray=False, hide_dir_pt=False, ray_already_exists=True)
    d.construct_segment(A, C); d.style(color="sky", pattern="dashed", weight="thin")
    d.construct_parallel(B, g.midpoint(A, C)); d.style(color="sky", pattern="dashed", weight="thin")
    par_b = g.parallel_line(B, g.Line(A, C))
    X = g.line_line_intersect(par_b, g.Line(origin, X2))
    lx = g.dist(origin, X)
    d.construct_intersection(g.midpoint(B, X), g.lerp(origin, C, 0.45))
    # Hide X2 AND ray(origin, X2) BEFORE creating seg(origin, X) so seg(origin, X) has ZERO ray overlap!
    d.select_objects(X2, g.lerp(origin, C, 0.45)); d.hide_selected()
    d.construct_segment(origin, X); d.style(color="green", pattern="dashed", weight="medium")
    return (origin, X, lx)


# §31 Ex. 1: SSA similarity — proportional sides & equal angle opposite LONGER side -> unique similar triangle!
def build_s31_01(d: GSPDriver) -> None:
    d.begin_problem("videos/ch02_s31_ex01_ssa_similarity.mp4")
    # Given triangle ABC (black) with BC > AB; build dilated copy with A' = A, B' = mid(A, B) -> circle (B', BC/2) meets ray AC uniquely!
    A, B, C = (620, 960), (880, 620), (1380, 960)  # AB = 428, BC = 604 > AB!
    d.add_point(A, "A"); d.add_point(B, "B"); d.add_point(C, "C")
    r.draw_triangle(d, A, B, C, color="black", weight="thick")

    # Midpoint B' of AB (scale k=1/2), midpoint M of BC gives radius BC/2 -> circle (B', BC/2) meets ray AC at C' (unique on ray!)
    Bp = g.midpoint(A, B); d.construct_midpoint(Bp, "B'")
    M = g.midpoint(B, C); d.construct_midpoint(M)
    d.construct_segment(B, M); half_bc = g.midpoint(B, M); lhb = g.dist(B, M)
    d.construct_circle_by_radius(Bp, half_bc); d.style(color="green", pattern="dashed", weight="medium")
    c_bp = g.Circle(Bp, lhb)
    Cp = g.midpoint(A, C)
    c_pts = g.line_circle_intersect(g.Line(A, C), c_bp)
    Cp_other = c_pts[0] if g.dist(c_pts[0], Cp) > g.dist(c_pts[1], Cp) else c_pts[1]
    avoid = [A, B, C, Bp, M, Cp, Cp_other]
    d.construct_intersection(g.pick_safe_click_on_circle(c_bp, avoid, bounds=BOUNDS), g.lerp(A, C, 0.8), "C'")

    r.draw_triangle(d, A, Bp, Cp, color="blue", weight="thick")
    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch02_s31_ex01.png")
    d.drag_vertex(C, [(1440, 960), (1300, 960), (1380, 960)], step_dur=0.55)
    d.finish_problem("sketches/ch02/s31_ex01_ssa_similarity.gsp")


# §31 Ex. 2: Two triangles with mutually perpendicular corresponding sides are similar!
def build_s31_02(d: GSPDriver) -> None:
    d.begin_problem("videos/ch02_s31_ex02_perp_sides_similar.mp4")
    A, B, C = (700, 560), (540, 1020), (1040, 960)
    d.add_point(A, "A"); d.add_point(B, "B"); d.add_point(C, "C")
    r.draw_triangle(d, A, B, C, color="black", weight="thick")

    P1, P2, P3 = (1320, 720), (1440, 940), (1180, 940)
    d.add_point(P1); d.add_point(P2); d.add_point(P3)
    d.construct_perp(P1, g.midpoint(A, B)); d.style(color="sky", pattern="dashed", weight="thin")
    d.construct_perp(P2, g.midpoint(B, C)); d.style(color="sky", pattern="dashed", weight="thin")
    d.construct_perp(P3, g.midpoint(C, A)); d.style(color="sky", pattern="dashed", weight="thin")

    l1 = g.perp_line(P1, g.Line(A, B))
    l2 = g.perp_line(P2, g.Line(B, C))
    l3 = g.perp_line(P3, g.Line(C, A))
    Ap = g.line_line_intersect(l1, l3)
    Bp = g.line_line_intersect(l1, l2)
    Cp = g.line_line_intersect(l2, l3)
    avoid = [A, B, C, P1, P2, P3, Ap, Bp, Cp]
    d.construct_intersection(g.pick_safe_click_on_line(l1, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_line(l3, avoid, bounds=BOUNDS), "A'")
    d.construct_intersection(g.pick_safe_click_on_line(l1, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_line(l2, avoid, bounds=BOUNDS), "B'")
    d.construct_intersection(g.pick_safe_click_on_line(l2, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_line(l3, avoid, bounds=BOUNDS), "C'")
    d.select_objects(P1, P2, P3); d.hide_selected()

    r.draw_triangle(d, Ap, Bp, Cp, color="blue", weight="thick")
    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch02_s31_ex02.png")
    d.drag_vertex(A, [(760, 520), (640, 600), (700, 560)], step_dur=0.55)
    d.finish_problem("sketches/ch02/s31_ex02_perp_sides_similar.gsp")


# §31 Ex. 3: Triangle ABC given A, B, 2p (Classic Euclid Similitude: lay off b' left of A', a' right of B' -> scale!)
def build_s31_03(d: GSPDriver) -> None:
    d.begin_problem("videos/ch02_s31_ex03_sim_A_B_2p.mp4")
    p1, p2, seg_p, lp = r.add_given_segment(d, (220, 200), (720, 200))  # 2p = 500
    vA, ap1, ap2 = r.add_given_angle(d, (920, 320), len_ray=105, deg1=0, deg2=-58, label="A0")
    vB, bp1, bp2 = r.add_given_angle(d, (1320, 320), len_ray=105, deg1=0, deg2=-66, label="B0")

    # Build trial A'B'C' on segment A'-B' (c'=130 -> a'=133, b'=143 -> 2p'=406 < 500!)
    Ap, Bp = (860, 860), (990, 860)
    d.add_point(Ap, "A'"); d.add_point(Bp, "B'")
    d.construct_segment(Ap, Bp)
    r_ac = r.copy_angle_to_ray(d, vA, ap1, ap2, Ap, Bp, same_orientation=True, ray_dst_exists=True)
    r_bc = r.copy_angle_to_ray(d, vB, bp1, bp2, Bp, Ap, same_orientation=False, ray_dst_exists=True)
    Cp = g.line_line_intersect(r_ac, r_bc)
    d.construct_intersection(g.midpoint(Ap, Cp), g.midpoint(Bp, Cp), "C'")
    d.construct_segment(Ap, Cp); d.style(color="green", pattern="solid", weight="medium")
    d.construct_segment(Bp, Cp)

    # Full line through A'B'; pure compass circles (A', C') left -> P_l, (B', C') right -> P_r (P_l P_r = 2p'!)
    d.construct_line(Ap, Bp); d.style(color="sky", pattern="dashed", weight="thin")
    la_p, lb_p = g.dist(Bp, Cp), g.dist(Ap, Cp)
    Pl = (Ap[0] - lb_p, Ap[1]); Pl_r = (Ap[0] + lb_p, Ap[1])
    d.construct_circle(Ap, Cp); c_al = g.Circle(Ap, lb_p)
    cal_pt = g.pick_safe_click_on_circle(c_al, [Ap, Bp, Cp, Pl, Pl_r], bounds=BOUNDS)
    d.construct_intersection(cal_pt, (Ap[0] - lb_p - 120.0, Ap[1]))
    d.label_point(Pl, "U"); d.select_objects(cal_pt, Pl_r); d.hide_selected()

    Pr = (Bp[0] + la_p, Bp[1]); Pr_l = (Bp[0] - la_p, Bp[1])
    d.construct_circle(Bp, Cp); c_br = g.Circle(Bp, la_p)
    cbr_pt = g.pick_safe_click_on_circle(c_br, [Ap, Bp, Cp, Pl, Pr, Pr_l], bounds=BOUNDS)
    d.construct_intersection(cbr_pt, (Bp[0] + la_p + 120.0, Bp[1]))
    d.label_point(Pr, "W"); d.select_objects(cbr_pt, Pr_l); d.hide_selected()

    # Lay off U-V = 2p along line U -> W -> scale tri U C' W from U by (2p / 2p')!
    d.construct_circle_by_radius(Pl, seg_p); c_per = g.Circle(Pl, lp)
    V = (Pl[0] + lp, Pl[1]); V_l = (Pl[0] - lp, Pl[1])
    cper_pt = g.pick_safe_click_on_circle(c_per, [Ap, Bp, Cp, Pl, Pr, V, V_l], bounds=BOUNDS)
    d.construct_intersection(cper_pt, (V[0] + 140.0, V[1]))
    d.label_point(V, "V"); d.select_objects(cper_pt, V_l); d.hide_selected()

    # Ray U -> C', parallel through V to W-C' meets ray U->C' at C -> parallels to A'C', B'C' give A, B!
    d.construct_ray(Pl, Cp); d.style(color="sky", pattern="dashed", weight="thin")
    d.construct_segment(Pr, Cp); d.style(color="sky", pattern="dashed", weight="thin")
    d.construct_parallel(V, g.midpoint(Pr, Cp)); d.style(color="sky", pattern="dashed", weight="thin")
    C = g.line_line_intersect(g.parallel_line(V, g.Line(Pr, Cp)), g.Line(Pl, Cp))
    d.construct_intersection(g.midpoint(V, C), g.midpoint(Cp, C), "C")

    d.construct_parallel(C, g.lerp(Ap, Cp, 0.5)); d.style(color="sky", pattern="dashed", weight="thin")
    d.construct_parallel(C, g.lerp(Bp, Cp, 0.5)); d.style(color="sky", pattern="dashed", weight="thin")
    A = g.line_line_intersect(g.parallel_line(C, g.Line(Ap, Cp)), g.Line(Ap, Bp))
    B = g.line_line_intersect(g.parallel_line(C, g.Line(Bp, Cp)), g.Line(Ap, Bp))
    d.construct_intersection(g.midpoint(C, A), (Pl[0] - 120.0, Pl[1]), "A")
    d.construct_intersection(g.midpoint(C, B), (V[0] + 140.0, V[1]), "B")

    r.draw_triangle(d, A, B, C, color="blue", weight="thick")
    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch02_s31_ex03.png")
    d.drag_vertex(p2, [(760, 200), (670, 200), (720, 200)], step_dur=0.55)
    d.finish_problem("sketches/ch02/s31_ex03_sim_A_B_2p.gsp")


# §31 Ex. 4: Triangle ABC given A, B, b + c (Similitude: build A'B'C', lay off b'+c' on ray A'B', scale to b+c!)
def build_s31_04(d: GSPDriver) -> None:
    d.begin_problem("videos/ch02_s31_ex04_sim_A_B_sum.mp4")
    s1, s2, seg_s, ls = r.add_given_segment(d, (220, 200), (720, 200))  # b+c = 500
    vA, ap1, ap2 = r.add_given_angle(d, (860, 320), len_ray=105, deg1=0, deg2=-58, label="A0")
    vB, bp1, bp2 = r.add_given_angle(d, (1320, 320), len_ray=105, deg1=0, deg2=-66, label="B0")

    Ap, Bp, X = (680, 910), (880, 910), (1740, 910)
    d.add_point(Ap, "A'"); d.add_point(Bp, "B'"); d.add_point(X)
    d.construct_ray(Ap, X); d.style(color="sky", pattern="dashed", weight="thin")
    r_ac = r.copy_angle_to_ray(d, vA, ap1, ap2, Ap, X, same_orientation=True, ray_dst_exists=True)
    r_bc = r.copy_angle_to_ray(d, vB, bp1, bp2, Bp, Ap, same_orientation=False, ray_dst_exists=True)
    # Hide W1_opp created on ray(Ap, X) to the right of Bp by copy_angle_to_ray(Bp -> Ap)!
    d.select_objects((Bp[0] + 105.0, Bp[1])); d.hide_selected()
    Cp = g.line_line_intersect(r_ac, r_bc)
    d.construct_intersection(g.midpoint(Ap, Cp), g.midpoint(Bp, Cp), "C'")
    d.select_objects(g.midpoint(Ap, Cp), g.midpoint(Bp, Cp)); d.hide_selected()
    d.construct_segment(Ap, Cp); d.style(color="green", pattern="solid", weight="medium")
    d.construct_segment(Bp, Cp)

    # Lay off b' past B' along ray A' -> X -> U has A'U = c' + b'; lay off A'V = b+c on same ray!
    U = r.lay_off_on_ray(d, Bp, X, g.midpoint(Ap, Cp), g.dist(Ap, Cp), label="U", hide_ray=False, hide_dir_pt=False, ray_already_exists=True)
    V = r.lay_off_on_ray(d, Ap, X, seg_s, ls, label="V", hide_ray=False, hide_dir_pt=True, ray_already_exists=True)
    d.construct_ray(Ap, Cp); d.style(color="sky", pattern="dashed", weight="thin")
    d.construct_segment(U, Cp); d.style(color="sky", pattern="dashed", weight="thin")
    d.construct_parallel(V, g.midpoint(U, Cp)); d.style(color="sky", pattern="dashed", weight="thin")
    C = g.line_line_intersect(g.parallel_line(V, g.Line(U, Cp)), r_ac)
    d.construct_intersection(g.midpoint(V, C), g.midpoint(Cp, C), "C")
    d.construct_parallel(C, g.midpoint(Bp, Cp)); d.style(color="sky", pattern="dashed", weight="thin")
    B = g.line_line_intersect(g.parallel_line(C, g.Line(Bp, Cp)), g.Line(Ap, X))
    d.construct_intersection(g.midpoint(C, B), g.lerp(V, X, 0.5), "B")

    r.draw_triangle(d, Ap, B, C, color="blue", weight="thick")
    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch02_s31_ex04.png")
    d.drag_vertex(s2, [(760, 200), (660, 200), (720, 200)], step_dur=0.55)
    d.finish_problem("sketches/ch02/s31_ex04_sim_A_B_sum.gsp")


# §31 Ex. 5: Triangle ABC given A, B, ha - hb (Similitude!)
def build_s31_05(d: GSPDriver) -> None:
    d.begin_problem("videos/ch02_s31_ex05_sim_A_B_hdiff.mp4")
    d1, d2, seg_d, ld = r.add_given_segment(d, (220, 200), (360, 200))  # ha - hb = 140 (clear of ldiff=89, scale ~1.57x!)
    vA, ap1, ap2 = r.add_given_angle(d, (820, 320), len_ray=105, deg1=0, deg2=-40, label="A0")
    vB, bp1, bp2 = r.add_given_angle(d, (1440, 320), len_ray=105, deg1=0, deg2=-80, label="B0")

    # Build trial A'B'C' on segment A'-B' FIRST (zero ray overlap with seg(A',B') during _fourth_prop!)
    Ap, Bp, X = (740, 920), (1000, 920), (1700, 920)
    d.add_point(Ap, "A'"); d.add_point(Bp, "B'")
    d.construct_segment(Ap, Bp)
    r_ac = r.copy_angle_to_ray(d, vA, ap1, ap2, Ap, Bp, same_orientation=True, ray_dst_exists=True)
    r_bc = r.copy_angle_to_ray(d, vB, bp1, bp2, Bp, Ap, same_orientation=False, ray_dst_exists=True)
    Cp = g.line_line_intersect(r_ac, r_bc)
    d.construct_intersection(g.midpoint(Ap, Cp), g.midpoint(Bp, Cp), "C'")
    d.select_objects(g.midpoint(Ap, Cp), g.midpoint(Bp, Cp)); d.hide_selected()
    d.construct_segment(Ap, Cp); d.style(color="green", pattern="solid", weight="medium")
    d.construct_segment(Bp, Cp)

    # Drop altitudes ha' (from A' to B'C') and hb' (from B' to A'C') -> hide infinite perp lines right after Ha, Hb!
    d.construct_perp(Ap, g.lerp(Bp, Cp, 0.72)); d.style(color="sky", pattern="dashed", weight="thin")
    Ha = g.foot_of_perp(Ap, g.Line(Bp, Cp))
    d.construct_intersection(g.midpoint(Ap, Ha), g.lerp(Bp, Cp, 0.72))
    d.select_objects(g.midpoint(Ap, Ha)); d.hide_selected()
    d.construct_segment(Ap, Ha); lha = g.dist(Ap, Ha)

    d.construct_perp(Bp, g.lerp(Ap, Cp, 0.20)); d.style(color="sky", pattern="dashed", weight="thin")
    Hb = g.foot_of_perp(Bp, g.Line(Ap, Cp))
    d.construct_intersection(g.midpoint(Bp, Hb), g.lerp(Ap, Cp, 0.20))
    d.select_objects(g.midpoint(Bp, Hb)); d.hide_selected()
    d.construct_segment(Bp, Hb); lhb = g.dist(Bp, Hb)

    # Subtract hb' from ha' on separate ray from R0 = (420, 420), then hide Ap-Ha & Bp-Hb so interior of A'B'C' is clean!
    R0 = (420, 420); d.add_point(R0)
    H2c = r.lay_off_on_ray(d, R0, (760, 420), g.midpoint(Ap, Ha), lha, hide_ray=False, hide_dir_pt=False)
    Kc = r.lay_off_on_ray(d, R0, (760, 420), g.midpoint(Bp, Hb), lhb, hide_ray=True, hide_dir_pt=True, ray_already_exists=True)
    d.select_objects(g.midpoint(Ap, Ha), g.midpoint(Bp, Hb)); d.hide_selected()
    d.construct_segment(Kc, H2c); ldiff = abs(lha - lhb)

    # Direct similitude scaling on ONE ray A' -> X: A'-U = ha'-hb', A'-V = ha-hb -> par(V, U-C') n ray(A',C') = C!
    d.select_objects(g.midpoint(Ap, Bp)); d.hide_selected()
    d.add_point(X)
    d.construct_ray(Ap, X); d.style(color="sky", pattern="dashed", weight="thin")
    U = r.lay_off_on_ray(d, Ap, X, g.midpoint(Kc, H2c), ldiff, label="U", hide_ray=False, hide_dir_pt=False, ray_already_exists=True)
    V = r.lay_off_on_ray(d, Ap, X, seg_d, ld, label="V", hide_ray=False, hide_dir_pt=True, ray_already_exists=True)
    d.select_objects(g.lerp(Ap, Cp, 0.35)); d.hide_selected()
    d.construct_ray(Ap, Cp); d.style(color="sky", pattern="dashed", weight="thin")
    d.construct_segment(U, Cp); d.style(color="sky", pattern="dashed", weight="thin")
    d.construct_parallel(V, g.lerp(U, Cp, 0.78)); d.style(color="sky", pattern="dashed", weight="thin")
    C = g.line_line_intersect(g.parallel_line(V, g.Line(U, Cp)), g.Line(Ap, Cp))
    d.construct_intersection(g.lerp(V, C, -0.30), g.lerp(Ap, Cp, 0.35), "C")
    # Snap C to its exact red-dot center in GSP (handles tiny ~15px upstream angle drift!)
    if hasattr(d.vnc, "get_frame"):
        import numpy as _np
        d.deselect(); d.pause(0.15)
        fr = d.vnc.get_frame()
        x0, y0 = max(0, int(C[0]) - 85), max(0, int(C[1]) - 85)
        x1, y1 = min(fr.shape[1], int(C[0]) + 85), min(fr.shape[0], int(C[1]) + 85)
        box = fr[y0:y1, x0:x1]
        m = (box[:, :, 0] > 190) & (box[:, :, 1] < 45) & (box[:, :, 2] < 45)
        ys, xs = _np.where(m)
        if len(xs) >= 15:
            C = (float(x0 + xs.mean()), float(y0 + ys.mean()))
    d.construct_parallel(C, g.lerp(Bp, Cp, 0.50)); d.style(color="sky", pattern="dashed", weight="thin")
    B = g.line_line_intersect(g.parallel_line(C, g.Line(Bp, Cp)), g.Line(Ap, X))
    d.construct_intersection(g.midpoint(C, B), g.lerp(Bp, X, 0.70), "B")

    r.draw_triangle(d, Ap, B, C, color="blue", weight="thick")
    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch02_s31_ex05.png")
    d.drag_vertex(d2, [(390, 200), (330, 200), (360, 200)], step_dur=0.55)
    d.finish_problem("sketches/ch02/s31_ex05_sim_A_B_hdiff.gsp")


# §31 Ex. 7: Triangle ABC given A, a:c = p:q, ha (Similitude + parallel at height ha!)
def build_s31_07(d: GSPDriver) -> None:
    d.begin_problem("videos/ch02_s31_ex07_sim_A_ratio_ha.mp4")
    p1, p2, seg_p, lp = r.add_given_segment(d, (220, 200), (440, 200))  # a-part = 220
    q1, q2, seg_q, lq = r.add_given_segment(d, (220, 260), (420, 260))  # c-part = 200
    h1, h2, seg_h, lh = r.add_given_segment(d, (220, 320), (540, 320))  # ha = 320 (well clear of ha' = 193!)
    vA, ap1, ap2 = r.add_given_angle(d, (920, 310), len_ray=110, deg1=0, deg2=-56, label="A0")

    # Build similar tri A B' C' with AB' = q, B'C' = p!
    A, X = (700, 980), (1600, 980)
    d.add_point(A, "A"); d.add_point(X)
    d.construct_ray(A, X); d.style(color="sky", pattern="dashed", weight="thin")
    r_ab = r.copy_angle_to_ray(d, vA, ap1, ap2, A, X, same_orientation=True, ray_dst_exists=True)
    ux, uy = r_ab.direction()
    Bp = r.lay_off_on_ray(d, A, (A[0] + ux * 200, A[1] + uy * 200), seg_q, lq, label="B'",
                          hide_ray=False, hide_dir_pt=False, ray_already_exists=True)
    d.construct_circle_by_radius(Bp, seg_p); d.style(color="green", pattern="dashed", weight="medium")
    c_p = g.Circle(Bp, lp)
    cp_pts = g.line_circle_intersect(g.Line(A, X), c_p)
    Cp = cp_pts[0] if cp_pts[0][0] > cp_pts[1][0] else cp_pts[1]
    Cp_other = cp_pts[1] if Cp == cp_pts[0] else cp_pts[0]
    avoid = [A, X, Bp, Cp, Cp_other]
    d.construct_intersection(g.pick_safe_click_on_circle(c_p, avoid, bounds=BOUNDS), (1440, 980))
    d.label_point(Cp, "C'"); d.select_objects(Cp_other); d.hide_selected()
    d.construct_segment(Bp, Cp); d.style(color="green", pattern="solid", weight="medium")

    # Drop altitude foot H0 from A to B'C', hide full perp line, draw ray A->H0, lay off ha -> exact H (no stray H_opp!)
    d.construct_perp(A, g.midpoint(Bp, Cp)); d.style(color="sky", pattern="dashed", weight="thin")
    H0 = g.foot_of_perp(A, g.Line(Bp, Cp))
    d.construct_intersection(g.midpoint(A, H0), g.lerp(Bp, Cp, 0.25))
    d.select_objects(g.midpoint(A, H0)); d.hide_selected()
    H = r.lay_off_on_ray(d, A, H0, seg_h, lh, label="H", hide_ray=False, hide_dir_pt=False, ray_already_exists=False)
    d.construct_parallel(H, g.midpoint(Bp, Cp)); d.style(color="sky", pattern="dashed", weight="thin")
    par_h = g.parallel_line(H, g.Line(Bp, Cp))
    B = g.line_line_intersect(par_h, r_ab)
    C = g.line_line_intersect(par_h, g.Line(A, X))
    avoid2 = [A, X, Bp, Cp, H0, H, B, C]
    d.construct_intersection(g.pick_safe_click_on_line(par_h, avoid2, bounds=BOUNDS), g.lerp(A, Bp, 0.5), "B")
    d.construct_intersection(g.pick_safe_click_on_line(par_h, avoid2, bounds=BOUNDS), (1480, 980), "C")

    r.draw_triangle(d, A, B, C, color="blue", weight="thick")
    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch02_s31_ex07.png")
    d.drag_vertex(h2, [(580, 320), (500, 320), (540, 320)], step_dur=0.55)
    d.finish_problem("sketches/ch02/s31_ex07_sim_A_ratio_ha.gsp")


# §31 Ex. 8: Triangle ABC given A, a:b = p:q, 2p (Similitude!)
def build_s31_08(d: GSPDriver) -> None:
    d.begin_problem("videos/ch02_s31_ex08_sim_A_ratio_2p.mp4")
    p1, p2, seg_p, lp = r.add_given_segment(d, (220, 200), (400, 200))    # a-part = 180
    q1, q2, seg_q, lq = r.add_given_segment(d, (220, 260), (390, 260))    # b-part = 170
    per1, per2, seg_per, lper = r.add_given_segment(d, (220, 320), (660, 320))  # 2p = 440 (< 2p' ~ 557 -> scale 0.79!)
    vA, ap1, ap2 = r.add_given_angle(d, (960, 310), len_ray=110, deg1=0, deg2=-56, label="A0")

    A, X = (700, 940), (1680, 940)
    d.add_point(A, "A"); d.add_point(X)
    d.construct_ray(A, X); d.style(color="sky", pattern="dashed", weight="thin")
    r_ab = r.copy_angle_to_ray(d, vA, ap1, ap2, A, X, same_orientation=True, ray_dst_exists=True)
    Cp = r.lay_off_on_ray(d, A, X, seg_q, lq, label="C'", hide_ray=False, hide_dir_pt=False, ray_already_exists=True)
    d.construct_circle_by_radius(Cp, seg_p); d.style(color="green", pattern="dashed", weight="medium")
    c_p = g.Circle(Cp, lp)
    bp_pts = g.line_circle_intersect(r_ab, c_p)
    Bp = bp_pts[0] if bp_pts[0][1] < bp_pts[1][1] else bp_pts[1]
    Bp_other = bp_pts[1] if Bp == bp_pts[0] else bp_pts[0]
    ux, uy = r_ab.direction()
    avoid = [A, X, Cp, Bp, Bp_other]
    d.construct_intersection(g.pick_safe_click_on_circle(c_p, avoid, bounds=BOUNDS),
                             (A[0] + ux * 110.0, A[1] + uy * 110.0))
    d.label_point(Bp, "B'"); d.select_objects(Bp_other); d.hide_selected()
    # Hide r_ab temporarily so seg(A, Bp) has zero overlap when laying off c'!
    d.select_objects((A[0] + ux * 110.0, A[1] + uy * 110.0)); d.hide_selected()
    d.construct_segment(A, Bp); d.style(color="green", pattern="solid", weight="medium")
    d.construct_segment(Bp, Cp)

    # Perimeter 2p' along ONE ray A->X -> lay off 2p -> scale!
    U1 = r.lay_off_on_ray(d, Cp, X, g.midpoint(Bp, Cp), g.dist(Bp, Cp), hide_ray=False, hide_dir_pt=False, ray_already_exists=True)
    U2 = r.lay_off_on_ray(d, U1, X, g.midpoint(A, Bp), g.dist(A, Bp), label="U", hide_ray=False, hide_dir_pt=False, ray_already_exists=True)
    V = r.lay_off_on_ray(d, A, X, seg_per, lper, label="V", hide_ray=False, hide_dir_pt=True, ray_already_exists=True)
    d.construct_ray(A, Bp); d.style(color="sky", pattern="dashed", weight="thin")
    d.construct_segment(U2, Bp); d.construct_parallel(V, g.midpoint(U2, Bp))
    B = g.line_line_intersect(g.parallel_line(V, g.Line(U2, Bp)), r_ab)
    d.construct_intersection(g.midpoint(V, B), g.lerp(A, B, 0.5), "B")
    d.construct_parallel(B, g.midpoint(Bp, Cp))
    C = g.line_line_intersect(g.parallel_line(B, g.Line(Bp, Cp)), g.Line(A, X))
    d.construct_intersection(g.midpoint(B, C), g.lerp(U2, X, 0.5), "C")

    r.draw_triangle(d, A, B, C, color="blue", weight="thick")
    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch02_s31_ex08.png")
    d.drag_vertex(per2, [(700, 320), (610, 320), (660, 320)], step_dur=0.55)
    d.finish_problem("sketches/ch02/s31_ex08_sim_A_ratio_2p.gsp")


# §31 Ex. 9: Triangle ABC given B-C, a:(b+c) = p:q, ma + mb (Similitude!)
def build_s31_09(d: GSPDriver) -> None:
    d.begin_problem("videos/ch02_s31_ex09_sim_diffBC_ratio_msum.mp4")
    p1, p2, seg_p, lp = r.add_given_segment(d, (220, 200), (440, 200))  # a' = 220
    q1, q2, seg_q, lq = r.add_given_segment(d, (220, 260), (600, 260))  # b'+c' = 380 (puts A' at 894, 59px clear of S1=835!)
    m1, m2, seg_m, lm = r.add_given_segment(d, (220, 320), (700, 320))  # ma + mb = 480 (clean expansion!)
    vD, dp1, dp2 = r.add_given_angle(d, (920, 320), len_ray=100, deg1=0, deg2=-28, label="d0")

    # Build angle 90 - (B-C)/2 = 76 deg at vD!
    d.construct_angle_bisector(dp1, vD, dp2)
    bis = g.angle_bisector(dp1, vD, dp2); bx, by = bis.direction()
    MD = (vD[0] + bx * 100.0, vD[1] + by * 100.0)
    d.construct_circle(vD, dp1); c_vd = g.Circle(vD, 100.0)
    cv_pt = g.pick_safe_click_on_circle(c_vd, [vD, dp1, dp2, MD], bounds=BOUNDS)
    d.construct_intersection(cv_pt, (vD[0] + bx * 60, vD[1] + by * 60))
    d.construct_perp(vD, g.midpoint(vD, dp1))
    U90 = (vD[0], vD[1] - 100.0); U90_l = (vD[0], vD[1] + 100.0)
    d.construct_intersection(cv_pt, (vD[0], U90[1] - 50))
    # Hide c_vd, U90_l, bisector ray, and perp line BEFORE drawing segments vD-U90 & vD-MD so zero line/seg overlap!
    d.select_objects(cv_pt, U90_l, (vD[0] + bx * 60, vD[1] + by * 60), (vD[0], U90[1] - 50)); d.hide_selected()
    d.construct_segment(vD, U90); d.construct_segment(vD, MD)

    # Trial similar tri A'B'C' via Ch. I §17 Ex. 6 (B'D' = q, B'C' = p, <B'C'D' = 76 deg)!
    Bp, X = (700, 900), (1680, 900)
    d.add_point(Bp, "B'"); d.add_point(X)
    Dp = r.lay_off_on_ray(d, Bp, X, seg_q, lq, label="D'", hide_ray=True, hide_dir_pt=False, ray_already_exists=False)
    d.construct_segment(Bp, Dp)
    _, c_loc7 = r.construct_locus7_circle(d, Bp, Dp, vD, U90, MD, above=True, seg_ab_exists=True, color="green")
    d.construct_circle_by_radius(Bp, seg_p); c_p = g.Circle(Bp, lp)
    pts = g.circle_circle_intersect(c_loc7, c_p)
    Cp = pts[0] if pts[0][1] < pts[1][1] else pts[1]
    Cp_low = pts[1] if Cp == pts[0] else pts[0]
    avoid = [Bp, Dp, Cp, Cp_low]
    cp_click = g.pick_safe_click_on_circle(c_p, avoid, bounds=BOUNDS)
    d.construct_intersection(g.pick_safe_click_on_circle(c_loc7, avoid, bounds=BOUNDS), cp_click)
    d.label_point(Cp, "C'"); d.select_objects(Cp_low, cp_click); d.hide_selected()

    d.invoke_tool("Perp Bisector", Cp, Dp)
    pb = g.perp_bisector(Cp, Dp)
    Ap = g.line_line_intersect(pb, g.Line(Bp, Dp))
    pb_click = g.pick_safe_click_on_line(pb, [Bp, Dp, Cp, Ap], bounds=BOUNDS)
    d.construct_intersection(pb_click, g.lerp(Bp, Ap, 0.4), "A'")
    # Hide seg(Bp, Dp) AND pb BEFORE creating ray B' -> X so pb never crosses V-C!
    d.select_objects(g.lerp(Bp, Ap, 0.4), pb_click); d.hide_selected()
    d.construct_ray(Bp, X); d.style(color="sky", pattern="dashed", weight="thin")
    d.construct_segment(Ap, Cp); d.style(color="green", pattern="solid", weight="medium")
    d.construct_segment(Bp, Cp)

    # Medians ma' and mb' of A'B'C' -> sum ma'+mb' on ray(Bp, X) -> scale from B' by (ma+mb)/(ma'+mb')!
    Ma, Mb = g.midpoint(Bp, Cp), g.midpoint(Ap, Cp)
    d.construct_midpoint(Ma); d.construct_midpoint(Mb)
    d.construct_segment(Ap, Ma); d.construct_segment(Bp, Mb)
    lma, lmb = g.dist(Ap, Ma), g.dist(Bp, Mb)

    # Sum ma' + mb' and target ma + mb on ONE ray B' -> X!
    S1 = r.lay_off_on_ray(d, Bp, X, g.midpoint(Ap, Ma), lma, hide_ray=False, hide_dir_pt=False, ray_already_exists=True)
    S2 = r.lay_off_on_ray(d, S1, X, g.midpoint(Bp, Mb), lmb, hide_ray=False, hide_dir_pt=False, ray_already_exists=True)
    V = r.lay_off_on_ray(d, Bp, X, seg_m, lm, label="V", hide_ray=False, hide_dir_pt=True, ray_already_exists=True)
    # Hide seg(Bp, Cp) BEFORE creating ray(Bp, Cp) so lerp(Bp, Cp, 0.35) clicks ray(Bp, Cp) with <1px drift!
    d.select_objects(g.lerp(Bp, Cp, 0.35)); d.hide_selected()
    d.construct_ray(Bp, Cp); d.style(color="sky", pattern="dashed", weight="thin")
    d.construct_segment(S2, Cp); d.construct_parallel(V, g.midpoint(S2, Cp))
    C = g.line_line_intersect(g.parallel_line(V, g.Line(S2, Cp)), g.Line(Bp, Cp))
    d.construct_intersection(g.lerp(V, C, 0.12), g.lerp(Bp, Cp, 0.35), "C")
    d.construct_parallel(C, g.lerp(Ap, Cp, 0.25))  # avoid Mb at midpoint(Ap, Cp)!
    A = g.line_line_intersect(g.parallel_line(C, g.Line(Ap, Cp)), g.Line(Bp, X))
    d.construct_intersection(g.midpoint(C, A), g.lerp(V, X, 0.5), "A")

    r.draw_triangle(d, A, Bp, C, color="blue", weight="thick")
    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch02_s31_ex09.png")
    d.drag_vertex(m2, [(740, 320), (660, 320), (700, 320)], step_dur=0.55)
    d.finish_problem("sketches/ch02/s31_ex09_sim_diffBC_ratio_msum.gsp")


# §31 Ex. 10: Triangle ABC given a:b:c (from a:b & b:c) and ta + tb - tc (Similitude!)
def build_s31_10(d: GSPDriver) -> None:
    d.begin_problem("videos/ch02_s31_ex10_sim_ratios_bisectors.mp4")
    # Given side-ratio segments p, q, r directly (via §29) and target s = ta + tb - tc!
    p1, p2, seg_p, lp = r.add_given_segment(d, (220, 190), (460, 190))  # a' = 240
    q1, q2, seg_q, lq = r.add_given_segment(d, (220, 240), (440, 240))  # b' = 220
    r1, r2, seg_r, lr = r.add_given_segment(d, (220, 290), (420, 290))  # c' = 200
    s1, s2, seg_s, ls = r.add_given_segment(d, (220, 340), (600, 340))  # ta+tb-tc = 380

    # Trial SSS triangle A'B'C' on ONE base ray B' -> X!
    Bp, X = (700, 1020), (1660, 1020)
    d.add_point(Bp, "B'"); d.add_point(X)
    d.construct_ray(Bp, X); d.style(color="sky", pattern="dashed", weight="thin")
    Cp = r.lay_off_on_ray(d, Bp, X, seg_p, lp, label="C'", hide_ray=False, hide_dir_pt=False, ray_already_exists=True)
    d.construct_circle_by_radius(Bp, seg_r); d.construct_circle_by_radius(Cp, seg_q)
    cb, cc = g.Circle(Bp, lr), g.Circle(Cp, lq)
    a_pts = g.circle_circle_intersect(cb, cc)
    Ap = a_pts[0] if a_pts[0][1] < a_pts[1][1] else a_pts[1]
    Ap_low = a_pts[1] if Ap == a_pts[0] else a_pts[0]
    cb_pt = g.pick_safe_click_on_circle(cb, [Bp, Cp, Ap, Ap_low], bounds=BOUNDS)
    cc_pt = g.pick_safe_click_on_circle(cc, [Bp, Cp, Ap, Ap_low], bounds=BOUNDS)
    d.construct_intersection(cb_pt, cc_pt)
    d.label_point(Ap, "A'"); d.select_objects(cb_pt, cc_pt, Ap_low); d.hide_selected()
    d.construct_segment(Ap, Bp); d.style(color="green", pattern="solid", weight="medium")
    d.construct_segment(Ap, Cp)

    # Three internal bisectors ta', tb', tc' -> intersect with opposite sides, then hide bisector rays!
    d.construct_angle_bisector(Bp, Ap, Cp)
    d.construct_angle_bisector(Ap, Bp, Cp)
    d.construct_angle_bisector(Ap, Cp, Bp)
    Da = g.line_line_intersect(g.angle_bisector(Bp, Ap, Cp), g.Line(Bp, Cp))
    Db = g.line_line_intersect(g.angle_bisector(Ap, Bp, Cp), g.Line(Ap, Cp))
    Dc = g.line_line_intersect(g.angle_bisector(Ap, Cp, Bp), g.Line(Ap, Bp))
    d.construct_intersection(g.midpoint(Ap, Da), g.lerp(Bp, Cp, 0.25))
    d.construct_intersection(g.midpoint(Bp, Db), g.lerp(Ap, Cp, 0.25))
    d.construct_intersection(g.midpoint(Cp, Dc), g.lerp(Ap, Bp, 0.25))
    d.select_objects(g.midpoint(Ap, Da), g.midpoint(Bp, Db), g.midpoint(Cp, Dc)); d.hide_selected()
    d.construct_segment(Ap, Da); d.construct_segment(Bp, Db); d.construct_segment(Cp, Dc)
    lta, ltb, ltc = g.dist(Ap, Da), g.dist(Bp, Db), g.dist(Cp, Dc)

    # Construct ta' + tb' - tc' on ONE ray B' -> X!
    S1 = r.lay_off_on_ray(d, Bp, X, g.midpoint(Ap, Da), lta, hide_ray=False, hide_dir_pt=False, ray_already_exists=True)
    S2 = r.lay_off_on_ray(d, S1, X, g.midpoint(Bp, Db), ltb, hide_ray=False, hide_dir_pt=False, ray_already_exists=True)
    # Subtract tc' from S2 toward Bp via circle(S2, tc') n ray(Bp, X)!
    d.construct_circle_by_radius(S2, g.midpoint(Cp, Dc))
    c_tc = g.Circle(S2, ltc)
    S3 = (S2[0] - ltc, S2[1]); S3_r = (S2[0] + ltc, S2[1])
    ctc_pt = g.pick_safe_click_on_circle(c_tc, [Bp, Cp, S1, S2, S3, S3_r], bounds=BOUNDS)
    d.construct_intersection(ctc_pt, g.lerp(S2, X, 0.5))
    d.label_point(S3, "U"); d.select_objects(ctc_pt, S3_r); d.hide_selected()
    V = r.lay_off_on_ray(d, Bp, X, seg_s, ls, label="V", hide_ray=False, hide_dir_pt=True, ray_already_exists=True)

    # Scale A'B'C' from B' by factor (B'V) / (B'U)!
    d.construct_ray(Bp, Ap); d.style(color="sky", pattern="dashed", weight="thin")
    d.construct_segment(S3, Ap); d.construct_parallel(V, g.midpoint(S3, Ap))
    A = g.line_line_intersect(g.parallel_line(V, g.Line(S3, Ap)), g.Line(Bp, Ap))
    d.construct_intersection(g.midpoint(V, A), g.lerp(Ap, A, 0.5), "A")
    d.construct_parallel(A, g.midpoint(Ap, Cp))
    C = g.line_line_intersect(g.parallel_line(A, g.Line(Ap, Cp)), g.Line(Bp, X))
    d.construct_intersection(g.midpoint(A, C), g.lerp(V, X, 0.5), "C")

    r.draw_triangle(d, A, Bp, C, color="blue", weight="thick")
    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch02_s31_ex10.png")
    d.drag_vertex(s2, [(640, 340), (560, 340), (600, 340)], step_dur=0.55)
    d.finish_problem("sketches/ch02/s31_ex10_sim_ratios_bisectors.gsp")


# §31 Ex. 11: Triangle ABC given <A, bisector ta, and ratio BD:DC = p:q! (AB:AC = p:q -> parallel through D!)
def build_s31_11(d: GSPDriver) -> None:
    d.begin_problem("videos/ch02_s31_ex11_sim_A_ta_ratio.mp4")
    p1, p2, seg_p, lp = r.add_given_segment(d, (220, 200), (460, 200))  # p = 240
    q1, q2, seg_q, lq = r.add_given_segment(d, (220, 260), (400, 260))  # q = 180
    t1, t2, seg_t, lt = r.add_given_segment(d, (220, 320), (540, 320))  # ta = 320
    vA, ap1, ap2 = r.add_given_angle(d, (920, 310), len_ray=110, deg1=0, deg2=-58, label="A0")

    A, X = (740, 1020), (1560, 1020)
    d.add_point(A, "A"); d.add_point(X)
    d.construct_ray(A, X); d.style(color="sky", pattern="dashed", weight="thin")
    r_ab = r.copy_angle_to_ray(d, vA, ap1, ap2, A, X, same_orientation=True, ray_dst_exists=True)
    ux, uy = r_ab.direction()
    Bp = r.lay_off_on_ray(d, A, (A[0] + ux * 200, A[1] + uy * 200), seg_p, lp, label="B'",
                          hide_ray=False, hide_dir_pt=False, ray_already_exists=True)
    Cp = r.lay_off_on_ray(d, A, X, seg_q, lq, label="C'", hide_ray=False, hide_dir_pt=True, ray_already_exists=True)
    d.construct_segment(Bp, Cp); d.style(color="green", pattern="dashed", weight="medium")

    # Angle bisector of <B'AC' -> lay off AD = ta -> parallel through D to B'C' gives exact B, C!
    d.construct_angle_bisector(Bp, A, Cp); d.style(color="red", pattern="dashed", weight="medium")
    bis = g.angle_bisector(Bp, A, Cp); bx, by = bis.direction()
    D = r.lay_off_on_ray(d, A, (A[0] + bx * 200, A[1] + by * 200), seg_t, lt, label="D",
                         hide_ray=False, hide_dir_pt=False, ray_already_exists=True)
    d.construct_parallel(D, g.midpoint(Bp, Cp)); d.style(color="sky", pattern="dashed", weight="thin")
    par_d = g.parallel_line(D, g.Line(Bp, Cp))
    B = g.line_line_intersect(par_d, r_ab)
    C = g.line_line_intersect(par_d, g.Line(A, X))
    avoid = [A, Bp, Cp, D, B, C]
    d.construct_intersection(g.pick_safe_click_on_line(par_d, avoid, bounds=BOUNDS),
                             g.lerp(A, Bp, 0.5), "B")
    d.construct_intersection(g.pick_safe_click_on_line(par_d, avoid, bounds=BOUNDS), (C[0] + 100, C[1]), "C")

    r.draw_triangle(d, A, B, C, color="blue", weight="thick")
    d.construct_segment(A, D); d.style(color="red", pattern="solid", weight="medium")
    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch02_s31_ex11.png")
    d.drag_vertex(t2, [(590, 320), (490, 320), (540, 320)], step_dur=0.55)
    d.finish_problem("sketches/ch02/s31_ex11_sim_A_ta_ratio.gsp")


# §31 Ex. 12: Right triangle given perimeter 2p and ratio of squares of legs p : q!
def build_s31_12(d: GSPDriver) -> None:
    d.begin_problem("videos/ch02_s31_ex12_sim_right_tri_2p_sqratio.mp4")
    p1, p2, seg_p, lp = r.add_given_segment(d, (220, 200), (360, 200))    # p = 140
    q1, q2, seg_q, lq = r.add_given_segment(d, (220, 260), (460, 260))    # q = 240
    per1, per2, seg_per, lper = r.add_given_segment(d, (220, 320), (700, 320))  # 2p = 480

    # Similar right tri A'B'C' on ONE base ray B' -> X (zero overlapping segments on base!)
    Bp, X = (660, 960), (1720, 960)
    d.add_point(Bp, "B'"); d.add_point(X)
    d.construct_ray(Bp, X); d.style(color="sky", pattern="dashed", weight="thin")
    D = r.lay_off_on_ray(d, Bp, X, seg_p, lp, hide_ray=False, hide_dir_pt=False, ray_already_exists=True)
    Cp = r.lay_off_on_ray(d, D, X, seg_q, lq, label="C'", hide_ray=False, hide_dir_pt=False, ray_already_exists=True)
    # Get midpoint M of B'C' cleanly via Perp Bisector(B', C') n ray(B', X)!
    d.invoke_tool("Perp Bisector", Bp, Cp)
    M = g.midpoint(Bp, Cp)
    d.construct_intersection((M[0], M[1] - 110.0), g.lerp(Cp, X, 0.5))
    d.select_objects((M[0], M[1] - 110.0)); d.hide_selected()
    d.construct_circle(M, Bp); d.style(color="sky", pattern="dashed", weight="thin")
    thales = g.Circle(M, (lp + lq) / 2.0)
    d.construct_perp(D, g.lerp(Cp, X, 0.5))
    lh = math.sqrt(lp * lq)
    Ap = (D[0], D[1] - lh); Ap_low = (D[0], D[1] + lh)
    d.construct_intersection((D[0], Ap[1] - 70), g.pick_safe_click_on_circle(thales, [Bp, Cp, D, M, Ap, Ap_low], bounds=BOUNDS))
    d.label_point(Ap, "A'"); d.select_objects(Ap_low, M); d.hide_selected()
    d.construct_segment(Ap, Bp); d.style(color="green", pattern="solid", weight="medium")
    d.construct_segment(Ap, Cp)

    # Perimeter 2p' along ONE ray B'->X -> scale from B' by 2p / 2p'!
    U1 = r.lay_off_on_ray(d, Cp, X, g.midpoint(Ap, Cp), g.dist(Ap, Cp), hide_ray=False, hide_dir_pt=False, ray_already_exists=True)
    U2 = r.lay_off_on_ray(d, U1, X, g.midpoint(Ap, Bp), g.dist(Ap, Bp), label="U", hide_ray=False, hide_dir_pt=False, ray_already_exists=True)
    V = r.lay_off_on_ray(d, Bp, X, seg_per, lper, label="V", hide_ray=False, hide_dir_pt=True, ray_already_exists=True)
    d.construct_segment(U2, Ap); d.construct_parallel(V, g.midpoint(U2, Ap))
    A = g.line_line_intersect(g.parallel_line(V, g.Line(U2, Ap)), g.Line(Bp, Ap))
    d.construct_intersection(g.midpoint(V, A), g.lerp(Bp, Ap, 0.35), "A")
    d.construct_parallel(A, g.midpoint(Ap, Cp))
    C = g.line_line_intersect(g.parallel_line(A, g.Line(Ap, Cp)), g.Line(Bp, X))
    d.construct_intersection(g.midpoint(A, C), g.lerp(U2, X, 0.5), "C")

    r.draw_triangle(d, A, Bp, C, color="blue", weight="thick")
    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch02_s31_ex12.png")
    d.drag_vertex(per2, [(740, 320), (650, 320), (700, 320)], step_dur=0.55)
    d.finish_problem("sketches/ch02/s31_ex12_sim_right_tri_2p_sqratio.gsp")


# §31 Ex. 13: Triangle ABC given area (square side s) and angles alpha, beta of median AMa with AB, AC!
def build_s31_13(d: GSPDriver) -> None:
    d.begin_problem("videos/ch02_s31_ex13_sim_area_median_angles.mp4")
    s1, s2, seg_s, ls = r.add_given_segment(d, (220, 200), (460, 200))  # s = 240 -> area = s^2
    # Adjacent angles beta = 24 deg, alpha = 42 deg at vA -> sum A = 66 deg (A' strictly inside B'-C', lh ~ 168 != la2=140!)
    vA = (740, 310); p0 = (860, 310)
    p1 = (round(740 + 120 * math.cos(math.radians(-24))), round(310 + 120 * math.sin(math.radians(-24))))
    p2 = (round(740 + 120 * math.cos(math.radians(-66))), round(310 + 120 * math.sin(math.radians(-66))))
    d.add_point(vA, "A0"); d.add_point(p0); d.add_point(p1); d.add_point(p2)
    for pt in [p0, p1, p2]:
        d.construct_segment(vA, pt); d.style(color="red", pattern="solid", weight="medium")

    # Trial similar tri A'B'C' on base B'C' = 280 via Ch. I §14 Ex. 21!
    Bp, Cp = (660, 980), (940, 980)
    d.add_point(Bp, "B'"); d.add_point(Cp, "C'")
    d.construct_segment(Bp, Cp)
    Ma = g.midpoint(Bp, Cp); d.construct_midpoint(Ma)
    _, c_loc7 = r.construct_locus7_circle(d, Bp, Cp, vA, p0, p2, above=True, seg_ab_exists=True, color="sky")
    ray_bk = r.copy_angle_to_ray(d, vA, p1, p2, Bp, Cp, same_orientation=False, ray_dst_exists=True)
    k_pts = g.line_circle_intersect(ray_bk, c_loc7)
    K = k_pts[0] if g.dist(k_pts[0], Bp) > g.dist(k_pts[1], Bp) else k_pts[1]
    ux, uy = ray_bk.direction()
    d.construct_intersection((Bp[0] + ux * (g.dist(Bp, K) * 0.5), Bp[1] + uy * (g.dist(Bp, K) * 0.5)),
                             g.pick_safe_click_on_circle(c_loc7, [Bp, Cp, Ma, K], bounds=BOUNDS))
    d.construct_line(K, Ma)
    a_pts = g.line_circle_intersect(g.Line(K, Ma), c_loc7)
    Ap = a_pts[0] if g.dist(a_pts[0], K) > g.dist(a_pts[1], K) else a_pts[1]
    d.construct_intersection(g.pick_safe_click_on_line(g.Line(K, Ma), [Bp, Cp, Ma, K, Ap], bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_loc7, [Bp, Cp, Ma, K, Ap], bounds=BOUNDS))
    d.label_point(Ap, "A'")
    d.construct_segment(Ap, Bp); d.style(color="green", pattern="solid", weight="medium")
    d.construct_segment(Ap, Cp)

    # Side m' of square equivalent to A'B'C': m' = sqrt((B'C'/2) * h') via mean proportional!
    d.construct_perp(Ap, g.lerp(Bp, Cp, 0.25))
    Ha = (Ap[0], Bp[1])
    d.construct_intersection(g.midpoint(Ap, Ha), g.lerp(Bp, Cp, 0.25))
    d.construct_segment(Ap, Ha); lh = g.dist(Ap, Ha)
    # Hide seg(Bp, Cp) temporarily so seg(Bp, Ma) has zero overlap when laying off la2!
    d.select_objects(g.lerp(Bp, Cp, 0.75)); d.hide_selected()
    d.construct_segment(Bp, Ma); la2 = g.dist(Bp, Ma)

    # Mean prop m' = sqrt(la2 * lh) on ONE ray from P0 -> right!
    P0 = (1200, 480); d.add_point(P0)
    P1 = r.lay_off_on_ray(d, P0, (1760, 480), g.midpoint(Bp, Ma), la2, hide_ray=False, hide_dir_pt=False)
    P2 = r.lay_off_on_ray(d, P1, (1760, 480), g.midpoint(Ap, Ha), lh, hide_ray=True, hide_dir_pt=True, ray_already_exists=True)
    # Hide seg(Bp, Ma) and restore seg(Bp, Cp) cleanly!
    d.select_objects(g.midpoint(Bp, Ma)); d.hide_selected()
    d.construct_segment(Bp, Cp)
    d.construct_segment(P0, P2); Mp = g.midpoint(P0, P2); d.construct_midpoint(g.lerp(P0, P1, 0.5))
    d.construct_circle(Mp, P0); c_mp = g.Circle(Mp, (la2 + lh) / 2.0)
    d.construct_perp(P1, g.midpoint(P0, P1))
    lm = math.sqrt(la2 * lh)
    Km = (P1[0], P1[1] - lm); Km_low = (P1[0], P1[1] + lm)
    d.construct_intersection(g.pick_safe_click_on_circle(c_mp, [P0, P1, P2, Mp, Km, Km_low], bounds=BOUNDS),
                             (P1[0], Km[1] - 40))
    d.select_objects(Km_low, Mp); d.hide_selected()
    d.construct_segment(P1, Km)

    # Scale A'B'C' from B' by factor s / m' on clean ray B' -> X! (Use lerp(Bp, Cp, 0.75) so we never click point Ma!)
    O0, Xc, lc = _fourth_prop(d, (1180, 760), g.midpoint(P1, Km), lm, seg_s, ls, g.lerp(Bp, Cp, 0.75), g.dist(Bp, Cp))
    d.select_objects(g.lerp(Bp, Cp, 0.75)); d.hide_selected()
    X = (1580, 980); d.add_point(X)
    C = r.lay_off_on_ray(d, Bp, X, g.midpoint(O0, Xc), lc, label="C", hide_ray=True, hide_dir_pt=True, ray_already_exists=False)
    d.construct_ray(Bp, Ap); d.style(color="sky", pattern="dashed", weight="thin")
    d.construct_parallel(C, g.midpoint(Ap, Cp))
    A = g.line_line_intersect(g.parallel_line(C, g.Line(Ap, Cp)), g.Line(Bp, Ap))
    d.construct_intersection(g.midpoint(C, A), g.lerp(Ap, A, 0.5), "A")

    r.draw_triangle(d, A, Bp, C, color="blue", weight="thick")
    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch02_s31_ex13.png")
    d.drag_vertex(s2, [(490, 200), (420, 200), (460, 200)], step_dur=0.55)
    d.finish_problem("sketches/ch02/s31_ex13_sim_area_median_angles.gsp")


# §31 Ex. 14: Parallelogram given ratios a : d1 : d2 = p : q : r and area (= s^2)!
def build_s31_14(d: GSPDriver) -> None:
    d.begin_problem("videos/ch02_s31_ex14_sim_parallelogram_area.mp4")
    p1, p2, seg_p, lp = r.add_given_segment(d, (220, 190), (440, 190))  # a' = 220
    q1, q2, seg_q, lq = r.add_given_segment(d, (220, 240), (540, 240))  # d1' = 320 -> d1'/2 = 160
    r1, r2, seg_r, lr = r.add_given_segment(d, (220, 290), (480, 290))  # d2' = 260 -> d2'/2 = 130
    s1, s2, seg_s, ls = r.add_given_segment(d, (220, 340), (480, 340))  # s = 260 -> area = s^2

    mq = g.midpoint(q1, q2); d.construct_midpoint(mq)
    d.select_objects(g.lerp(mq, q2, 0.5)); d.hide_selected()
    d.construct_segment(q1, mq)
    mr = g.midpoint(r1, r2); d.construct_midpoint(mr)
    d.select_objects(g.lerp(mr, r2, 0.5)); d.hide_selected()
    d.construct_segment(r1, mr)

    # Trial similar parallelogram A'B'C'D' on ONE base ray A' -> X!
    Ap, X = (660, 1020), (1600, 1020)
    d.add_point(Ap, "A'"); d.add_point(X)
    d.construct_ray(Ap, X); d.style(color="sky", pattern="dashed", weight="thin")
    Bp = r.lay_off_on_ray(d, Ap, X, seg_p, lp, label="B'", hide_ray=False, hide_dir_pt=False, ray_already_exists=True)
    d.construct_circle_by_radius(Ap, g.midpoint(q1, mq)); d.construct_circle_by_radius(Bp, g.midpoint(r1, mr))
    ca, cb = g.Circle(Ap, lq / 2.0), g.Circle(Bp, lr / 2.0)
    o_pts = g.circle_circle_intersect(ca, cb)
    Op = o_pts[0] if o_pts[0][1] < o_pts[1][1] else o_pts[1]
    Op_low = o_pts[1] if Op == o_pts[0] else o_pts[0]
    ca_pt = g.pick_safe_click_on_circle(ca, [Ap, Bp, Op, Op_low], bounds=BOUNDS)
    cb_pt = g.pick_safe_click_on_circle(cb, [Ap, Bp, Op, Op_low], bounds=BOUNDS)
    d.construct_intersection(ca_pt, cb_pt)
    d.select_objects(ca_pt, cb_pt, Op_low); d.hide_selected()

    Cp = r.reflect_point_across_point(d, Ap, Op, label="C'")
    Dp = r.reflect_point_across_point(d, Bp, Op, label="D'")
    for u, v in [(Bp, Cp), (Cp, Dp), (Dp, Ap)]:
        d.construct_segment(u, v); d.style(color="green", pattern="solid", weight="medium")

    # Side m' of square equiv to A'B'C'D': m' = sqrt(a' * h')!
    d.construct_perp(Dp, g.lerp(Bp, X, 0.5))
    Hd = (Dp[0], Ap[1])
    d.construct_intersection(g.midpoint(Dp, Hd), g.lerp(Bp, X, 0.5))
    d.construct_segment(Dp, Hd); lh = g.dist(Dp, Hd)

    P0 = (1180, 460); d.add_point(P0)
    P1 = r.lay_off_on_ray(d, P0, (1760, 460), seg_p, lp, hide_ray=False, hide_dir_pt=False)
    P2 = r.lay_off_on_ray(d, P1, (1760, 460), g.midpoint(Dp, Hd), lh, hide_ray=True, hide_dir_pt=True, ray_already_exists=True)
    d.construct_segment(P0, P2); Mp = g.midpoint(P0, P2); d.construct_midpoint(Mp)
    d.construct_circle(Mp, P0); c_mp = g.Circle(Mp, (lp + lh) / 2.0)
    d.construct_perp(P1, g.midpoint(P0, P1))
    lm = math.sqrt(lp * lh)
    Km = (P1[0], P1[1] - lm); Km_low = (P1[0], P1[1] + lm)
    d.construct_intersection(g.pick_safe_click_on_circle(c_mp, [P0, P1, P2, Mp, Km, Km_low], bounds=BOUNDS),
                             (P1[0], Km[1] - 40))
    d.select_objects(Km_low, Mp); d.hide_selected()
    d.construct_segment(P1, Km)

    # Scale from A' by factor s / m' along ONE ray A' -> X!
    O0, Xb, lb = _fourth_prop(d, (1180, 740), g.midpoint(P1, Km), lm, seg_s, ls, seg_p, lp)
    B = r.lay_off_on_ray(d, Ap, X, g.midpoint(O0, Xb), lb, label="B", hide_ray=False, hide_dir_pt=True, ray_already_exists=True)
    d.construct_ray(Ap, Cp); d.construct_ray(Ap, Dp)
    d.construct_parallel(B, g.midpoint(Bp, Cp))
    C = g.line_line_intersect(g.parallel_line(B, g.Line(Bp, Cp)), g.Line(Ap, Cp))
    d.construct_intersection(g.midpoint(B, C), g.lerp(Cp, C, 0.5), "C")
    d.construct_parallel(C, g.midpoint(Cp, Dp))
    D = g.line_line_intersect(g.parallel_line(C, g.Line(Cp, Dp)), g.Line(Ap, Dp))
    d.construct_intersection(g.midpoint(C, D), g.lerp(Dp, D, 0.5), "D")

    for u, v in [(Ap, B), (B, C), (C, D), (D, Ap)]:
        d.construct_segment(u, v); d.style(color="blue", pattern="solid", weight="thick")
    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch02_s31_ex14.png")
    d.drag_vertex(s2, [(515, 340), (445, 340), (480, 340)], step_dur=0.55)
    d.finish_problem("sketches/ch02/s31_ex14_sim_parallelogram_area.gsp")


# §31 Ex. 15: Tangent to circle (O, R) between two radii OA, OB divided by contact point T in ratio p : q!
def build_s31_15(d: GSPDriver) -> None:
    d.begin_problem("videos/ch02_s31_ex15_sim_tangent_divided_ratio.mp4")
    p1, p2, seg_p, lp = r.add_given_segment(d, (220, 200), (350, 200))  # p = 130
    q1, q2, seg_q, lq = r.add_given_segment(d, (220, 260), (450, 260))  # q = 230

    # Circle (O, R=200) on right with two radii OA, OB at 70 deg!
    O = (1280, 960)
    A = (1480, 960)  # 0 deg
    B = (1280 + 200 * math.cos(math.radians(-70)), 960 + 200 * math.sin(math.radians(-70)))
    d.add_point(O, "O"); d.add_point(A, "A"); d.add_point(B, "B")
    c_o = g.Circle(O, 200.0)
    d.construct_circle(O, A); d.style(color="black", pattern="solid", weight="thick")
    # Draw segments OA, OB first so construct_locus7_circle selects a genuine SEGMENT for Circle-By-Radius!
    d.construct_segment(O, A); d.style(color="black", pattern="solid", weight="medium")
    d.construct_segment(O, B); d.style(color="black", pattern="solid", weight="medium")

    # Left: auxiliary segment P'T' = p, T'Q' = q -> O' = (perp at T') n Locus 7(P', Q', <AOB)!
    Pp, X = (460, 760), (1040, 760)
    d.add_point(Pp, "P'"); d.add_point(X)
    d.construct_ray(Pp, X); d.style(color="sky", pattern="dashed", weight="thin")
    Tp = r.lay_off_on_ray(d, Pp, X, seg_p, lp, label="T'", hide_ray=False, hide_dir_pt=False, ray_already_exists=True)
    Qp = r.lay_off_on_ray(d, Tp, X, seg_q, lq, label="Q'", hide_ray=True, hide_dir_pt=True, ray_already_exists=True)
    d.construct_segment(Pp, Qp); d.style(color="sky", pattern="dashed", weight="thin")

    _, c_loc7 = r.construct_locus7_circle(d, Pp, Qp, O, A, B, above=True, seg_ab_exists=True, color="green")
    d.construct_perp(Tp, g.lerp(Pp, Qp, 0.85)); d.style(color="sky", pattern="dashed", weight="thin")
    l_pt = g.perp_line(Tp, g.Line(Pp, Qp))
    o_pts = g.line_circle_intersect(l_pt, c_loc7)
    Op = o_pts[0] if o_pts[0][1] < o_pts[1][1] else o_pts[1]
    Op_low = o_pts[1] if Op == o_pts[0] else o_pts[0]
    avoid = [Pp, Tp, Qp, Op, Op_low]
    d.construct_intersection(g.pick_safe_click_on_line(l_pt, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_loc7, avoid, bounds=BOUNDS))
    d.label_point(Op, "O'"); d.select_objects(Op_low); d.hide_selected()
    d.construct_segment(Op, Pp); d.construct_segment(Op, Tp)

    # Hide seg(O, A) & seg(O, B) and replace with rays OA, OB BEFORE copy_angle_to_ray so circle(O, dist(O',P') > 200) intersects ray(O, A)!
    d.select_objects(g.midpoint(O, A), g.midpoint(O, B)); d.hide_selected()
    d.construct_ray(O, A); d.style(color="black", pattern="solid", weight="medium")
    d.construct_ray(O, B); d.style(color="black", pattern="solid", weight="medium")

    # Copy angle <P' O' T' onto ray O -> A at O (UP into angle AOB -> same_orientation=True!)
    ray_ot = r.copy_angle_to_ray(d, Op, Pp, Tp, O, A, same_orientation=True, ray_dst_exists=True)
    d.style(color="green", pattern="dashed", weight="medium")
    ux, uy = ray_ot.direction()
    T = (O[0] + ux * 200.0, O[1] + uy * 200.0)
    d.construct_intersection((O[0] + ux * 280.0, O[1] + uy * 280.0),
                             g.pick_safe_click_on_circle(c_o, [O, A, B, T], bounds=BOUNDS), "T")

    # Intersect tangent at T with rays OA, OB -> P, Q with PT : TQ == p : q!!
    d.construct_perp(T, g.midpoint(O, T)); d.style(color="blue", pattern="solid", weight="thick")
    tan_t = g.perp_line(T, ray_ot)
    P = g.line_line_intersect(tan_t, g.Line(O, A))
    Q = g.line_line_intersect(tan_t, g.Line(O, B))
    d.construct_intersection(g.midpoint(T, P), (P[0] + 80, P[1]), "P")
    d.construct_intersection(g.midpoint(T, Q), g.lerp(B, Q, 0.5), "Q")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch02_s31_ex15.png")
    d.drag_vertex(p2, [(380, 200), (320, 200), (350, 200)], step_dur=0.55)
    d.finish_problem("sketches/ch02/s31_ex15_sim_tangent_divided_ratio.gsp")


# §31 Ex. 16: In circle (O, R) inscribe isosceles tri ABC (AB=AC) given sum of base + altitude = s!
# (Lay off AS = s along diameter AD, perp AK = s/2 at A -> line SK meets (O) at C -> reflect C across AD -> B!)
def build_s31_16(d: GSPDriver) -> None:
    d.begin_problem("videos/ch02_s31_ex16_inscribe_isosceles_sum.mp4")
    s1, s2, seg_s, ls = r.add_given_segment(d, (220, 200), (800, 200))  # s = 580
    ms = g.midpoint(s1, s2); d.construct_midpoint(ms)
    # Hide full seg(s1, s2) so seg(s1, ms) = s/2 has ZERO overlap!
    d.select_objects(g.lerp(ms, s2, 0.5)); d.hide_selected()
    d.construct_segment(s1, ms); half_s = g.midpoint(s1, ms)

    O, A, D_bot = (980, 740), (980, 500), (980, 1340)  # R = 240, A at top, D_bot well below S=(980, 1080)!
    d.add_point(O, "O"); d.add_point(A, "A"); d.add_point(D_bot)
    c_o = g.Circle(O, 240.0)
    d.construct_circle(O, A); d.style(color="black", pattern="solid", weight="thick")
    d.construct_ray(A, D_bot); d.style(color="sky", pattern="dashed", weight="thin")

    # Lay off AS = s/2 + s/2 = 580 downward along ONE ray A -> D_bot!
    S1 = r.lay_off_on_ray(d, A, D_bot, half_s, ls / 2.0, hide_ray=False, hide_dir_pt=False, ray_already_exists=True)
    S = r.lay_off_on_ray(d, S1, D_bot, half_s, ls / 2.0, label="S", hide_ray=False, hide_dir_pt=True, ray_already_exists=True)
    d.select_objects(S1); d.hide_selected()

    # Erect perp at A to AO, lay off AK = s/2 to the right -> line SK meets (O, A) at C!
    d.construct_perp(A, g.midpoint(A, O)); d.style(color="sky", pattern="dashed", weight="thin")
    K = r.lay_off_on_ray(d, A, (1400, A[1]), half_s, ls / 2.0, label="K", hide_ray=True, hide_dir_pt=True, ray_already_exists=False)
    d.construct_line(S, K); d.style(color="green", pattern="dashed", weight="medium")
    l_sk = g.Line(S, K)
    c_pts = g.line_circle_intersect(l_sk, c_o)
    C = c_pts[0] if c_pts[0][1] > c_pts[1][1] else c_pts[1]
    C_other = c_pts[1] if C == c_pts[0] else c_pts[0]
    avoid = [O, A, S, K, C, C_other]
    d.construct_intersection(g.pick_safe_click_on_line(l_sk, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_o, avoid, bounds=BOUNDS))
    d.label_point(C, "C"); d.select_objects(C_other); d.hide_selected()

    # Reflect C across diameter AO -> vertex B!
    d.select_objects(g.midpoint(A, O)); d.transform("mark_mirror")
    d.select_objects(C); d.transform("reflect")
    d.show_labels(); d.rename_selected_label("B")
    B = (2 * O[0] - C[0], C[1])

    r.draw_triangle(d, A, B, C, color="blue", weight="thick")
    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch02_s31_ex16.png")
    d.drag_vertex(s2, [(860, 200), (720, 200), (800, 200)], step_dur=0.55)
    d.finish_problem("sketches/ch02/s31_ex16_inscribe_isosceles_sum.gsp")


# §31 Ex. 17: Triangle ABC given a, A, and m*b + n*c = s (for m=2, n=1: 2b + c = s -> b + c/2 = s/2)!
def build_s31_17(d: GSPDriver) -> None:
    d.begin_problem("videos/ch02_s31_ex17_sim_tri_a_A_linear_sides.mp4")
    a1, a2, seg_a, la = r.add_given_segment(d, (220, 200), (500, 200))  # a = 280
    s1, s2, seg_s, ls = r.add_given_segment(d, (220, 260), (580, 260))  # s/2 = b + c/2 = 360
    vA, ap1, ap2 = r.add_given_angle(d, (880, 340), len_ray=110, deg1=0, deg2=-58, label="A0")

    # Build shape triangle A0 B0 E0 with E0-A0 = 100 (c/2), A0-B0 = 200 (c) at exterior angle 180 - A -> <A0 E0 B0 = phi!
    E0 = (1140, 380); A0 = (1240, 380); X0 = (1500, 380)
    d.add_point(E0, "E0"); d.add_point(A0, "A0'"); d.add_point(X0)
    d.construct_segment(E0, A0); d.construct_ray(A0, X0)
    r_b0 = r.copy_angle_to_ray(d, vA, ap1, ap2, A0, X0, same_orientation=True, ray_dst_exists=True)
    u0x, u0y = r_b0.direction()
    # Intersect circle(A0, E0) (radius 100) with r_b0 -> B0_1, then reflect A0 across B0_1 -> B0 (dist = 200 = 2*E0A0)!
    d.construct_circle(A0, E0); c_a0 = g.Circle(A0, 100.0)
    B0_1 = (A0[0] + u0x * 100.0, A0[1] + u0y * 100.0)
    ca0_pt = g.pick_safe_click_on_circle(c_a0, [E0, A0, X0, B0_1], bounds=BOUNDS)
    d.construct_intersection(ca0_pt, (A0[0] + u0x * 55.0, A0[1] + u0y * 55.0))
    d.select_objects(ca0_pt); d.hide_selected()
    B0 = r.reflect_point_across_point(d, A0, B0_1, label="B0'")
    # Hide r_b0 before drawing seg(A0, B0) so zero overlap!
    d.select_objects((A0[0] + u0x * 55.0, A0[1] + u0y * 55.0)); d.hide_selected()
    d.construct_segment(E0, B0); d.construct_segment(A0, B0)
    d.select_objects(X0, B0_1); d.hide_selected()

    # Auxiliary triangle BCE: CE = s/2 = 360, BC = a = 280, <BEC = <A0 E0 B0 (= phi)!
    E, X = (740, 960), (1560, 960)
    d.add_point(E, "E"); d.add_point(X)
    C = r.lay_off_on_ray(d, E, X, seg_s, ls, label="C")
    d.construct_segment(E, C); d.style(color="sky", pattern="dashed", weight="medium")

    # Ray EB at angle phi (<A0-E0-B0) above EC meets circle (C, a) at B!
    ray_eb = r.copy_angle_to_ray(d, E0, A0, B0, E, C, same_orientation=True, ray_dst_exists=True)
    d.style(color="green", pattern="dashed", weight="medium")
    d.construct_circle_by_radius(C, seg_a); d.style(color="green", pattern="dashed", weight="medium")
    c_a = g.Circle(C, la)
    b_pts = g.line_circle_intersect(ray_eb, c_a)
    B = b_pts[0] if g.dist(b_pts[0], E) < g.dist(b_pts[1], E) else b_pts[1]
    B_other = b_pts[1] if B == b_pts[0] else b_pts[0]
    ux, uy = ray_eb.direction()
    avoid = [E, C, B, B_other]
    d.construct_intersection((E[0] + ux * (g.dist(E, B) * 0.5), E[1] + uy * (g.dist(E, B) * 0.5)),
                             g.pick_safe_click_on_circle(c_a, avoid, bounds=BOUNDS))
    d.label_point(B, "B"); d.select_objects(B_other); d.hide_selected()

    # Parallel through B to A0 B0 meets CE at EXACT vertex A (so AE = c/2, AC + AE = b + c/2 = s/2)!
    d.construct_parallel(B, g.midpoint(A0, B0)); d.style(color="sky", pattern="dashed", weight="thin")
    par_b = g.parallel_line(B, g.Line(A0, B0))
    A = g.line_line_intersect(par_b, g.Line(E, C))
    d.construct_intersection(g.midpoint(B, A), g.lerp(A, C, 0.5), "A")

    r.draw_triangle(d, A, B, C, color="blue", weight="thick")
    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch02_s31_ex17.png")
    d.drag_vertex(a2, [(540, 200), (460, 200), (500, 200)], step_dur=0.55)
    d.finish_problem("sketches/ch02/s31_ex17_sim_tri_a_A_linear_sides.gsp")


# §31 Ex. 18: Prop — two triangles with equal angle (<A = <A') and supplementary angle (<B + <B' = 180) -> a:a' = b:b'!
def build_s31_18(d: GSPDriver) -> None:
    d.begin_problem("videos/ch02_s31_ex18_prop_supp_angles_ratio.mp4")
    # Place tri ABC (black) and point P on BC with AP = AB (circle (A, B) n BC) -> tri APC has <C = <C and <APC = 180 - <B!
    # Dilate tri APC from C by 1/2 (midpoints!) -> tri A'P'C has <C = <C, <P' + <B = 180, and AB:A'P' = AC:A'C!
    A, B, C = (780, 660), (640, 980), (1400, 980)
    d.add_point(A, "A"); d.add_point(B, "B"); d.add_point(C, "C")
    r.draw_triangle(d, A, B, C, color="black", weight="thick")

    d.construct_circle(A, B); d.style(color="green", pattern="dashed", weight="medium")
    c_a = g.Circle(A, g.dist(A, B))
    p_pts = g.line_circle_intersect(g.Line(B, C), c_a)
    P = p_pts[0] if g.dist(p_pts[0], B) > g.dist(p_pts[1], B) else p_pts[1]
    d.construct_intersection(g.pick_safe_click_on_circle(c_a, [A, B, C, P], bounds=BOUNDS), g.lerp(B, C, 0.75), "P")
    d.construct_segment(A, P); d.style(color="red", pattern="dashed", weight="medium")

    # Scaled copy A' P' C (midpoints of CA, CP -> clearly distinct second triangle!)
    Ap = g.midpoint(C, A); d.construct_midpoint(Ap, "A'")
    Pp = g.midpoint(C, P); d.construct_midpoint(Pp, "B'")
    r.draw_triangle(d, Ap, Pp, C, color="blue", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch02_s31_ex18.png")
    d.drag_vertex(A, [(830, 680), (730, 640), (780, 660)], step_dur=0.55)
    d.finish_problem("sketches/ch02/s31_ex18_prop_supp_angles_ratio.gsp")


def main() -> None:
    which = sys.argv[1:] or [
        "s31_01", "s31_02", "s31_03", "s31_04", "s31_05", "s31_07", "s31_08",
        "s31_09", "s31_10", "s31_11", "s31_12", "s31_13", "s31_14", "s31_15",
        "s31_16", "s31_17", "s31_18",
    ]
    host, port, pw = discover_vnc_endpoint()
    vnc = VNCClient(host, port, pw)
    vnc.connect()
    d = GSPDriver(vnc, speed=1.20)
    jobs = {
        "s31_01": build_s31_01, "s31_02": build_s31_02, "s31_03": build_s31_03,
        "s31_04": build_s31_04, "s31_05": build_s31_05, "s31_07": build_s31_07,
        "s31_08": build_s31_08, "s31_09": build_s31_09, "s31_10": build_s31_10,
        "s31_11": build_s31_11, "s31_12": build_s31_12, "s31_13": build_s31_13,
        "s31_14": build_s31_14, "s31_15": build_s31_15, "s31_16": build_s31_16,
        "s31_17": build_s31_17, "s31_18": build_s31_18,
    }
    for key in which:
        print(f"=== Running {key} ===", flush=True)
        jobs[key](d)
    vnc.close()
    print("CH2 SEC 31 COMPLETE!", flush=True)


if __name__ == "__main__":
    main()

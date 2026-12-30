#!/usr/bin/env python3
"""
Chapter III — Miscellaneous Exercises Part 2 (pp. 122–123, Exercises 94–114)
21 dynamic Euclidean constructions built live in Geometer's Sketchpad 5.11.
Completes ALL 297 exercises of Chapter III!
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


def _tri(
    d: GSPDriver,
    A: g.Pt = (920, 310),
    B: g.Pt = (560, 1020),
    C: g.Pt = (1460, 980),
) -> tuple[g.Pt, g.Pt, g.Pt]:
    d.add_point(A, "A"); d.add_point(B, "B"); d.add_point(C, "C")
    for U, V in [(A, B), (B, C), (C, A)]:
        d.construct_segment(U, V); d.style(color="blue", pattern="solid", weight="thick")
    return A, B, C


def _fourth_prop_on_ray(
    d: GSPDriver,
    O: g.Pt,
    u_dir: g.Pt,
    v_dir: g.Pt,
    seg_a_click: g.Pt, len_a: float,
    seg_b_click: g.Pt, len_b: float,
    seg_c_click: g.Pt, len_c: float,
    label: str = "X",
    hide_u_ray: bool = True,
) -> g.Pt:
    Pa = r.lay_off_on_ray(d, O, u_dir, seg_a_click, len_a, hide_ray=False, hide_dir_pt=False, ray_already_exists=False)
    Pb = r.lay_off_on_ray(d, O, u_dir, seg_b_click, len_b, hide_ray=hide_u_ray, hide_dir_pt=False, ray_already_exists=True)
    Pc = r.lay_off_on_ray(d, O, v_dir, seg_c_click, len_c, hide_ray=False, hide_dir_pt=False, ray_already_exists=False)
    d.construct_segment(Pa, Pc); d.style(color="sky", pattern="solid", weight="thin")
    # Pa-Pc is ALREADY selected; add Pb directly so parallel line is guaranteed parallel to Pa-Pc!
    d.select_objects(Pb, clear_first=False)
    d.construct("parallel_line"); d.style(color="sky", pattern="solid", weight="thin")
    l_par = g.parallel_line(Pb, g.Line(Pa, Pc))
    l_v = g.Line(O, v_dir)
    X = g.line_line_intersect(l_par, l_v)
    # l_par is ALREADY selected; add ray O->v_dir directly!
    d.select_objects(g.pick_safe_click_on_ray(O, v_dir, [O, v_dir, Pc, X], bounds=BOUNDS), clear_first=False)
    d.construct("intersection")
    d.show_labels(); d.rename_selected_label(label)
    d.deselect()
    X = r.find_actual_dot(d, X, radius=30)
    return X


def _arc_subtending_angle(
    d: GSPDriver,
    P: g.Pt,
    Q: g.Pt,
    W: g.Pt,
    d1: g.Pt,
    d2: g.Pt,
    upper: bool = True,
    lbl: str = "O",
) -> tuple[g.Pt, g.Circle]:
    d.construct_segment(P, Q); d.style(color="sky", weight="thin")
    M = g.midpoint(P, Q); d.construct_midpoint(M)
    d.construct_perp(M, g.lerp(P, Q, 0.25)); d.style(color="sky", weight="thin")
    l_pb = g.perp_line(M, g.Line(P, Q))
    d.construct_perp(P, g.lerp(P, Q, 0.25)); d.style(color="sky", weight="thin")
    v = g.sub(Q, P)
    n = (-v[1], v[0])
    if (upper and n[1] > 0) or (not upper and n[1] < 0):
        n = (-n[0], -n[1])
    Qp = g.add(P, g.scale(g.unit(n), 150))
    d.add_point(Qp)
    d.select_objects(g.add(P, g.scale(g.unit(n), -180.0))); d.hide_selected()
    sign_src = g.cross(g.sub(d1, W), g.sub(d2, W))
    sign_q = g.cross(g.sub(Qp, P), g.sub(Q, P))
    same_ori = (sign_src * sign_q) > 0
    l_pu = r.copy_angle_to_ray(d, W, d1, d2, P, Qp, same_orientation=same_ori, ray_dst_exists=False)
    U = g.line_line_intersect(l_pu, l_pb)
    d.select_objects(g.pick_safe_click_on_line(l_pb, [M, U], bounds=BOUNDS), clear_first=False)
    d.construct("intersection")
    d.show_labels(); d.rename_selected_label(lbl)
    U = r.find_actual_dot(d, U, radius=35)
    d.construct_circle(U, P); d.style(color="purple", pattern="solid", weight="medium")
    return U, g.Circle(U, g.dist(U, P))


# ============================================================================
# MISCELLANEOUS EXERCISES PART 2 (Ex. 94–114)
# ============================================================================

def build_rev_94(d: GSPDriver) -> None:
    """Ch. III Misc Ex. 94: Altitudes AD, BE, BL perp DE: LB^2 = LD*LE iff CA = CB (isosceles at C)."""
    d.begin_problem("videos/ch03_rev_ex94_altitudes_BL_perp_DE_isosceles.mp4")
    # Dynamic isosceles triangle with CA = CB (C on perp bisector of AB)!
    A, B = (620, 1020), (1420, 1020)
    d.add_point(A, "A"); d.add_point(B, "B")
    d.construct_segment(A, B); d.style(color="blue", weight="thick")
    d.invoke_tool("Perp Bisector", A, B)
    C = (1020, 300)
    d.add_point(C, "C")
    d.construct_segment(C, A); d.style(color="blue", weight="thick")
    d.construct_segment(C, B); d.style(color="blue", weight="thick")

    # Altitudes AD (to BC) and BE (to CA)
    d.construct_perp(A, g.lerp(B, C, 0.35)); d.style(color="green", weight="medium")
    d.construct_perp(B, g.lerp(C, A, 0.35)); d.style(color="green", weight="medium")
    D = g.Line(B, C).project(A); E = g.Line(C, A).project(B)
    d.construct_intersection(g.midpoint(A, D), g.lerp(B, C, 0.35), "D")
    d.construct_intersection(g.midpoint(B, E), g.lerp(C, A, 0.35), "E")
    d.construct_line(D, E); d.style(color="orange", weight="thick")

    # BL perp DE -> L, and right-angle verification (LB^2 = LD*LE: semicircle on DE / circle on diameter!)
    d.construct_perp(B, g.midpoint(D, E)); d.style(color="red", weight="thick")
    L = g.Line(D, E).project(B)
    d.construct_intersection(g.midpoint(B, L), g.pick_safe_click_on_line(g.Line(D, E), [D, E, L], bounds=BOUNDS), "L")
    # Show circle through D, E, B? No, LB^2 = LD*LE with L OUTSIDE DE means circle through B tangent to...?
    # Actually LB^2 = LD*LE with L outside DE means LB is tangent to the circle through D, E with center on perp to LB!
    # Show right triangle / equal segments: DE || AB and LD = CD*cos? Even better, show circumcircle of A,B,D,E (diameter AB)!
    Mab = g.midpoint(A, B); d.construct_midpoint(Mab)
    d.construct_circle(Mab, A); d.style(color="purple", pattern="dashed", weight="thin")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_rev_ex94.png")
    d.drag_vertex(C, [(1020, 220), (1020, 460), C], step_dur=0.55)
    d.finish_problem("sketches/ch03/rev_ex94_altitudes_BL_perp_DE_isosceles.gsp")


def build_rev_95(d: GSPDriver) -> None:
    """Ch. III Misc Ex. 95: Homothetic tri A'B'C' (center S), symmetrics A'',B'',C'' across side mediators => circle A1B1C1 passes through S with center on Euler line."""
    d.begin_problem("videos/ch03_rev_ex95_homothetic_reflected_circle_through_S_Euler.mp4")
    A, B, C = _tri(d, (920, 380), (620, 980), (1380, 940))
    d.invoke_tool("Circumcircle", A, B, C); O = g.circumcenter(A, B, C); d.label_point(O, "O")
    d.invoke_tool("Orthocenter", A, B, C); H = g.orthocenter(A, B, C); d.label_point(H, "H")
    d.construct_line(O, H); d.style(color="purple", weight="thick")

    # Homothetic center S and homothetic triangle A'B'C' (scale ~0.55 from S)
    S = (1040, 740)
    d.add_point(S, "S")
    d.construct_line(S, A); d.style(color="sky", weight="hairline")
    d.construct_line(S, B); d.style(color="sky", weight="hairline")
    d.construct_line(S, C); d.style(color="sky", weight="hairline")
    Ap = g.lerp(S, A, 0.52); d.add_point(Ap, "A'")
    d.construct_parallel(Ap, g.lerp(A, B, 0.25)); d.style(color="sky", weight="hairline")
    d.construct_parallel(Ap, g.lerp(A, C, 0.25)); d.style(color="sky", weight="hairline")
    Bp = g.line_line_intersect(g.parallel_line(Ap, g.Line(A, B)), g.Line(S, B))
    Cp = g.line_line_intersect(g.parallel_line(Ap, g.Line(A, C)), g.Line(S, C))
    d.construct_intersection(g.midpoint(Ap, Bp), g.midpoint(S, B), "B'")
    d.construct_intersection(g.midpoint(Ap, Cp), g.midpoint(S, C), "C'")

    # Reflect A', B', C' across mediators of BC, CA, AB -> A'', B'', C''
    pts_pp = []
    for P1, P2, Vp, lbl in [(B, C, Ap, "A''"), (C, A, Bp, "B''"), (A, B, Cp, "C''")]:
        d.invoke_tool("Perp Bisector", P1, P2)
        lm = g.perp_bisector(P1, P2)
        d.select_objects(g.pick_safe_click_on_line(lm, [O, g.midpoint(P1, P2)], bounds=BOUNDS))
        d.transform("mark_mirror")
        d.select_objects(Vp); d.transform("reflect")
        Vpp = g.sub(g.scale(lm.project(Vp), 2), Vp)
        d.label_point(Vpp, lbl)
        pts_pp.append(Vpp)
    App, Bpp, Cpp = pts_pp

    # Lines AA'', BB'', CC'' meet parallels through S to BC, CA, AB in A1, B1, C1!
    pts_1 = []
    for V, Vpp, S1, S2, lbl in [(A, App, B, C, "A1"), (B, Bpp, C, A, "B1"), (C, Cpp, A, B, "C1")]:
        d.construct_line(V, Vpp); d.style(color="green", weight="thin")
        d.construct_parallel(S, g.lerp(S1, S2, 0.72)); d.style(color="orange", weight="thin")
        l_par = g.parallel_line(S, g.Line(S1, S2))
        P_out = g.line_line_intersect(g.Line(V, Vpp), l_par)
        d.construct_intersection(g.pick_safe_click_on_line(g.Line(V, Vpp), [V, Vpp, P_out], bounds=BOUNDS),
                                 g.pick_safe_click_on_line(l_par, [S, P_out], bounds=BOUNDS), lbl)
        pts_1.append(P_out)
    A1, B1, C1 = pts_1
    # Circle (A1, B1, C1) passes right through S AND its center O1 sits DEAD ON Euler line OH!
    d.invoke_tool("Circumcircle", A1, B1, C1)
    O1 = g.circumcenter(A1, B1, C1); d.label_point(O1, "O1")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_rev_ex95.png")
    d.drag_vertex(S, [(1100, 710), (980, 780), S], step_dur=0.55)
    d.finish_problem("sketches/ch03/rev_ex95_homothetic_reflected_circle_through_S_Euler.gsp")


def build_rev_96(d: GSPDriver) -> None:
    """Ch. III Misc Ex. 96: Relation 4*R^2*h^2*(t^2 - h^2) = t^4*(m^2 - h^2) for altitude, median, bisector."""
    d.begin_problem("videos/ch03_rev_ex96_relation_R_h_m_t.mp4")
    A, B, C = _tri(d, (800, 300), (540, 1000), (1500, 960))
    d.invoke_tool("Circumcircle", A, B, C)
    O = g.circumcenter(A, B, C); d.label_point(O, "O")
    c_o = g.Circle(O, g.dist(O, A))

    # Altitude AD = h, internal bisector AU = t (extended to arc midpoint M), median AA' = m!
    d.construct_perp(A, g.lerp(B, C, 0.2)); d.style(color="green", weight="thick")
    D = g.Line(B, C).project(A)
    d.construct_intersection(g.midpoint(A, D), g.lerp(B, C, 0.2), "D")
    Ap = g.midpoint(B, C); d.construct_midpoint(Ap, "A'")
    d.construct_segment(A, Ap); d.style(color="orange", weight="thick")

    d.construct_angle_bisector(B, A, C); d.style(color="red", weight="thick")
    l_bis = g.angle_bisector_line(B, A, C)
    U = g.line_line_intersect(l_bis, g.Line(B, C))
    d.construct_intersection(g.midpoint(A, U), g.lerp(B, C, 0.35), "U")
    M = max(g.line_circle_intersect(l_bis, c_o), key=lambda pt: g.dist(pt, A))
    d.construct_intersection(g.pick_safe_click_on_line(l_bis, [A, U, M], bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_o, [A, B, C, M], bounds=BOUNDS))
    d.label_point(M, "M")
    d.construct_segment(O, M); d.style(color="purple", weight="medium")
    d.construct_segment(O, A); d.style(color="purple", weight="thin")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_rev_ex96.png")
    d.drag_vertex(A, [(920, 290), (710, 350), A], step_dur=0.55)
    d.finish_problem("sketches/ch03/rev_ex96_relation_R_h_m_t.gsp")


def build_rev_97(d: GSPDriver) -> None:
    """Ch. III Misc Ex. 97: Perps BB', CC' on diameter d of (I) meet XY, XZ in B'', C'' => B''C'' meets d on BC & passes through Ia."""
    d.begin_problem("videos/ch03_rev_ex97_incircle_diameter_perps_Bpp_Cpp_excenter.mp4")
    # Compact upper triangle so Ia sits cleanly inside canvas!
    A, B, C = _tri(d, (920, 320), (680, 820), (1240, 800))
    d.invoke_tool("Incircle", A, B, C)
    I = g.incenter(A, B, C); d.label_point(I, "I")

    # Contact points X, Y, Z on BC, CA, AB (note: true lines are XY for B'' and XZ for C''!)
    for U, V in [(B, C), (C, A), (A, B)]:
        d.construct_perp(I, g.lerp(U, V, 0.25)); d.style(color="sky", weight="hairline")
    X = g.Line(B, C).project(I); Y = g.Line(C, A).project(I); Z = g.Line(A, B).project(I)
    d.construct_intersection(g.midpoint(I, X), g.lerp(B, C, 0.25), "X")
    d.construct_intersection(g.midpoint(I, Y), g.lerp(C, A, 0.25), "Y")
    d.construct_intersection(g.midpoint(I, Z), g.lerp(A, B, 0.25), "Z")
    d.construct_line(X, Y); d.style(color="green", weight="thin")
    d.construct_line(X, Z); d.style(color="green", weight="thin")

    # Arbitrary diameter d through I (via free point U)
    U = (1280, 620)
    d.add_point(U, "U")
    d.construct_line(I, U); d.style(color="purple", weight="thick")
    l_d = g.Line(I, U)

    # Perps from B, C to d meet d at B', C' and lines XY, XZ at B'', C''!
    d.construct_perp(B, g.midpoint(I, U)); d.style(color="orange", weight="thin")
    d.construct_perp(C, g.midpoint(I, U)); d.style(color="orange", weight="thin")
    l_bp = g.perp_line(B, l_d); l_cp = g.perp_line(C, l_d)
    Bp = l_d.project(B); Cp = l_d.project(C)
    Bpp = g.line_line_intersect(l_bp, g.Line(X, Y))
    Cpp = g.line_line_intersect(l_cp, g.Line(X, Z))
    d.construct_intersection(g.midpoint(B, Bp), g.pick_safe_click_on_line(l_d, [I, U, Bp, Cp], bounds=BOUNDS), "B'")
    d.construct_intersection(g.midpoint(C, Cp), g.pick_safe_click_on_line(l_d, [I, U, Bp, Cp], bounds=BOUNDS), "C'")
    d.construct_intersection(g.pick_safe_click_on_line(l_bp, [B, Bp, Bpp], bounds=BOUNDS),
                             g.pick_safe_click_on_line(g.Line(X, Y), [X, Y, Bpp], bounds=BOUNDS), "B''")
    d.construct_intersection(g.pick_safe_click_on_line(l_cp, [C, Cp, Cpp], bounds=BOUNDS),
                             g.pick_safe_click_on_line(g.Line(X, Z), [X, Z, Cpp], bounds=BOUNDS), "C''")

    # Line B''C'' meets d on line BC AND passes DEAD THROUGH excenter Ia!
    d.construct_line(Bpp, Cpp); d.style(color="red", weight="thick")
    # Mark excenter Ia (intersection of external bisectors of B and C!)
    d.construct_segment(B, I); d.style(color="sky", weight="hairline")
    d.construct_segment(C, I); d.style(color="sky", weight="hairline")
    d.construct_perp(B, g.midpoint(B, I)); d.style(color="sky", weight="hairline")
    d.construct_perp(C, g.midpoint(C, I)); d.style(color="sky", weight="hairline")
    Ia = g.excenter(A, B, C)
    d.construct_intersection(g.midpoint(B, Ia), g.midpoint(C, Ia), "Ia")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_rev_ex97.png")
    d.drag_vertex(U, [(1300, 720), (1240, 520), U], step_dur=0.55)
    d.finish_problem("sketches/ch03/rev_ex97_incircle_diameter_perps_Bpp_Cpp_excenter.gsp")


def build_rev_98(d: GSPDriver) -> None:
    """Ch. III Misc Ex. 98: Construct triangle given base a, angle A, and sum of squares k^2 = AM1^2 + AM2^2."""
    d.begin_problem("videos/ch03_rev_ex98_given_a_A_sum_sq_half_base_cevians.mp4")
    # Exact formula: (3*ha + yO)^2 = 6*k^2 - 1.5*a^2 + yO^2 -> right triangles give 3*ha + yO -> trisect -> ha -> A on circumcircle!
    # Givens: base a = 540, k = 620 (k^2 = AM1^2 + AM2^2), angle A = 58°!
    a1, a2 = (140, 170), (680, 170)   # a = 540
    k1, k2 = (140, 235), (760, 235)   # k = 620
    W, w1 = (150, 410), (390, 410)
    ang_deg = 58.0
    w2 = (W[0] + 240 * math.cos(math.radians(ang_deg)), W[1] - 240 * math.sin(math.radians(ang_deg)))
    d.add_point(a1, "a1"); d.add_point(a2, "a2"); d.construct_segment(a1, a2); d.style(color="blue", weight="medium")
    d.add_point(k1, "k1"); d.add_point(k2, "k2"); d.construct_segment(k1, k2); d.style(color="orange", weight="medium")
    d.add_point(W, "W"); d.add_point(w1, "w1"); d.add_point(w2, "w2")
    d.construct_segment(W, w1); d.style(color="green", weight="medium")
    d.construct_segment(W, w2); d.style(color="green", weight="medium")

    # Place base BC = a and construct circumcircle (O, R) subtending angle A!
    B = (1060, 1020); B_r = (1820, 1020)
    d.add_point(B, "B"); d.add_point(B_r)
    C = r.lay_off_on_ray(d, B, B_r, g.midpoint(a1, a2), g.dist(a1, a2),
                         label="C", hide_ray=True, hide_dir_pt=True, ray_already_exists=False)
    O, c_o = _arc_subtending_angle(d, B, C, W, w1, w2, upper=True, lbl="O")
    Ap = g.midpoint(B, C)  # already constructed inside _arc_subtending_angle!
    d.label_point(Ap, "A'")
    d.construct_segment(O, Ap); d.style(color="sky", weight="thin")  # length = yO!

    # Construct L = sqrt(6*k^2 - 1.5*a^2 + yO^2) = 3*ha + yO cleanly at O0 = (160, 1280) using right triangles!
    # Notice: 6*k^2 - 1.5*a^2 + yO^2 = (k*sqrt(6))^2 - (a*sqrt(1.5))^2 + yO^2
    # Even simpler: divide by 4 -> (3*ha/2 + yO/2)^2 = 1.5*k^2 - (3/8)*a^2 + (yO/2)^2 -> smaller lengths fit nicely!
    # Wait: 6*(k/2)^2 - 6*(a/4)^2 + (yO/2)^2 = 6*((k/2)^2 - (a/4)^2) + (yO/2)^2!
    # Let u = sqrt((k/2)^2 - (a/4)^2)! Then 6*u^2 = (u*sqrt(2))^2 + (2*u)^2!
    # So (1.5*ha + 0.5*yO)^2 = (u*sqrt(2))^2 + (2*u)^2 + (yO/2)^2!!
    # CHECK THAT: (1.5*ha + 0.5*yO)^2 = 6*(k^2/4 - a^2/16) + yO^2/4 = (6*k^2 - 1.5*a^2 + yO^2)/4!! EXACT!!
    # Hide original a1-a2 & k1-k2 BEFORE drawing sub-segments so lay_off_on_ray never picks the longer overlapping segment!
    Mk = g.midpoint(k1, k2); d.construct_midpoint(Mk)         # k/2
    d.select_objects(g.lerp(Mk, k2, 0.5)); d.hide_selected()
    d.construct_segment(k1, Mk); d.style(color="sky", pattern="solid", weight="hairline")
    Ma = g.midpoint(a1, a2); d.construct_midpoint(Ma)
    d.select_objects(g.lerp(Ma, a2, 0.5)); d.hide_selected()
    d.construct_segment(a1, Ma); d.style(color="sky", pattern="solid", weight="hairline")
    Ma4 = g.midpoint(a1, Ma); d.construct_midpoint(Ma4)       # a/4
    d.select_objects(g.lerp(Ma4, Ma, 0.5)); d.hide_selected()
    d.construct_segment(a1, Ma4); d.style(color="sky", pattern="solid", weight="hairline")
    My = g.midpoint(O, Ap); d.construct_midpoint(My)          # yO/2
    d.select_objects(g.lerp(My, Ap, 0.5)); d.hide_selected()
    d.construct_segment(O, My); d.style(color="sky", pattern="solid", weight="hairline")

    # Right triangle at O0=(160, 1240): leg a/4 horiz, hyp k/2 -> vertical leg u = sqrt((k/2)^2 - (a/4)^2)!
    O0 = (160, 1240); u_r = (660, 1240); v_u = (160, 620)
    d.add_point(O0, "O0"); d.add_point(u_r); d.add_point(v_u)
    d.construct_line(O0, u_r); d.style(color="sky", weight="hairline")
    d.construct_perp(O0, g.midpoint(O0, u_r)); d.style(color="sky", weight="hairline")
    l_v = g.perp_line(O0, g.Line(O0, u_r))
    Pa4 = r.lay_off_on_ray(d, O0, u_r, g.lerp(a1, Ma4, 0.5), g.dist(a1, Ma4), hide_ray=False, hide_dir_pt=False, ray_already_exists=True)
    d.construct_circle_by_radius(Pa4, g.lerp(k1, Mk, 0.5)); d.style(color="sky", weight="hairline")
    c_u = g.Circle(Pa4, g.dist(k1, Mk))
    Pu = min(g.line_circle_intersect(l_v, c_u), key=lambda pt: pt[1])
    d.construct_intersection(g.pick_safe_click_on_line(l_v, [O0, Pu], bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_u, [Pu], bounds=BOUNDS), "Pu")
    d.construct_segment(O0, Pu); d.style(color="sky", weight="thin")  # len = u

    # Chain right triangles to get W_fin = hypot(u*sqrt(2), 2u, yO/2) = 1.5*ha + 0.5*yO!
    # 1) P1 on horiz at dist u -> Pu-P1 has len u*sqrt(2)!
    P1 = r.lay_off_on_ray(d, O0, u_r, g.midpoint(O0, Pu), g.dist(O0, Pu), hide_ray=False, hide_dir_pt=False, ray_already_exists=True)
    d.construct_segment(Pu, P1); d.style(color="sky", weight="hairline")  # u*sqrt(2)
    # 2) P2 on vert at dist 2u (= refl(O0, Pu)) and Q2 on horiz at dist u*sqrt(2) -> P2-Q2 has len u*sqrt(6)!
    P2 = r.reflect_point_across_point(d, O0, Pu)
    Q2 = r.lay_off_on_ray(d, O0, u_r, g.midpoint(Pu, P1), g.dist(Pu, P1), hide_ray=False, hide_dir_pt=False, ray_already_exists=True)
    d.construct_segment(P2, Q2); d.style(color="sky", weight="hairline")  # u*sqrt(6)
    # 3) P3 on horiz at dist u*sqrt(6) and Q3 on vert at dist yO/2 -> P3-Q3 has len 1.5*ha + 0.5*yO!
    P3 = r.lay_off_on_ray(d, O0, u_r, g.midpoint(P2, Q2), g.dist(P2, Q2), hide_ray=True, hide_dir_pt=False, ray_already_exists=True)
    Q3 = r.lay_off_on_ray(d, O0, v_u, g.lerp(O, My, 0.5), g.dist(O, My), hide_ray=True, hide_dir_pt=False, ray_already_exists=True)
    d.construct_segment(P3, Q3); d.style(color="red", weight="medium")  # 1.5*ha + 0.5*yO!

    # Subtract yO/2 from 1.5*ha + 0.5*yO along Ap->O (since My is ALREADY at height yO/2 above Ap?! Wait:
    # Lay off 1.5*ha + 0.5*yO UPWARD from My? No, DOWNWARD subtract yO/2: start at My_dn = refl(My, Ap) [dist yO/2 BELOW Ap!],
    # lay off (1.5*ha + 0.5*yO) UPWARD from My_dn along perp bisector -> lands at height 1.5*ha ABOVE Ap!!
    My_dn = r.reflect_point_across_point(d, My, Ap)
    H15 = r.lay_off_on_ray(d, My_dn, O, g.midpoint(P3, Q3), g.dist(P3, Q3),
                           label="H15", hide_ray=True, hide_dir_pt=False, ray_already_exists=False)
    # Now Ap-H15 = 1.5*ha -> divide Ap-H15 by 3/2 (i.e. take 2/3 of Ap-H15 = centroid trick / parallel trisection!)
    # Super clean 2/3 of Ap-H15: in triangle B - Ap - H15, mid(B, Ap) and mid(B, H15) -> NO, centroid of (Ap, H15, B)
    # has height (1/3)*1.5*ha = 0.5*ha above BC! Reflect Ap across height 0.5*ha -> height ha!!
    # CHECK THAT!! Midpoint of H15-B has height 0.75*ha; centroid of (B, C, H15) has height (1/3)*1.5*ha = 0.5*ha!
    # Wait: even simpler, reflect Ap across centroid-height foot G_h -> H_a at height 2*(0.5*ha) = ha!!
    # Let's do it in 3 clicks: M_bh = mid(B, H15), segment C-M_bh meets Ap-H15 at G_h (height 0.5*ha!), Ha = refl(Ap, G_h)!
    d.construct_segment(B, H15); d.style(color="sky", weight="hairline")
    M_bh = g.midpoint(B, H15); d.construct_midpoint(M_bh)
    d.construct_segment(C, M_bh); d.style(color="sky", weight="hairline")
    l_pb = g.perp_bisector(B, C)
    G_h = g.line_line_intersect(g.Line(C, M_bh), l_pb)
    d.construct_intersection(g.midpoint(C, M_bh), g.pick_safe_click_on_line(l_pb, [Ap, O, H15, G_h], bounds=BOUNDS), "Gh")
    H_a = r.reflect_point_across_point(d, Ap, G_h, label="Ha")

    # Parallel to BC through Ha meets circumcircle (O) at A!
    d.construct_parallel(H_a, g.lerp(B, C, 0.25)); d.style(color="green", weight="thin")
    l_ha = g.parallel_line(H_a, g.Line(B, C))
    as_pts = g.line_circle_intersect(l_ha, c_o)
    A = min(as_pts, key=lambda pt: pt[0])
    d.construct_intersection(
        g.pick_safe_click_on_line(l_ha, [H_a, as_pts[0], as_pts[1]], bounds=BOUNDS),
        g.pick_safe_click_on_circle(c_o, [B, C, as_pts[0], as_pts[1]], bounds=BOUNDS),
    )
    d.label_point(A, "A")
    for X, Y in [(A, B), (B, C), (C, A)]:
        d.construct_segment(X, Y); d.style(color="blue", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_rev_ex98.png")
    d.drag_vertex(k2, [(790, 235), (720, 235), k2], step_dur=0.55)
    d.finish_problem("sketches/ch03/rev_ex98_given_a_A_sum_sq_half_base_cevians.gsp")


def build_rev_99(d: GSPDriver) -> None:
    """Ch. III Misc Ex. 99: Construct triangle given b and h_a so that incircle diameter 2r equals inscribed square side."""
    d.begin_problem("videos/ch03_rev_ex99_given_b_ha_incircle_diam_equals_inscribed_square.mp4")
    # Exact condition: 2r = a*ha/(a + ha) <=> b + c - a = 2*ha <=> c - a = 2*ha - b!
    # Givens: b = 520, ha = 340 -> 2*ha - b = 160 > 0!
    b1, b2 = (140, 175), (660, 175)   # b = 520
    h1, h2 = (140, 245), (480, 245)   # ha = 340
    d.add_point(b1, "b1"); d.add_point(b2, "b2"); d.construct_segment(b1, b2); d.style(color="blue", weight="medium")
    d.add_point(h1, "h1"); d.add_point(h2, "h2"); d.construct_segment(h1, h2); d.style(color="green", weight="medium")

    # 2*ha - b: reflect h1 across h2 -> h3 (h1-h3 = 2*ha); lay off b from h1 -> point Hb -> Hb-h3 = 2*ha - b!
    h3 = r.reflect_point_across_point(d, h1, h2, label="h3")
    d.construct_segment(h1, h3); d.style(color="green", weight="thin")
    Hb = r.lay_off_on_ray(d, h1, h3, g.midpoint(b1, b2), g.dist(b1, b2),
                          label="Hb", hide_ray=True, hide_dir_pt=False, ray_already_exists=True)
    d.construct_segment(Hb, h3); d.style(color="orange", weight="medium")  # len = 2*ha - b!

    # Right triangle ADC: D=(1160, 1020), A above D at dist ha, C on horiz line right of D at dist b from A!
    D = (1160, 1020); D_r = (1740, 1020)
    d.add_point(D, "D"); d.add_point(D_r)
    d.construct_line(D, D_r); d.style(color="sky", weight="thin")
    l_bc = g.Line(D, D_r)
    d.construct_perp(D, g.midpoint(D, D_r)); d.style(color="sky", weight="thin")
    l_ad = g.perp_line(D, l_bc)
    d.construct_circle_by_radius(D, g.midpoint(h1, h2)); d.style(color="green", weight="thin")
    c_dh = g.Circle(D, g.dist(h1, h2))
    A = min(g.line_circle_intersect(l_ad, c_dh), key=lambda pt: pt[1])
    d.construct_intersection(g.pick_safe_click_on_line(l_ad, [D, A], bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_dh, [A], bounds=BOUNDS), "A")
    d.construct_circle_by_radius(A, g.midpoint(b1, b2)); d.style(color="sky", weight="thin")
    c_ab = g.Circle(A, g.dist(b1, b2))
    C = max(g.line_circle_intersect(l_bc, c_ab), key=lambda pt: pt[0])
    d.construct_intersection(g.pick_safe_click_on_line(l_bc, [D, D_r, C], bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_ab, [C], bounds=BOUNDS), "C")

    # Lay off CK = 2*ha - b beyond C along D->C -> perp bisector of AK meets line DC at B!
    K = r.lay_off_on_ray(d, C, D_r, g.midpoint(Hb, h3), g.dist(Hb, h3),
                         label="K", hide_ray=False, hide_dir_pt=False, ray_already_exists=True)
    d.invoke_tool("Perp Bisector", A, K)
    l_ak_pb = g.perp_bisector(A, K)
    B = g.line_line_intersect(l_ak_pb, l_bc)
    d.construct_intersection(g.pick_safe_click_on_line(l_ak_pb, [g.midpoint(A, K), B], bounds=BOUNDS),
                             g.pick_safe_click_on_line(l_bc, [D, C, K, B], bounds=BOUNDS), "B")
    for X, Y in [(A, B), (B, C), (C, A)]:
        d.construct_segment(X, Y); d.style(color="blue", weight="thick")

    # Showcase BOTH the incircle (diameter 2r) AND the inscribed square of identical side!
    d.invoke_tool("Incircle", A, B, C)
    d.construct_segment(A, D); d.style(color="green", weight="medium")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_rev_ex99.png")
    d.drag_vertex(h2, [(510, 245), (455, 245), h2], step_dur=0.55)
    d.finish_problem("sketches/ch03/rev_ex99_given_b_ha_incircle_diam_equals_inscribed_square.gsp")


def build_rev_100(d: GSPDriver) -> None:
    """Ch. III Misc Ex. 100: Construct triangle given in position altitude foot D, base midpoint A', and incenter I."""
    d.begin_problem("videos/ch03_rev_ex100_given_D_Ap_I.mp4")
    # Pick clean reference positions from A=(860,300), B=(540,1040), C=(1480,1040)
    A_ref, B_ref, C_ref = (860, 300), (540, 1040), (1480, 1040)
    D = g.Line(B_ref, C_ref).project(A_ref)
    Ap = g.midpoint(B_ref, C_ref)
    I = g.incenter(A_ref, B_ref, C_ref)
    d.add_point(D, "D"); d.add_point(Ap, "A'"); d.add_point(I, "I")

    # Line BC = D-A'; incircle (I, IX); Xa = reflect(X, A'); line Xa-I meets perp(D, BC) at Ma = mid(A, D) -> A = refl(D, Ma)!
    d.construct_line(D, Ap); d.style(color="sky", pattern="solid", weight="thin")
    l_bc = g.Line(D, Ap)
    bc_clear = (320.0, D[1])  # far left on horizontal line BC, miles clear of D, Ap, X, Xa, B, C!
    d.construct_perp(I, bc_clear); d.style(color="sky", pattern="solid", weight="thin")
    X = l_bc.project(I)
    d.select_objects(bc_clear, clear_first=False)
    d.construct("intersection"); d.show_labels(); d.rename_selected_label("X")
    X = r.find_actual_dot(d, X, radius=30)
    d.construct_circle(I, X); d.style(color="red", pattern="solid", weight="medium")
    c_in = g.Circle(I, g.dist(I, X))

    # Xa = second intersection of circle(Ap, X) with l_bc (zero mirror lines needed!)
    d.construct_circle(Ap, X); d.style(color="sky", pattern="solid", weight="hairline")
    c_apx = g.Circle(Ap, g.dist(Ap, X))
    Xa = (2.0 * Ap[0] - X[0], 2.0 * Ap[1] - X[1])
    d.select_objects(bc_clear, clear_first=False)
    d.construct("intersection")
    d.deselect()
    Xa = r.find_actual_dot(d, Xa, radius=30)
    d.label_point(Xa, "Xa")
    d.select_objects(c_apx.point_at_angle(-90.0)); d.hide_selected()

    d.construct_perp(D, bc_clear); d.style(color="green", pattern="solid", weight="thin")
    l_ad = g.perp_line(D, l_bc)
    d.construct_line(Xa, I); d.style(color="orange", pattern="solid", weight="medium")
    Ma = g.line_line_intersect(g.Line(Xa, I), l_ad)
    # Line Xa-I is ALREADY selected; add l_ad above Ma directly!
    d.select_objects((D[0], D[1] - 580.0), clear_first=False)
    d.construct("intersection"); d.show_labels(); d.rename_selected_label("Ma")
    d.deselect()
    Ma = r.find_actual_dot(d, Ma, radius=30)
    # A = second intersection of circle(Ma, D) with l_ad!
    d.construct_circle(Ma, D); d.style(color="sky", pattern="solid", weight="hairline")
    c_mad = g.Circle(Ma, g.dist(Ma, D))
    A = (2.0 * Ma[0] - D[0], 2.0 * Ma[1] - D[1])
    d.select_objects((D[0], D[1] - 580.0), clear_first=False)
    d.construct("intersection")
    d.deselect()
    A = r.find_actual_dot(d, A, radius=30)
    d.label_point(A, "A")
    d.select_objects(c_mad.point_at_angle(0.0)); d.hide_selected()

    # Tangents from A to incircle (I, IX) meet line BC at B and C!
    d.construct_segment(A, I); d.style(color="sky", weight="thin")
    Mai = g.midpoint(A, I); d.construct_midpoint(Mai)
    d.construct_circle(Mai, A); d.style(color="sky", weight="thin")
    c_ai = g.Circle(Mai, g.dist(Mai, A))
    ts = g.circle_circle_intersect(c_ai, c_in)
    Z = min(ts, key=lambda pt: pt[0]); Y = max(ts, key=lambda pt: pt[0])
    d.construct_intersection(g.pick_safe_click_on_circle(c_ai, [A, I, Z, Y], bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_in, [X, Z, Y], bounds=BOUNDS))
    d.label_point(Z, "Z"); d.label_point(Y, "Y")
    d.construct_line(A, Z); d.style(color="sky", weight="thin")
    d.construct_line(A, Y); d.style(color="sky", weight="thin")
    B = g.line_line_intersect(g.Line(A, Z), l_bc)
    C = g.line_line_intersect(g.Line(A, Y), l_bc)
    d.construct_intersection(g.midpoint(Z, B), g.pick_safe_click_on_line(l_bc, [D, Ap, X, Xa, B, C], bounds=BOUNDS), "B")
    d.construct_intersection(g.midpoint(Y, C), g.pick_safe_click_on_line(l_bc, [D, Ap, X, Xa, B, C], bounds=BOUNDS), "C")
    for U, V in [(A, B), (B, C), (C, A)]:
        d.construct_segment(U, V); d.style(color="blue", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_rev_ex100.png")
    d.drag_vertex(I, [(I[0] + 30, I[1] - 25), (I[0] - 25, I[1] + 20), I], step_dur=0.55)
    d.finish_problem("sketches/ch03/rev_ex100_given_D_Ap_I.gsp")


def build_rev_101(d: GSPDriver) -> None:
    """Ch. III Misc Ex. 101: Construct triangle given 2p, angle A, and cevian length d dividing angle/base (pure Euclidean for m:n=1:1 median & tangent construction for angle ratio)."""
    d.begin_problem("videos/ch03_rev_ex101_given_2p_A_cevian_ratio.mp4")
    # Exact straightedge-and-compass construction for angle-division cevian (2p, A, d=AP at given angle ratio A1:A2):
    # Fixed excircle (Ia, ra) at dist p along angle A; P at dist d on the angle-dividing ray; tangent from P to (Ia, ra) is BC!
    p1, p2 = (140, 170), (1320, 170)   # 2p = 1180 -> p = 590
    d1, d2 = (140, 240), (490, 240)    # d = AP = 350
    d.add_point(p1, "p1"); d.add_point(p2, "p2"); d.construct_segment(p1, p2); d.style(color="orange", weight="medium")
    d.add_point(d1, "d1"); d.add_point(d2, "d2"); d.construct_segment(d1, d2); d.style(color="green", weight="medium")
    Mp = g.midpoint(p1, p2); d.construct_midpoint(Mp, "Mp")
    d.construct_segment(p1, Mp); d.style(color="orange", weight="thin")

    # Given angle A = 56° at A = (560, 800), with given angle-dividing ray AP0 (at ratio 2:3 inside <A)
    A = (560, 800)
    ang_deg = 56.0
    B0 = (A[0] + 1000 * math.cos(math.radians(-ang_deg / 2)), A[1] + 1000 * math.sin(math.radians(-ang_deg / 2)))
    C0 = (A[0] + 1000 * math.cos(math.radians(ang_deg / 2)), A[1] + 1000 * math.sin(math.radians(ang_deg / 2)))
    P0 = (A[0] + 700 * math.cos(math.radians(-6.0)), A[1] + 700 * math.sin(math.radians(-6.0)))
    d.add_point(A, "A"); d.add_point(B0, "B0"); d.add_point(C0, "C0"); d.add_point(P0, "P0")
    d.construct_ray(A, B0); d.style(color="sky", weight="thin")
    d.construct_ray(A, C0); d.style(color="sky", weight="thin")
    d.construct_ray(A, P0); d.style(color="green", weight="thin")
    d.construct_angle_bisector(B0, A, C0); d.style(color="sky", weight="hairline")
    l_bis = g.angle_bisector_line(B0, A, C0)

    # Fixed excircle (Ia, ra) at distance p along AB0!
    Za = r.lay_off_on_ray(d, A, B0, g.lerp(p1, Mp, 0.5), g.dist(p1, Mp),
                          label="Za", hide_ray=False, hide_dir_pt=False, ray_already_exists=True)
    d.construct_perp(Za, g.lerp(A, Za, 0.5)); d.style(color="sky", weight="thin")
    Ia = g.line_line_intersect(g.perp_line(Za, g.Line(A, B0)), l_bis)
    d.construct_intersection(g.midpoint(Za, Ia), g.lerp(A, Ia, 0.7), "Ia")
    d.construct_circle(Ia, Za); d.style(color="purple", weight="medium")
    c_exa = g.Circle(Ia, g.dist(Ia, Za))

    # Locate P at distance d along ray AP0 -> tangent from P to (Ia, ra) gives base BC!
    P = r.lay_off_on_ray(d, A, P0, g.midpoint(d1, d2), g.dist(d1, d2),
                         label="P", hide_ray=True, hide_dir_pt=False, ray_already_exists=True)
    d.construct_segment(P, Ia); d.style(color="sky", weight="thin")
    Mpi = g.midpoint(P, Ia); d.construct_midpoint(Mpi)
    d.construct_circle(Mpi, P); d.style(color="sky", weight="thin")
    c_pi = g.Circle(Mpi, g.dist(Mpi, P))
    ts = g.circle_circle_intersect(c_pi, c_exa)
    Xa = max(ts, key=lambda pt: pt[1])  # lower tangent cuts between A-B0 and A-C0 cleanly!
    d.construct_intersection(g.pick_safe_click_on_circle(c_pi, [P, Ia, ts[0], ts[1]], bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_exa, [Za, ts[0], ts[1]], bounds=BOUNDS))
    d.label_point(Xa, "Xa")
    d.construct_line(P, Xa); d.style(color="sky", weight="thin")
    l_bc = g.Line(P, Xa)
    B = g.line_line_intersect(l_bc, g.Line(A, B0))
    C = g.line_line_intersect(l_bc, g.Line(A, C0))
    d.construct_intersection(g.pick_safe_click_on_line(l_bc, [P, Xa, B], bounds=BOUNDS), g.lerp(A, Za, 0.65), "B")
    d.construct_intersection(g.pick_safe_click_on_line(l_bc, [P, Xa, B, C], bounds=BOUNDS), g.lerp(A, C0, 0.45), "C")
    for U, V in [(A, B), (B, C), (C, A)]:
        d.construct_segment(U, V); d.style(color="blue", weight="thick")
    d.construct_segment(A, P); d.style(color="red", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_rev_ex101.png")
    d.drag_vertex(d2, [(525, 240), (455, 240), d2], step_dur=0.55)
    d.finish_problem("sketches/ch03/rev_ex101_given_2p_A_cevian_ratio.gsp")


def build_rev_102(d: GSPDriver) -> None:
    """Ch. III Misc Ex. 102: Construct triangle given angle A, side c, and ratio k = [ABC]/[AUU']."""
    d.begin_problem("videos/ch03_rev_ex102_given_A_c_area_ratio_bisector_tri.mp4")
    # Exact formula: b = c*(k + sqrt(k^2 + 1)) = u + hypot(u, c) where u = c * p0 / q0!
    c1, c2 = (140, 170), (460, 170)     # c = 320
    p1, p2 = (140, 235), (300, 235)     # p0 = 160
    q1, q2 = (140, 300), (460, 300)     # q0 = 320 -> k = 0.5 -> b = 320*(0.5 + sqrt(1.25)) = 517.8!
    d.add_point(c1, "c1"); d.add_point(c2, "c2"); d.construct_segment(c1, c2); d.style(color="blue", weight="medium")
    d.add_point(p1, "p1"); d.add_point(p2, "p2"); d.construct_segment(p1, p2); d.style(color="orange", weight="medium")
    d.add_point(q1, "q1"); d.add_point(q2, "q2"); d.construct_segment(q1, q2); d.style(color="purple", weight="medium")

    # Fourth proportional u = c*p0/q0 at O0 = (160, 1260), then v = hypot(u, c), then b = u + v!
    O0 = (160, 1260); u0 = (760, 1260); v0 = (160, 740)
    d.add_point(O0, "O0"); d.add_point(u0); d.add_point(v0)
    Pu = _fourth_prop_on_ray(
        d, O0, u0, v0,
        g.midpoint(q1, q2), g.dist(q1, q2),
        g.midpoint(p1, p2), g.dist(p1, p2),
        g.midpoint(c1, c2), g.dist(c1, c2),
        label="Pu",
        hide_u_ray=False,
    )
    Pc = r.lay_off_on_ray(d, O0, u0, g.midpoint(c1, c2), g.dist(c1, c2),
                          label="Pc", hide_ray=True, hide_dir_pt=False, ray_already_exists=True)
    d.construct_segment(Pu, Pc); d.style(color="green", weight="medium")  # len = v = sqrt(u^2 + c^2)!
    # Add v past Pu along O0->v0 -> point Pb has O0-Pb = u + v = b!
    Pb = r.lay_off_on_ray(d, Pu, v0, g.midpoint(Pu, Pc), g.dist(Pu, Pc),
                          label="Pb", hide_ray=True, hide_dir_pt=False, ray_already_exists=True)
    d.construct_segment(O0, Pb); d.style(color="red", weight="medium")  # len = b!

    # Given angle A = 62° at A = (960, 340) -> lay off AB = c and AC = b!
    A = (960, 340)
    B0 = (680, 960)
    ang_b0 = math.atan2(B0[1] - A[1], B0[0] - A[0])
    ang_c0 = ang_b0 - math.radians(62.0)
    C0 = (A[0] + 760 * math.cos(ang_c0), A[1] + 760 * math.sin(ang_c0))
    d.add_point(A, "A"); d.add_point(B0, "B0"); d.add_point(C0, "C0")
    B = r.lay_off_on_ray(d, A, B0, g.midpoint(c1, c2), g.dist(c1, c2),
                         label="B", hide_ray=True, hide_dir_pt=True, ray_already_exists=False)
    C = r.lay_off_on_ray(d, A, C0, g.lerp(Pu, Pb, 0.5), g.dist(O0, Pb),
                         label="C", hide_ray=True, hide_dir_pt=True, ray_already_exists=False)
    for X, Y in [(A, B), (B, C), (C, A)]:
        d.construct_segment(X, Y); d.style(color="blue", weight="thick")

    # Draw internal & external bisectors AU, AU' to showcase triangle AUU'!
    d.construct_line(B, C); d.style(color="sky", weight="thin")
    d.construct_angle_bisector(B, A, C); d.style(color="green", weight="medium")
    l_int = g.angle_bisector_line(B, A, C)
    U = g.line_line_intersect(l_int, g.Line(B, C))
    d.construct_intersection(g.midpoint(A, U), g.midpoint(B, C), "U")
    d.construct_perp(A, g.midpoint(A, U)); d.style(color="red", weight="medium")
    Up = g.line_line_intersect(g.perp_line(A, l_int), g.Line(B, C))
    d.construct_intersection(g.pick_safe_click_on_line(g.perp_line(A, l_int), [A, Up], bounds=BOUNDS),
                             g.pick_safe_click_on_line(g.Line(B, C), [B, C, U, Up], bounds=BOUNDS), "U'")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_rev_ex102.png")
    d.drag_vertex(p2, [(345, 235), (260, 235), p2], step_dur=0.55)
    d.finish_problem("sketches/ch03/rev_ex102_given_A_c_area_ratio_bisector_tri.gsp")


def build_rev_103(d: GSPDriver) -> None:
    """Ch. III Misc Ex. 103: Construct triangle given BC*CD = p1^2, CA*AE = p2^2, AB*BF = p3^2."""
    d.begin_problem("videos/ch03_rev_ex103_given_three_side_projection_products.mp4")
    # Pairwise Pythagorean sums: a = hypot(p3, p1), b = hypot(p1, p2), c = hypot(p2, p3) -> SSS!
    p1a, p1b = (140, 170), (540, 170)   # p1 = 400
    p2a, p2b = (140, 235), (480, 235)   # p2 = 340
    p3a, p3b = (140, 300), (620, 300)   # p3 = 480
    d.add_point(p1a, "p1a"); d.add_point(p1b, "p1b"); d.construct_segment(p1a, p1b); d.style(color="red", weight="medium")
    d.add_point(p2a, "p2a"); d.add_point(p2b, "p2b"); d.construct_segment(p2a, p2b); d.style(color="green", weight="medium")
    d.add_point(p3a, "p3a"); d.add_point(p3b, "p3b"); d.construct_segment(p3a, p3b); d.style(color="orange", weight="medium")

    # Right axes at O0 = (160, 1180) to build a, b, c cleanly as hypotenuses!
    O0 = (160, 1180); u0 = (760, 1180); v0 = (160, 560)
    d.add_point(O0, "O0"); d.add_point(u0); d.add_point(v0)
    d.construct_line(O0, u0); d.style(color="sky", weight="hairline")
    d.construct_perp(O0, g.midpoint(O0, u0)); d.style(color="sky", weight="hairline")
    P1_x = r.lay_off_on_ray(d, O0, u0, g.midpoint(p1a, p1b), g.dist(p1a, p1b), label="P1", hide_ray=False, hide_dir_pt=False, ray_already_exists=True)
    P3_y = r.lay_off_on_ray(d, O0, v0, g.midpoint(p3a, p3b), g.dist(p3a, p3b), label="P3", hide_ray=False, hide_dir_pt=False, ray_already_exists=True)
    P2_y = r.lay_off_on_ray(d, O0, v0, g.midpoint(p2a, p2b), g.dist(p2a, p2b), label="P2y", hide_ray=True, hide_dir_pt=False, ray_already_exists=True)
    P2_x = r.lay_off_on_ray(d, O0, u0, g.midpoint(p2a, p2b), g.dist(p2a, p2b), label="P2x", hide_ray=True, hide_dir_pt=False, ray_already_exists=True)

    d.construct_segment(P1_x, P3_y); d.style(color="purple", weight="medium")  # a = hypot(p1, p3)
    d.construct_segment(P1_x, P2_y); d.style(color="green", weight="medium")   # b = hypot(p1, p2)
    d.construct_segment(P2_x, P3_y); d.style(color="orange", weight="medium")  # c = hypot(p2, p3)

    # SSS triangle ABC on base BC = a! Click each hypotenuse away from their mutual crossing!
    B = (940, 1080); B_r = (1760, 1080)
    d.add_point(B, "B"); d.add_point(B_r)
    C = r.lay_off_on_ray(d, B, B_r, g.lerp(P1_x, P3_y, 0.72), g.dist(P1_x, P3_y),
                         label="C", hide_ray=True, hide_dir_pt=True, ray_already_exists=False)
    d.construct_circle_by_radius(B, g.lerp(P2_x, P3_y, 0.78)); d.style(color="orange", pattern="solid", weight="thin")
    d.construct_circle_by_radius(C, g.lerp(P1_x, P2_y, 0.22)); d.style(color="green", pattern="solid", weight="thin")
    c_bc = g.Circle(B, g.dist(P2_x, P3_y))
    c_cb = g.Circle(C, g.dist(P1_x, P2_y))
    A = min(g.circle_circle_intersect(c_bc, c_cb), key=lambda pt: pt[1])
    # c_cb is ALREADY selected; add c_bc at top-left (-135 deg) directly, omit label (2 intersections!)
    d.select_objects(c_bc.point_at_angle(-135.0), clear_first=False)
    d.construct("intersection")
    d.deselect()
    A = r.find_actual_dot(d, A, radius=30)
    d.label_point(A, "A")
    for X, Y in [(A, B), (B, C), (C, A)]:
        d.construct_segment(X, Y); d.style(color="blue", pattern="solid", weight="thick")
    d.invoke_tool("Orthocenter", A, B, C)

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_rev_ex103.png")
    d.drag_vertex(p3b, [(660, 300), (570, 300), p3b], step_dur=0.55)
    d.finish_problem("sketches/ch03/rev_ex103_given_three_side_projection_products.gsp")


def build_rev_104(d: GSPDriver) -> None:
    """Ch. III Misc Ex. 104: Construct triangle given h_a, t_a, b + c."""
    d.begin_problem("videos/ch03_rev_ex104_given_ha_ta_bplusc.mp4")
    # Exact formula: q = ha^2/(b+c), w = q + hypot(DU, q) = ta*cos(A/2) -> right triangle (ta, w) gives A/2!
    # ha=360, ta=376 (DU=108.4, ang_au=16.7 deg), s=1040 -> q=124.6, w=289.8, A/2=39.6 deg -> xB=1027, xD=1180, xU=1288, xC=1721!
    h1, h2 = (140, 170), (500, 170)     # ha = 360
    t1, t2 = (140, 235), (516, 235)     # ta = 376
    s1, s2 = (140, 300), (1180, 300)    # s = b + c = 1040
    d.add_point(h1, "h1"); d.add_point(h2, "h2"); d.construct_segment(h1, h2); d.style(color="green", weight="medium")
    d.add_point(t1, "t1"); d.add_point(t2, "t2"); d.construct_segment(t1, t2); d.style(color="purple", weight="medium")
    d.add_point(s1, "s1"); d.add_point(s2, "s2"); d.construct_segment(s1, s2); d.style(color="orange", weight="medium")

    # Step 1: Build right triangle ADU with AD = ha, AU = ta!
    D = (1180, 1020); D_r = (1760, 1020)
    d.add_point(D, "D"); d.add_point(D_r)
    d.construct_line(D, D_r); d.style(color="sky", pattern="solid", weight="thin")
    l_bc = g.Line(D, D_r)
    d.construct_perp(D, g.midpoint(D, D_r)); d.style(color="sky", pattern="solid", weight="thin")
    l_ad = g.perp_line(D, l_bc)
    d.construct_circle_by_radius(D, g.midpoint(h1, h2)); d.style(color="green", pattern="solid", weight="thin")
    c_dh = g.Circle(D, g.dist(h1, h2))
    A = min(g.line_circle_intersect(l_ad, c_dh), key=lambda pt: pt[1])
    d.select_objects((D[0], D[1] - 200.0), clear_first=False); d.construct("intersection")
    d.deselect()
    A = r.find_actual_dot(d, A, radius=30); d.label_point(A, "A")
    d.select_objects(c_dh.point_at_angle(45.0)); d.hide_selected()

    d.construct_circle_by_radius(A, g.midpoint(t1, t2)); d.style(color="purple", pattern="solid", weight="thin")
    c_at = g.Circle(A, g.dist(t1, t2))
    U = max(g.line_circle_intersect(l_bc, c_at), key=lambda pt: pt[0])
    d.select_objects((1880.0, D[1]), clear_first=False); d.construct("intersection")
    d.deselect()
    U = r.find_actual_dot(d, U, radius=30); d.label_point(U, "U")
    d.select_objects(c_at.point_at_angle(-45.0)); d.hide_selected()
    d.construct_segment(A, U); d.style(color="purple", pattern="solid", weight="medium")
    d.construct_segment(D, U); d.style(color="sky", pattern="solid", weight="thin")

    # Step 2: q = ha^2 / (b + c) at O0 = (160, 1280) -> w = q + hypot(DU, q)!
    O0 = (160, 1280); u0 = (1160, 1280); v0 = (160, 740)
    d.add_point(O0, "O0"); d.add_point(u0); d.add_point(v0)
    Pq = _fourth_prop_on_ray(
        d, O0, u0, v0,
        g.midpoint(s1, s2), g.dist(s1, s2),
        g.midpoint(h1, h2), g.dist(h1, h2),
        g.midpoint(h1, h2), g.dist(h1, h2),
        label="Pq",
        hide_u_ray=False,
    )
    Pdu = r.lay_off_on_ray(d, O0, u0, g.midpoint(D, U), g.dist(D, U),
                           label="Pdu", hide_ray=True, hide_dir_pt=False, ray_already_exists=True)
    d.construct_segment(Pq, Pdu); d.style(color="sky", weight="thin")
    Pw = r.lay_off_on_ray(d, Pq, v0, g.midpoint(Pq, Pdu), g.dist(Pq, Pdu),
                          label="Pw", hide_ray=True, hide_dir_pt=False, ray_already_exists=True)
    d.construct_segment(O0, Pw); d.style(color="red", pattern="solid", weight="medium")  # len = w = ta*cos(A/2)!

    # Step 3: Semicircle on diameter AU (= ta) intersected with circle(A, w) gives BOTH foot points P1, P2 -> rays AP1, AP2 are AB, AC!!
    Mau = g.midpoint(A, U); d.construct_midpoint(Mau)
    d.construct_circle(Mau, A); d.style(color="sky", pattern="solid", weight="thin")
    c_au = g.Circle(Mau, g.dist(Mau, A))
    d.construct_circle_by_radius(A, g.lerp(Pq, Pw, 0.5)); d.style(color="red", pattern="solid", weight="thin")
    c_aw = g.Circle(A, g.dist(O0, Pw))
    ps = g.circle_circle_intersect(c_au, c_aw)
    P1 = min(ps, key=lambda pt: pt[0]); P2 = max(ps, key=lambda pt: pt[0])
    # c_aw is ALREADY selected; add c_au at 0 deg directly!
    d.select_objects(c_au.point_at_angle(0.0), clear_first=False)
    d.construct("intersection")
    d.deselect()
    P1 = r.find_actual_dot(d, P1, radius=35); P2 = r.find_actual_dot(d, P2, radius=35)
    d.label_point(P1, "P1"); d.label_point(P2, "P2")
    B = g.line_line_intersect(g.Line(A, P1), l_bc)
    C = g.line_line_intersect(g.Line(A, P2), l_bc)
    bc_clear = (1880.0, D[1])  # far right on solid l_bc, unobstructed!
    d.construct_line(A, P1); d.style(color="sky", pattern="solid", weight="thin")
    d.select_objects(bc_clear, clear_first=False); d.construct("intersection"); d.show_labels(); d.rename_selected_label("B")
    d.deselect(); B = r.find_actual_dot(d, B, radius=40)
    d.construct_line(A, P2); d.style(color="sky", pattern="solid", weight="thin")
    d.select_objects(bc_clear, clear_first=False); d.construct("intersection"); d.show_labels(); d.rename_selected_label("C")
    d.deselect(); C = r.find_actual_dot(d, C, radius=40)
    for X, Y in [(A, B), (B, C), (C, A)]:
        d.construct_segment(X, Y); d.style(color="blue", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_rev_ex104.png")
    d.drag_vertex(s2, [(1180, 300), (1050, 300), s2], step_dur=0.55)
    d.finish_problem("sketches/ch03/rev_ex104_given_ha_ta_bplusc.gsp")


def build_rev_105(d: GSPDriver) -> None:
    """Ch. III Misc Ex. 105: Construct ABC given external-bisector circumcircle chords A''B, B''C, C''A."""
    d.begin_problem("videos/ch03_rev_ex105_given_ext_bisector_chords.mp4")
    # Triangle A''B''C'' has side lengths x=A''B, y=B''C, z=C''A!
    # Its anticomplementary triangle is IaIbIc, whose orthic triangle IS ABC!
    x1, x2 = (140, 170), (500, 170)   # x = 360
    y1, y2 = (140, 235), (470, 235)   # y = 330
    z1, z2 = (140, 300), (440, 300)   # z = 300
    d.add_point(x1, "x1"); d.add_point(x2, "x2"); d.construct_segment(x1, x2); d.style(color="red", weight="medium")
    d.add_point(y1, "y1"); d.add_point(y2, "y2"); d.construct_segment(y1, y2); d.style(color="green", weight="medium")
    d.add_point(z1, "z1"); d.add_point(z2, "z2"); d.construct_segment(z1, z2); d.style(color="orange", weight="medium")

    # Step 1: SSS triangle A''B''C'' with B''C''=x, C''A''=y, A''B''=z!
    Bpp = (940, 900); B_r = (1480, 900)
    d.add_point(Bpp, "B''"); d.add_point(B_r)
    Cpp = r.lay_off_on_ray(d, Bpp, B_r, g.midpoint(x1, x2), g.dist(x1, x2),
                           label="C''", hide_ray=True, hide_dir_pt=True, ray_already_exists=False)
    d.construct_circle_by_radius(Bpp, g.midpoint(z1, z2)); d.style(color="sky", weight="thin")
    d.construct_circle_by_radius(Cpp, g.midpoint(y1, y2)); d.style(color="sky", weight="thin")
    c_b = g.Circle(Bpp, g.dist(z1, z2)); c_c = g.Circle(Cpp, g.dist(y1, y2))
    App = min(g.circle_circle_intersect(c_b, c_c), key=lambda pt: pt[1])
    d.construct_intersection(g.pick_safe_click_on_circle(c_b, [App], bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_c, [App], bounds=BOUNDS), "A''")
    for X, Y in [(App, Bpp), (Bpp, Cpp), (Cpp, App)]:
        d.construct_segment(X, Y); d.style(color="green", weight="medium")

    # Step 2: Anticomplementary triangle Ia-Ib-Ic (parallels through A'', B'', C'' to opposite sides!)
    d.construct_parallel(App, g.midpoint(Bpp, Cpp)); d.style(color="orange", weight="thin")
    d.construct_parallel(Bpp, g.midpoint(Cpp, App)); d.style(color="orange", weight="thin")
    d.construct_parallel(Cpp, g.midpoint(App, Bpp)); d.style(color="orange", weight="thin")
    la = g.parallel_line(App, g.Line(Bpp, Cpp))
    lb = g.parallel_line(Bpp, g.Line(Cpp, App))
    lc = g.parallel_line(Cpp, g.Line(App, Bpp))
    Ia = g.line_line_intersect(lb, lc)
    Ib = g.line_line_intersect(lc, la)
    Ic = g.line_line_intersect(la, lb)
    d.construct_intersection(g.midpoint(Bpp, Ia), g.midpoint(Cpp, Ia), "Ia")
    d.construct_intersection(g.midpoint(Cpp, Ib), g.midpoint(App, Ib), "Ib")
    d.construct_intersection(g.midpoint(App, Ic), g.midpoint(Bpp, Ic), "Ic")

    # Step 3: Orthic triangle of Ia-Ib-Ic IS triangle ABC!
    d.invoke_tool("Orthocenter", Ia, Ib, Ic)
    A = g.Line(Ib, Ic).project(Ia); B = g.Line(Ic, Ia).project(Ib); C = g.Line(Ia, Ib).project(Ic)
    d.label_point(A, "A"); d.label_point(B, "B"); d.label_point(C, "C")
    for X, Y in [(A, B), (B, C), (C, A)]:
        d.construct_segment(X, Y); d.style(color="blue", weight="thick")
    d.invoke_tool("Circumcircle", A, B, C)

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_rev_ex105.png")
    d.drag_vertex(x2, [(540, 170), (460, 170), x2], step_dur=0.55)
    d.finish_problem("sketches/ch03/rev_ex105_given_ext_bisector_chords.gsp")


def build_rev_106(d: GSPDriver) -> None:
    """Ch. III Misc Ex. 106: In given circle (O, R), inscribe right triangle of given inradius r with leg AB through P."""
    d.begin_problem("videos/ch03_rev_ex106_inscribe_right_tri_inradius_r_through_P.mp4")
    # Hypotenuse 2R, sum of legs b+c = 2R + 2r -> solve right triangle for legs (b, c) -> envelope circle (O, b/2) -> tangent from P!
    r1, r2 = (140, 180), (265, 180)   # r = 125
    d.add_point(r1, "r1"); d.add_point(r2, "r2"); d.construct_segment(r1, r2); d.style(color="red", weight="medium")

    O, R = (1180, 780), 340.0
    K = (O[0] + R, O[1])
    P = (740, 520)
    d.add_point(O, "O"); d.add_point(K, "K"); d.add_point(P, "P")
    d.construct_circle(O, K); d.style(color="purple", weight="thick")
    c_o = g.Circle(O, R)

    # Diameter KK' = 2R -> build b + c = 2R + 2r on helper line at bottom-left, solve right tri (b, c) with 45° ray!
    Kp = r.reflect_point_across_point(d, K, O)
    d.construct_segment(K, Kp); d.style(color="sky", weight="hairline")  # 2R
    r3 = r.reflect_point_across_point(d, r1, r2)
    d.construct_segment(r1, r3); d.style(color="sky", weight="hairline")  # 2r

    S1 = (150, 1280); S_dir = (1150, 1280)
    d.add_point(S1, "S1"); d.add_point(S_dir)
    S_2R = r.lay_off_on_ray(d, S1, S_dir, g.lerp(K, Kp, 0.25), 2 * R, hide_ray=False, hide_dir_pt=False, ray_already_exists=False)
    S2 = r.lay_off_on_ray(d, S_2R, S_dir, g.lerp(r2, r3, 0.5), 2 * g.dist(r1, r2), label="S2", hide_ray=False, hide_dir_pt=False, ray_already_exists=True)
    # 45° ray at S2 pointing UP-LEFT: perp at S2 + bisect right angle!
    d.construct_perp(S2, g.lerp(S1, S_2R, 0.5)); d.style(color="sky", weight="hairline")
    S2_u = (S2[0], S2[1] - 250); d.add_point(S2_u)
    d.construct_angle_bisector(S1, S2, S2_u); d.style(color="sky", weight="hairline")
    l_45 = g.angle_bisector_line(S1, S2, S2_u)
    # Circle (S1, 2R) meets 45° ray at Q -> projection Qf on S1-S2 gives legs S1-Qf (= b) and Qf-Q (= c)!
    d.construct_circle(S1, S_2R); d.style(color="sky", pattern="solid", weight="hairline")
    c_2R = g.Circle(S1, 2 * R)
    qs = g.line_circle_intersect(l_45, c_2R)
    Q = min(qs, key=lambda pt: pt[0])
    d.construct_intersection(g.pick_safe_click_on_line(l_45, [S2, qs[0], qs[1]], bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_2R, [S_2R, qs[0], qs[1]], bounds=BOUNDS))
    d.deselect(); Q = r.find_actual_dot(d, Q, radius=30); d.label_point(Q, "Q")
    d.construct_perp(Q, g.lerp(S1, S_2R, 0.5)); d.style(color="sky", pattern="solid", weight="hairline")
    Qf = g.Line(S1, S2).project(Q)
    d.select_objects(g.lerp(S1, S_2R, 0.25), clear_first=False); d.construct("intersection")
    d.deselect(); Qf = r.find_actual_dot(d, Qf, radius=30); d.label_point(Qf, "Qf")
    d.construct_segment(S1, Qf); d.style(color="orange", pattern="solid", weight="thin")  # b
    Mb = g.midpoint(S1, Qf); d.construct("midpoint")
    d.select_objects(g.lerp(Mb, Qf, 0.5)); d.hide_selected()
    d.construct_segment(S1, Mb); d.style(color="orange", pattern="solid", weight="medium")  # b/2!

    # Concentric envelope circle (O, b/2) -> tangent from P meets (O, R) at A, B -> C = reflect(B, O)!
    d.construct_circle_by_radius(O, g.lerp(S1, Mb, 0.5)); d.style(color="orange", pattern="solid", weight="medium")
    c_env = g.Circle(O, g.dist(S1, Mb))
    d.construct_segment(O, P); d.style(color="sky", pattern="solid", weight="hairline")
    Mop = g.midpoint(O, P); d.construct("midpoint")
    d.construct_circle(Mop, O); d.style(color="sky", pattern="solid", weight="hairline")
    c_op = g.Circle(Mop, g.dist(Mop, O))
    ts = g.circle_circle_intersect(c_op, c_env)
    T = min(ts, key=lambda pt: pt[1])
    # c_op is ALREADY selected; add c_env at 0 deg directly (omit label — 2 intersections!)
    d.select_objects(c_env.point_at_angle(0.0), clear_first=False)
    d.construct("intersection")
    d.deselect(); T = r.find_actual_dot(d, T, radius=35); d.label_point(T, "T")
    d.construct_line(P, T); d.style(color="green", pattern="solid", weight="thin")
    l_ab = g.Line(P, T)
    abs_pts = g.line_circle_intersect(l_ab, c_o)
    A = min(abs_pts, key=lambda pt: pt[0]); B = max(abs_pts, key=lambda pt: pt[0])
    # l_ab is ALREADY selected; add c_o at 45 deg directly!
    d.select_objects(c_o.point_at_angle(45.0), clear_first=False)
    d.construct("intersection")
    d.deselect()
    A = r.find_actual_dot(d, A, radius=35); B = r.find_actual_dot(d, B, radius=35)
    d.label_point(A, "A"); d.label_point(B, "B")
    C = r.reflect_point_across_point(d, B, O, label="C")
    for X, Y in [(A, B), (B, C), (C, A)]:
        d.construct_segment(X, Y); d.style(color="blue", pattern="solid", weight="thick")
    d.invoke_tool("Incircle", A, B, C)

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_rev_ex106.png")
    d.drag_vertex(P, [(780, 480), (700, 560), P], step_dur=0.55)
    d.finish_problem("sketches/ch03/rev_ex106_inscribe_right_tri_inradius_r_through_P.gsp")


def build_rev_107(d: GSPDriver) -> None:
    """Ch. III Misc Ex. 107: Construct triangle given three points P, Q, R where the three internal bisectors meet incircle."""
    d.begin_problem("videos/ch03_rev_ex107_given_three_bisector_incircle_pts.mp4")
    # Pick P, Q, R from a clean acute triangle's incircle!
    A_ref, B_ref, C_ref = (920, 290), (520, 1060), (1480, 990)
    c_in_ref = g.incircle(A_ref, B_ref, C_ref); I_ref = c_in_ref.center
    P = g.add(I_ref, g.scale(g.unit(g.sub(A_ref, I_ref)), c_in_ref.radius))
    Q = g.add(I_ref, g.scale(g.unit(g.sub(B_ref, I_ref)), c_in_ref.radius))
    R = g.add(I_ref, g.scale(g.unit(g.sub(C_ref, I_ref)), c_in_ref.radius))
    d.add_point(P, "P"); d.add_point(Q, "Q"); d.add_point(R, "R")

    # Step 1: Incircle (I, r) is circumcircle of P, Q, R! Internal bisectors are lines IP, IQ, IR!
    d.invoke_tool("Circumcircle", P, Q, R)
    I = g.circumcenter(P, Q, R); d.label_point(I, "I")
    c_in = g.Circle(I, g.dist(I, P))
    d.construct_line(I, P); d.style(color="green", weight="thin")
    d.construct_line(I, Q); d.style(color="green", weight="thin")
    d.construct_line(I, R); d.style(color="green", weight="thin")
    la, lb, lc = g.Line(I, P), g.Line(I, Q), g.Line(I, R)

    # Step 2: Same orthic-of-excentral trick as Ex. 83 -> homothetic triangle P-B0-C0 centered at I!
    d.construct_perp(P, g.midpoint(I, P)); d.style(color="sky", weight="hairline")
    l_ext_a = g.perp_line(P, la)
    Ib0 = g.line_line_intersect(l_ext_a, lb); Ic0 = g.line_line_intersect(l_ext_a, lc)
    d.construct_intersection(g.pick_safe_click_on_line(l_ext_a, [P, Ib0], bounds=BOUNDS),
                             g.pick_safe_click_on_line(lb, [I, Q, Ib0], bounds=BOUNDS), "Ib0")
    d.construct_intersection(g.pick_safe_click_on_line(l_ext_a, [P, Ic0], bounds=BOUNDS),
                             g.pick_safe_click_on_line(lc, [I, R, Ic0], bounds=BOUNDS), "Ic0")
    d.construct_perp(Ic0, g.midpoint(I, Q)); d.style(color="sky", weight="hairline")
    d.construct_perp(Ib0, g.midpoint(I, R)); d.style(color="sky", weight="hairline")
    l_ic_ia = g.perp_line(Ic0, lb); l_ib_ia = g.perp_line(Ib0, lc)
    B0 = g.line_line_intersect(lb, l_ic_ia); C0 = g.line_line_intersect(lc, l_ib_ia)
    d.construct_intersection(g.pick_safe_click_on_line(lb, [I, Q, Ib0, B0], bounds=BOUNDS),
                             g.pick_safe_click_on_line(l_ic_ia, [Ic0, B0], bounds=BOUNDS), "B0")
    d.construct_intersection(g.pick_safe_click_on_line(lc, [I, R, Ic0, C0], bounds=BOUNDS),
                             g.pick_safe_click_on_line(l_ib_ia, [Ib0, C0], bounds=BOUNDS), "C0")
    d.construct_segment(B0, C0); d.style(color="sky", weight="hairline")
    d.construct_segment(C0, P); d.style(color="sky", weight="hairline")
    d.construct_segment(P, B0); d.style(color="sky", weight="hairline")

    # Step 3: Tangents to (I, r) parallel to B0C0, C0P, PB0 -> touchpoints X, Y, Z -> intersections A, B, C!
    side_lines = []
    for (U, V), V_opp, lbl in [((B0, C0), P, "X"), ((C0, P), B0, "Y"), ((P, B0), C0, "Z")]:
        d.construct_perp(I, g.midpoint(U, V)); d.style(color="sky", weight="hairline")
        lp = g.perp_line(I, g.Line(U, V))
        # Pick intersection on same side of I as segment U-V (i.e. opposite V_opp)
        ts = g.line_circle_intersect(lp, c_in)
        T = max(ts, key=lambda pt: g.dist(pt, V_opp))
        d.construct_intersection(g.pick_safe_click_on_line(lp, [I, ts[0], ts[1]], bounds=BOUNDS),
                                 g.pick_safe_click_on_circle(c_in, [P, Q, R, ts[0], ts[1]], bounds=BOUNDS))
        d.label_point(T, lbl)
        d.construct_perp(T, g.midpoint(I, T)); d.style(color="sky", weight="thin")
        side_lines.append(g.perp_line(T, lp))

    l_bc, l_ca, l_ab = side_lines
    A = g.line_line_intersect(l_ab, l_ca)
    B = g.line_line_intersect(l_ab, l_bc)
    C = g.line_line_intersect(l_bc, l_ca)
    d.construct_intersection(g.pick_safe_click_on_line(l_ab, [A, B], bounds=BOUNDS),
                             g.pick_safe_click_on_line(l_ca, [A, C], bounds=BOUNDS), "A")
    d.construct_intersection(g.pick_safe_click_on_line(l_ab, [A, B], bounds=BOUNDS),
                             g.pick_safe_click_on_line(l_bc, [B, C], bounds=BOUNDS), "B")
    d.construct_intersection(g.pick_safe_click_on_line(l_bc, [B, C], bounds=BOUNDS),
                             g.pick_safe_click_on_line(l_ca, [A, C], bounds=BOUNDS), "C")
    for X, Y in [(A, B), (B, C), (C, A)]:
        d.construct_segment(X, Y); d.style(color="blue", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_rev_ex107.png")
    d.drag_vertex(P, [(P[0] + 20, P[1] + 5), (P[0] - 20, P[1] + 5), P], step_dur=0.55)
    d.finish_problem("sketches/ch03/rev_ex107_given_three_bisector_incircle_pts.gsp")


def build_rev_108(d: GSPDriver) -> None:
    """Ch. III Misc Ex. 108: Construct triangle given altitude AD = h_a and ratios AE:EC = m1:n1, AF:FB = m2:n2."""
    d.begin_problem("videos/ch03_rev_ex108_given_ha_and_altitude_foot_ratios.mp4")
    # Givens: ha = 440, m1 = 160, n1 = 220 (s1=380), m2 = 130, n2 = 240 (s2=370)!
    # Geometric means g1 = sqrt(m1*(m1+n1)), g2 = sqrt(m2*(m2+n2)) give exact similar triangle AB0C0 -> scale to ha!
    h1, h2 = (140, 165), (580, 165)    # ha = 440
    # Ratio 1 on line y=230: [140..300..520] (m1=160, n1=220)
    r1a, r1m, r1b = (140, 230), (300, 230), (520, 230)
    # Ratio 2 on line y=295: [140..270..510] (m2=130, n2=240)
    r2a, r2m, r2b = (140, 295), (270, 295), (510, 295)
    d.add_point(h1, "h1"); d.add_point(h2, "h2"); d.construct_segment(h1, h2); d.style(color="green", weight="medium")
    d.add_point(r1a, "r1a"); d.add_point(r1m, "r1m"); d.add_point(r1b, "r1b")
    d.construct_segment(r1a, r1b); d.style(color="orange", weight="medium")
    d.add_point(r2a, "r2a"); d.add_point(r2m, "r2m"); d.add_point(r2b, "r2b")
    d.construct_segment(r2a, r2b); d.style(color="purple", weight="medium")

    # Geometric mean g1 = sqrt(m1 * (m1+n1)) via semicircle on r1a-r1b and perp at r1m!
    # Wait: chord r1a-G1 on semicircle (r1a, r1b) with foot r1m has length sqrt(m1*(m1+n1))!! ONE STEP!!
    M1 = g.midpoint(r1a, r1b); d.construct_midpoint(M1)
    d.construct_circle(M1, r1a); d.style(color="sky", pattern="solid", weight="hairline")
    c_r1 = g.Circle(M1, g.dist(M1, r1a))
    d.construct_perp(r1m, g.lerp(r1a, r1b, 0.72)); d.style(color="sky", pattern="solid", weight="hairline")
    G1 = max(g.line_circle_intersect(g.perp_line(r1m, g.Line(r1a, r1b)), c_r1), key=lambda pt: pt[1])
    d.select_objects(c_r1.point_at_angle(45.0), clear_first=False); d.construct("intersection")
    d.deselect(); G1 = r.find_actual_dot(d, G1, radius=25); d.label_point(G1, "G1")
    # Hide vertical perp(r1m) immediately so it never crosses the lower-left fourth-proportional gauge!
    d.select_objects((r1m[0], 680.0)); d.hide_selected()
    d.construct_segment(r1a, G1); d.style(color="orange", pattern="solid", weight="medium")  # g1 = sqrt(m1*(m1+n1))!

    M2 = g.midpoint(r2a, r2b); d.construct_midpoint(M2)
    d.construct_circle(M2, r2a); d.style(color="sky", pattern="solid", weight="hairline")
    c_r2 = g.Circle(M2, g.dist(M2, r2a))
    d.construct_perp(r2m, g.lerp(r2a, r2b, 0.72)); d.style(color="sky", pattern="solid", weight="hairline")
    G2 = max(g.line_circle_intersect(g.perp_line(r2m, g.Line(r2a, r2b)), c_r2), key=lambda pt: pt[1])
    d.select_objects(c_r2.point_at_angle(45.0), clear_first=False); d.construct("intersection")
    d.deselect(); G2 = r.find_actual_dot(d, G2, radius=25); d.label_point(G2, "G2")
    # Hide vertical perp(r2m) immediately (x=270 was literally 0.35px from midpoint(P_a, P_c)!)
    d.select_objects((r2m[0], 680.0)); d.hide_selected()
    d.construct_segment(r2a, G2); d.style(color="purple", pattern="solid", weight="medium")  # g2 = sqrt(m2*(m2+n2))!

    # Scale lengths cleanly by setting AE0 = m1, AC0 = m1 + n1 (from r1a-r1m-r1b),
    # and AB0 = (m2 + n2) * g1 / g2 (ONE fourth proportional g2 : g1 = (m2+n2) : AB0)!
    # Angle ray O0->v0 up-right through completely open white space (zero crossings with givens/circles!)
    O0 = (160, 1280); u0 = (700, 1280); v0 = (540, 880)
    d.add_point(O0, "O0"); d.add_point(u0); d.add_point(v0)
    P_ab0 = _fourth_prop_on_ray(
        d, O0, u0, v0,
        g.midpoint(r2a, G2), g.dist(r2a, G2),
        g.midpoint(r1a, G1), g.dist(r1a, G1),
        g.lerp(r2m, r2b, 0.5), g.dist(r2a, r2b),
        label="Pab0",
    )
    # Hide ray O0->v0 well past v0 BEFORE constructing segment O0-P_ab0 so circle_by_radius always clicks the segment!
    v_hide = g.add(v0, g.scale(g.unit(g.sub(v0, O0)), 140.0))
    d.select_objects(v_hide); d.hide_selected()
    d.construct_segment(O0, P_ab0); d.style(color="sky", pattern="solid", weight="thin")  # AB0

    # Build similar triangle A-B0-C0 at A = (1020, 310): ray right-down for AC0 = m1+n1 (with E0 at m1), perp at E0 meets circle(A, AB0) at B0!
    A = (1020, 310); A_c = (1620, 870)
    d.add_point(A, "A"); d.add_point(A_c)
    d.construct_ray(A, A_c); d.style(color="sky", pattern="solid", weight="thin")
    # Lay off C0 = r1a-r1b FIRST while only r1a-r1b exists; THEN split r1a-r1b into r1a-r1m and r1m-r1b so r1a-r1m isn't shadowed!
    C0 = r.lay_off_on_ray(d, A, A_c, g.lerp(r1m, r1b, 0.5), g.dist(r1a, r1b), label="C0", hide_ray=False, hide_dir_pt=False, ray_already_exists=True)
    d.select_objects(g.lerp(r1m, r1b, 0.5)); d.hide_selected()
    d.construct_segment(r1a, r1m); d.style(color="orange", pattern="solid", weight="medium")
    d.construct_segment(r1m, r1b); d.style(color="orange", pattern="solid", weight="medium")
    E0 = r.lay_off_on_ray(d, A, A_c, g.lerp(r1a, r1m, 0.5), g.dist(r1a, r1m), label="E0", hide_ray=False, hide_dir_pt=False, ray_already_exists=True)
    d.construct_perp(E0, g.lerp(A, E0, 0.5)); d.style(color="sky", pattern="solid", weight="hairline")
    l_e0 = g.perp_line(E0, g.Line(A, A_c))
    d.construct_circle_by_radius(A, g.midpoint(O0, P_ab0)); d.style(color="sky", pattern="solid", weight="hairline")
    c_ab0 = g.Circle(A, g.dist(O0, P_ab0))
    B0 = min(g.line_circle_intersect(l_e0, c_ab0), key=lambda pt: pt[0])
    # c_ab0 is ALREADY selected; add l_e0 220px down-left of E0 (miles clear of "E0" label!) directly!
    le0_clear = g.add(E0, g.scale(g.unit(g.sub(B0, E0)), 220.0))
    d.select_objects(le0_clear, clear_first=False)
    d.construct("intersection")
    d.deselect(); B0 = r.find_actual_dot(d, B0, radius=35); d.label_point(B0, "B0")
    d.construct_ray(A, B0); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_segment(B0, C0); d.style(color="sky", pattern="solid", weight="thin")

    # Scale A-B0-C0 from A so altitude AD0 -> AD = ha!
    d.construct_perp(A, g.midpoint(B0, C0)); d.style(color="green", pattern="solid", weight="thin")
    l_ad = g.perp_line(A, g.Line(B0, C0))
    D0 = g.Line(B0, C0).project(A)
    D = r.lay_off_on_ray(d, A, D0, g.midpoint(h1, h2), g.dist(h1, h2), label="D", hide_ray=False, hide_dir_pt=False, ray_already_exists=True)
    d.construct_parallel(D, g.midpoint(B0, C0)); d.style(color="sky", pattern="solid", weight="thin")
    l_bc = g.parallel_line(D, g.Line(B0, C0))
    B = g.line_line_intersect(l_bc, g.Line(A, B0))
    C = g.line_line_intersect(l_bc, g.Line(A, C0))
    d.select_objects(g.pick_safe_click_on_ray(A, B0, [A, B0, B], bounds=BOUNDS), clear_first=False)
    d.construct("intersection"); d.show_labels(); d.rename_selected_label("B")
    d.deselect(); B = r.find_actual_dot(d, B, radius=35)
    d.construct_intersection(g.pick_safe_click_on_line(l_bc, [D, B, C], bounds=BOUNDS),
                             g.pick_safe_click_on_ray(A, A_c, [A, E0, C0, C], bounds=BOUNDS), "C")
    d.deselect(); C = r.find_actual_dot(d, C, radius=35)
    for X, Y in [(A, B), (B, C), (C, A)]:
        d.construct_segment(X, Y); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_segment(A, D); d.style(color="green", pattern="solid", weight="medium")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_rev_ex108.png")
    d.drag_vertex(h2, [(630, 165), (530, 165), h2], step_dur=0.55)
    d.finish_problem("sketches/ch03/rev_ex108_given_ha_and_altitude_foot_ratios.gsp")


def build_rev_109(d: GSPDriver) -> None:
    """Ch. III Misc Ex. 109: Construct triangle given in position two Euler points P, Q and centroid G."""
    d.begin_problem("videos/ch03_rev_ex109_given_two_euler_pts_P_Q_and_G.mp4")
    # Exact derivation: M = mid(P, Q), K = 4*M - 3*G, U1 = (2*Q + K)/3 => H = perp(K, PQ) n circle(diam P-U1)!
    # Then A = refl(H, P), B = refl(H, Q), C = refl(K, H)!
    A_ref, B_ref, C_ref = (880, 310), (560, 1020), (1460, 980)
    H_ref = g.orthocenter(A_ref, B_ref, C_ref)
    G = g.centroid(A_ref, B_ref, C_ref)
    P = g.midpoint(H_ref, A_ref); Q = g.midpoint(H_ref, B_ref)
    d.add_point(P, "P"); d.add_point(Q, "Q"); d.add_point(G, "G")

    # Step 1: M = mid(P, Q); K = G + 4*(M - G) via doubling twice! (M1 = refl(G, M) -> 2*(M-G); K = refl(G, M1) -> 4*(M-G)!)
    d.construct_segment(P, Q); d.style(color="green", weight="medium")
    M = g.midpoint(P, Q); d.construct_midpoint(M, "M")
    M1 = r.reflect_point_across_point(d, G, M)
    K = r.reflect_point_across_point(d, G, M1, label="K")

    # Step 2: U1 = (2*Q + K)/3 (1/3 from Q to K via parallel trisection using midpoint M = mid(P, Q) ->
    # QM : QP : Q_P3 = 1 : 2 : 3 where P3 = refl(M, P) stays compact and right inside canvas!)
    d.construct_segment(Q, K); d.style(color="sky", weight="thin")
    P3 = r.reflect_point_across_point(d, M, P)
    d.construct_segment(P3, K); d.style(color="sky", weight="hairline")
    d.construct_parallel(M, g.midpoint(P3, K)); d.style(color="sky", weight="hairline")
    U1 = g.line_line_intersect(g.parallel_line(M, g.Line(P3, K)), g.Line(Q, K))
    d.construct_intersection(g.pick_safe_click_on_line(g.parallel_line(M, g.Line(P3, K)), [M, U1], bounds=BOUNDS),
                             g.lerp(Q, K, 0.25), "U1")

    # Step 3: H = perp(K, PQ) n circle(diameter P-U1)!
    d.construct_perp(K, g.lerp(P, Q, 0.25)); d.style(color="orange", weight="thin")
    l_hk = g.perp_line(K, g.Line(P, Q))
    d.construct_segment(P, U1); d.style(color="sky", weight="hairline")
    Mpu = g.midpoint(P, U1); d.construct_midpoint(Mpu)
    d.construct_circle(Mpu, P); d.style(color="purple", weight="medium")
    c_pu = g.Circle(Mpu, g.dist(Mpu, P))
    hs = g.line_circle_intersect(l_hk, c_pu)
    H = min(hs, key=lambda pt: g.dist(pt, H_ref))
    d.construct_intersection(g.pick_safe_click_on_line(l_hk, [K, hs[0], hs[1]], bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_pu, [P, U1, hs[0], hs[1]], bounds=BOUNDS))
    d.label_point(H, "H")

    # Step 4: A = refl(H, P), B = refl(H, Q), C = refl(K, H)!
    A = r.reflect_point_across_point(d, H, P, label="A")
    B = r.reflect_point_across_point(d, H, Q, label="B")
    C = r.reflect_point_across_point(d, K, H, label="C")
    for X, Y in [(A, B), (B, C), (C, A)]:
        d.construct_segment(X, Y); d.style(color="blue", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_rev_ex109.png")
    d.drag_vertex(G, [(G[0] + 25, G[1] - 20), (G[0] - 25, G[1] + 20), G], step_dur=0.55)
    d.finish_problem("sketches/ch03/rev_ex109_given_two_euler_pts_P_Q_and_G.gsp")


def build_rev_110(d: GSPDriver) -> None:
    """Ch. III Misc Ex. 110: Construct triangle given base a, median m_a, and difference d = b - c."""
    d.begin_problem("videos/ch03_rev_ex110_given_a_ma_bminusc.mp4")
    # Apollonius: (b + c)^2 = (2*ma)^2 + a^2 - d^2 -> 2 right triangles give s = b+c -> b=(s+d)/2, c=(s-d)/2 -> SSS!
    a1, a2 = (140, 170), (680, 170)   # a = 540
    m1, m2 = (140, 235), (600, 235)   # ma = 460 -> 2*ma = 920
    d1, d2 = (140, 300), (340, 300)   # d = 200
    d.add_point(a1, "a1"); d.add_point(a2, "a2"); d.construct_segment(a1, a2); d.style(color="blue", weight="medium")
    d.add_point(m1, "m1"); d.add_point(m2, "m2"); d.construct_segment(m1, m2); d.style(color="green", weight="medium")
    d.add_point(d1, "d1"); d.add_point(d2, "d2"); d.construct_segment(d1, d2); d.style(color="orange", weight="medium")

    # Work at HALF scale for crisp fit: ((b+c)/2)^2 = ma^2 + (a/2)^2 - (d/2)^2!
    # Let u = hypot(ma, a/2), then s/2 = sqrt(u^2 - (d/2)^2)!
    # Then b = s/2 + d/2 and c = s/2 - d/2!! EVEN SIMPLER!!
    # Place base BC = a FIRST (while a1-a2 is unobstructed), then hide a1-a2 so a1-Ma has zero overlap!
    B = (1040, 1080); B_r = (1800, 1080)
    d.add_point(B, "B"); d.add_point(B_r)
    C = r.lay_off_on_ray(d, B, B_r, g.midpoint(a1, a2), g.dist(a1, a2),
                         label="C", hide_ray=True, hide_dir_pt=True, ray_already_exists=False)
    Ma = g.midpoint(a1, a2); d.construct_midpoint(Ma)
    d.select_objects(g.lerp(Ma, a2, 0.5)); d.hide_selected()
    d.construct_segment(a1, Ma); d.style(color="sky", pattern="solid", weight="hairline")
    Md = g.midpoint(d1, d2); d.construct_midpoint(Md)
    d.select_objects(g.lerp(Md, d2, 0.5)); d.hide_selected()
    d.construct_segment(d1, Md); d.style(color="sky", pattern="solid", weight="hairline")

    O0 = (160, 1260); u0 = (960, 1260); v0 = (160, 620)
    d.add_point(O0, "O0"); d.add_point(u0); d.add_point(v0)
    d.construct_line(O0, u0); d.style(color="sky", weight="hairline")
    d.construct_perp(O0, g.midpoint(O0, u0)); d.style(color="sky", weight="hairline")
    l_v = g.perp_line(O0, g.Line(O0, u0))
    Pa2 = r.lay_off_on_ray(d, O0, u0, g.lerp(a1, Ma, 0.5), g.dist(a1, Ma), hide_ray=False, hide_dir_pt=False, ray_already_exists=True)
    Pm = r.lay_off_on_ray(d, O0, v0, g.midpoint(m1, m2), g.dist(m1, m2), hide_ray=False, hide_dir_pt=False, ray_already_exists=True)
    d.construct_segment(Pa2, Pm); d.style(color="sky", weight="thin")  # u = hypot(ma, a/2)

    Pd2 = r.lay_off_on_ray(d, O0, u0, g.lerp(d1, Md, 0.5), g.dist(d1, Md), label="Pd2", hide_ray=True, hide_dir_pt=False, ray_already_exists=True)
    d.construct_circle_by_radius(Pd2, g.midpoint(Pa2, Pm)); d.style(color="sky", weight="hairline")
    c_u = g.Circle(Pd2, g.dist(Pa2, Pm))
    Ps2 = min(g.line_circle_intersect(l_v, c_u), key=lambda pt: pt[1])
    d.construct_intersection(g.pick_safe_click_on_line(l_v, [O0, Pm, Ps2], bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_u, [Ps2], bounds=BOUNDS), "Ps2")
    # O0-Ps2 = s/2 = (b+c)/2! Add/subtract d/2 along v0 -> Pb (len b), Pc (len c)!
    Pb = r.lay_off_on_ray(d, Ps2, v0, g.lerp(d1, Md, 0.5), g.dist(d1, Md), label="Pb", hide_ray=True, hide_dir_pt=False, ray_already_exists=True)
    Pc = r.lay_off_on_ray(d, Ps2, O0, g.lerp(d1, Md, 0.5), g.dist(d1, Md), label="Pc", hide_ray=True, hide_dir_pt=False, ray_already_exists=False)
    d.construct_segment(O0, Pb); d.style(color="red", pattern="solid", weight="thin")
    d.construct_segment(O0, Pc); d.style(color="purple", pattern="solid", weight="thin")

    # SSS triangle ABC on base BC = a!
    d.construct_circle_by_radius(B, g.lerp(O0, Pc, 0.5)); d.style(color="purple", pattern="solid", weight="thin")
    d.construct_circle_by_radius(C, g.lerp(Ps2, Pb, 0.5)); d.style(color="red", pattern="solid", weight="thin")
    c_bc = g.Circle(B, g.dist(O0, Pc)); c_cb = g.Circle(C, g.dist(O0, Pb))
    A = min(g.circle_circle_intersect(c_bc, c_cb), key=lambda pt: pt[1])
    d.construct_intersection(g.pick_safe_click_on_circle(c_bc, [A], bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_cb, [A], bounds=BOUNDS), "A")
    for X, Y in [(A, B), (B, C), (C, A)]:
        d.construct_segment(X, Y); d.style(color="blue", weight="thick")
    Ap = g.midpoint(B, C); d.construct_midpoint(Ap, "A'")
    d.construct_segment(A, Ap); d.style(color="green", weight="medium")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_rev_ex110.png")
    d.drag_vertex(d2, [(390, 300), (290, 300), d2], step_dur=0.55)
    d.finish_problem("sketches/ch03/rev_ex110_given_a_ma_bminusc.gsp")


def build_rev_111(d: GSPDriver) -> None:
    """Ch. III Misc Ex. 111: Fixed circle (O,R), fixed A on (O), variable chord BC through fixed P => H on circle, (N) tangent to 2 concentric circles."""
    d.begin_problem("videos/ch03_rev_ex111_fixed_A_chord_through_P_locus_H_ninepoint.mp4")
    O, R = (1020, 760), 370.0
    K = (O[0] + R, O[1])
    d.add_point(O, "O"); d.add_point(K, "K")
    d.construct_circle(O, K); d.style(color="purple", weight="medium")
    c_o = g.Circle(O, R)

    A = g.circle_point_at_angle(O, R, -108)
    P = (1080, 920)
    d.add_point(A, "A"); d.add_point(P, "P")

    # Free point B on (O) -> line BP meets (O) at C!
    B = g.circle_point_at_angle(O, R, 152)
    d.add_point(B, "B")
    d.construct_line(B, P); d.style(color="sky", weight="thin")
    C = max(g.line_circle_intersect(g.Line(B, P), c_o), key=lambda pt: g.dist(pt, B))
    d.construct_intersection(g.pick_safe_click_on_line(g.Line(B, P), [B, P, C], bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_o, [K, A, B, C], bounds=BOUNDS))
    d.label_point(C, "C")
    for X, Y in [(A, B), (B, C), (C, A)]:
        d.construct_segment(X, Y); d.style(color="blue", weight="thick")

    # Orthocenter H and nine-point circle (N)
    d.invoke_tool("Orthocenter", A, B, C)
    H = g.orthocenter(A, B, C); d.label_point(H, "H")
    d.invoke_tool("Nine-Point Circle", A, B, C)

    # (a) Fixed locus circle of H: center Oh = A + (P - O) (= reflect(O, mid(A, P))), radius OP!
    d.construct_segment(A, P); d.style(color="sky", weight="hairline")
    Map = g.midpoint(A, P); d.construct_midpoint(Map, "Map")
    Oh = r.reflect_point_across_point(d, O, Map, label="Oh")
    d.construct_segment(O, P); d.style(color="sky", weight="hairline")
    d.construct_circle_by_radius(Oh, g.midpoint(O, P)); d.style(color="red", weight="thick")

    # (b) Two fixed concentric envelope circles centered at Map with radii (R + OP)/2 and |R - OP|/2!
    d.construct_segment(O, K); d.style(color="sky", weight="hairline")
    Mr = g.midpoint(O, K); d.construct_midpoint(Mr)  # R/2
    Mp2 = g.midpoint(O, P); d.construct_midpoint(Mp2)  # OP/2
    d.construct_segment(O, Mr); d.style(color="sky", weight="hairline")
    d.construct_segment(O, Mp2); d.style(color="sky", weight="hairline")
    R_plus = r.lay_off_on_ray(d, Mr, K, g.lerp(O, Mp2, 0.5), g.dist(O, Mp2), hide_ray=True, hide_dir_pt=False, ray_already_exists=True)
    R_minus = r.lay_off_on_ray(d, Mr, O, g.lerp(O, Mp2, 0.5), g.dist(O, Mp2), hide_ray=True, hide_dir_pt=False, ray_already_exists=False)
    d.construct_segment(O, R_plus); d.style(color="sky", weight="hairline")
    d.construct_segment(O, R_minus); d.style(color="sky", weight="hairline")
    d.construct_circle_by_radius(Map, g.lerp(Mr, R_plus, 0.5)); d.style(color="green", weight="thick")
    d.construct_circle_by_radius(Map, g.lerp(O, R_minus, 0.5)); d.style(color="green", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_rev_ex111.png")
    B1 = g.circle_point_at_angle(O, R, 128)
    B2 = g.circle_point_at_angle(O, R, 178)
    d.drag_vertex(B, [B1, B2, B], step_dur=0.6)
    d.finish_problem("sketches/ch03/rev_ex111_fixed_A_chord_through_P_locus_H_ninepoint.gsp")


def build_rev_112(d: GSPDriver) -> None:
    """Ch. III Misc Ex. 112: Tangent at M on (O) meets diameter AA' in T => incenter of OMT traces 4 straight lines (45° through A, A')."""
    d.begin_problem("videos/ch03_rev_ex112_tangent_OMT_incenter_four_lines.mp4")
    O, R = (1020, 760), 340.0
    A = (O[0] + R, O[1])
    d.add_point(O, "O"); d.add_point(A, "A")
    d.construct_circle(O, A); d.style(color="purple", weight="thick")
    c_o = g.Circle(O, R)
    Ap = r.reflect_point_across_point(d, A, O, label="A'")
    d.construct_line(A, Ap); d.style(color="sky", weight="thin")

    # Four 45° locus lines through A and A' (connecting A, A' to top & bottom poles B_top, B_bot of (O)!!)!
    # CHECK: B_top = (O.x, O.y - R), B_bot = (O.x, O.y + R) => lines A-B_top, A-B_bot, A'-B_top, A'-B_bot make EXACT 45° with AA'!!
    d.construct_perp(O, g.midpoint(O, A)); d.style(color="sky", weight="hairline")
    l_v = g.perp_line(O, g.Line(A, Ap))
    bt, bb = g.line_circle_intersect(l_v, c_o)
    d.construct_intersection(g.pick_safe_click_on_line(l_v, [O, bt, bb], bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_o, [A, Ap, bt, bb], bounds=BOUNDS))
    for P_end, Q_end in [(A, bt), (A, bb), (Ap, bt), (Ap, bb)]:
        d.construct_line(P_end, Q_end); d.style(color="red", weight="thick")

    # Variable point M on (O) -> tangent at M meets line AA' at T -> incenter I of OMT glides right on red 45° line!
    M = g.circle_point_at_angle(O, R, -52)
    d.add_point(M, "M")
    d.construct_segment(O, M); d.style(color="blue", weight="thick")
    d.construct_perp(M, g.midpoint(O, M)); d.style(color="blue", weight="thin")
    l_mt = g.perp_line(M, g.Line(O, M))
    T = g.line_line_intersect(l_mt, g.Line(A, Ap))
    d.construct_intersection(g.pick_safe_click_on_line(l_mt, [M, T], bounds=BOUNDS),
                             g.pick_safe_click_on_line(g.Line(A, Ap), [A, Ap, O, T], bounds=BOUNDS), "T")
    d.construct_segment(M, T); d.style(color="blue", weight="thick")
    d.construct_segment(O, T); d.style(color="blue", weight="thick")
    d.invoke_tool("Incircle", O, M, T)
    I = g.incenter(O, M, T); d.label_point(I, "I")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_rev_ex112.png")
    M1 = g.circle_point_at_angle(O, R, -32)
    M2 = g.circle_point_at_angle(O, R, -72)
    d.drag_vertex(M, [M1, M2, M], step_dur=0.6)
    d.finish_problem("sketches/ch03/rev_ex112_tangent_OMT_incenter_four_lines.gsp")


def build_rev_113(d: GSPDriver) -> None:
    """Ch. III Misc Ex. 113: Fixed circumcircle (O,R) and fixed directions of AB, AC => tritangent centers trace congruent circles."""
    d.begin_problem("videos/ch03_rev_ex113_fixed_circumcircle_two_side_dirs_tritangent_loci.mp4")
    # Fixed directions d1, d2 at top-left, fixed circle (O, R)
    U1, V1 = (150, 200), (270, 390)
    U2, V2 = (380, 200), (520, 370)
    d.add_point(U1, "U1"); d.add_point(V1, "V1"); d.construct_segment(U1, V1); d.style(color="green", weight="medium")
    d.add_point(U2, "U2"); d.add_point(V2, "V2"); d.construct_segment(U2, V2); d.style(color="orange", weight="medium")

    O, R = (1060, 820), 330.0
    K = (O[0] + R, O[1])
    d.add_point(O, "O"); d.add_point(K, "K")
    d.construct_circle(O, K); d.style(color="purple", weight="thick")
    c_o = g.Circle(O, R)

    # Free point A on (O) -> parallels to U1V1 and U2V2 meet (O) at B, C -> incenter I traces congruent circle of radius R!
    A = g.circle_point_at_angle(O, R, -112)
    d.add_point(A, "A")
    d.construct_parallel(A, g.midpoint(U1, V1)); d.style(color="sky", weight="thin")
    d.construct_parallel(A, g.midpoint(U2, V2)); d.style(color="sky", weight="thin")
    l_ab = g.parallel_line(A, g.Line(U1, V1))
    l_ac = g.parallel_line(A, g.Line(U2, V2))
    B = max(g.line_circle_intersect(l_ab, c_o), key=lambda pt: g.dist(pt, A))
    C = max(g.line_circle_intersect(l_ac, c_o), key=lambda pt: g.dist(pt, A))
    d.construct_intersection(g.pick_safe_click_on_line(l_ab, [A, B], bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_o, [K, A, B], bounds=BOUNDS))
    d.label_point(B, "B")
    d.construct_intersection(g.pick_safe_click_on_line(l_ac, [A, C], bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_o, [K, A, B, C], bounds=BOUNDS))
    d.label_point(C, "C")
    for X, Y in [(A, B), (B, C), (C, A)]:
        d.construct_segment(X, Y); d.style(color="blue", weight="thick")

    d.invoke_tool("Incircle", A, B, C)
    I = g.incenter(A, B, C); d.label_point(I, "I")
    # Native GSP locus of I as A varies on (O) — a congruent circle of radius R!
    d.construct_locus(I, A); d.style(color="red", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_rev_ex113.png")
    A1 = g.circle_point_at_angle(O, R, -82)
    A2 = g.circle_point_at_angle(O, R, -138)
    d.drag_vertex(A, [A1, A2, A], step_dur=0.6)
    d.finish_problem("sketches/ch03/rev_ex113_fixed_circumcircle_two_side_dirs_tritangent_loci.gsp")


def build_rev_114(d: GSPDriver) -> None:
    """Ch. III Misc Ex. 114: Second common internal tangent of incircles of ABD, ACD passes through incircle contact X of ABC."""
    d.begin_problem("videos/ch03_rev_ex114_subtriangle_incircles_common_tangent_through_X.mp4")
    A, B, C = _tri(d, (880, 290), (500, 1060), (1520, 1000))
    d.invoke_tool("Incircle", A, B, C)
    I = g.incenter(A, B, C); d.label_point(I, "I")
    d.construct_perp(I, g.lerp(B, C, 0.25)); d.style(color="sky", weight="hairline")
    X = g.Line(B, C).project(I)
    d.construct_intersection(g.midpoint(I, X), g.lerp(B, C, 0.25), "X")

    # Variable cevian AD -> incircles (I1) of ABD and (I2) of ACD!
    D = g.lerp(B, C, 0.56)
    d.add_point(D, "D")
    d.construct_segment(A, D); d.style(color="green", weight="thick")
    d.invoke_tool("Incircle", A, B, D); I1 = g.incenter(A, B, D); d.label_point(I1, "I1")
    d.invoke_tool("Incircle", A, C, D); I2 = g.incenter(A, C, D); d.label_point(I2, "I2")

    # Second common internal tangent to (I1) and (I2) is the reflection of line AD across centerline I1-I2!
    d.construct_line(I1, I2); d.style(color="orange", weight="thin")
    l_c = g.Line(I1, I2)
    d.select_objects(g.midpoint(I1, I2)); d.transform("mark_mirror")
    d.select_objects(A, D); d.transform("reflect")
    A_r = g.sub(g.scale(l_c.project(A), 2), A)
    D_r = g.sub(g.scale(l_c.project(D), 2), D)
    # Line A_r - D_r is the second common internal tangent and passes DEAD THROUGH fixed contact point X!
    d.construct_line(A_r, D_r); d.style(color="red", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_rev_ex114.png")
    d.drag_vertex(D, [g.lerp(B, C, 0.68), g.lerp(B, C, 0.36), D], step_dur=0.6)
    d.finish_problem("sketches/ch03/rev_ex114_subtriangle_incircles_common_tangent_through_X.gsp")


ALL_BUILDERS = {
    "rev_94": build_rev_94,
    "rev_95": build_rev_95,
    "rev_96": build_rev_96,
    "rev_97": build_rev_97,
    "rev_98": build_rev_98,
    "rev_99": build_rev_99,
    "rev_100": build_rev_100,
    "rev_101": build_rev_101,
    "rev_102": build_rev_102,
    "rev_103": build_rev_103,
    "rev_104": build_rev_104,
    "rev_105": build_rev_105,
    "rev_106": build_rev_106,
    "rev_107": build_rev_107,
    "rev_108": build_rev_108,
    "rev_109": build_rev_109,
    "rev_110": build_rev_110,
    "rev_111": build_rev_111,
    "rev_112": build_rev_112,
    "rev_113": build_rev_113,
    "rev_114": build_rev_114,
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

#!/usr/bin/env python3
"""
Chapter III — Review Exercises Part 2 (pp. 117–118, Exercises 25–48)
  Tritangent Circles Part 2 (Ex. 25–44)
  Altitudes Part 1 (Ex. 45–48)
24 dynamic Euclidean constructions built live in Geometer's Sketchpad 5.11.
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


def _arc_subtending_angle(
    d: GSPDriver,
    P: g.Pt,
    Q: g.Pt,
    W: g.Pt,
    d1: g.Pt,
    d2: g.Pt,
    upper: bool = True,
    lbl: str = "U",
) -> tuple[g.Pt, g.Circle]:
    """Construct circle through P, Q whose upper (or lower) arc subtends acute/obtuse angle d1-W-d2."""
    d.construct_segment(P, Q); d.style(color="sky", weight="thin")
    M = g.midpoint(P, Q); d.construct_midpoint(M)
    d.construct_perp(M, g.lerp(P, Q, 0.25)); d.style(color="sky", weight="thin")
    l_pb = g.perp_line(M, g.Line(P, Q))
    d.construct_perp(P, g.lerp(P, Q, 0.25)); d.style(color="sky", weight="thin")
    l_pperp = g.perp_line(P, g.Line(P, Q))
    v = g.sub(Q, P)
    n = (-v[1], v[0])
    if (upper and n[1] > 0) or (not upper and n[1] < 0):
        n = (-n[0], -n[1])
    Qp = g.add(P, g.scale(g.unit(n), 150))
    d.add_point(Qp)
    # Hide full perp line at P before copy_angle_to_ray creates a clean single-direction ray P->Qp!
    d.select_objects(g.add(P, g.scale(g.unit(n), -180.0))); d.hide_selected()
    sign_src = g.cross(g.sub(d1, W), g.sub(d2, W))
    sign_q = g.cross(g.sub(Qp, P), g.sub(Q, P))
    same_ori = (sign_src * sign_q) > 0
    l_pu = r.copy_angle_to_ray(d, W, d1, d2, P, Qp, same_orientation=same_ori, ray_dst_exists=False)
    U = g.line_line_intersect(l_pu, l_pb)
    # l_pu ray is ALREADY selected right after copy_angle_to_ray; add l_pb directly!
    d.select_objects(g.pick_safe_click_on_line(l_pb, [M, U], bounds=BOUNDS), clear_first=False)
    d.construct("intersection")
    d.show_labels(); d.rename_selected_label(lbl)
    U = r.find_actual_dot(d, U, radius=35)
    d.construct_circle(U, P); d.style(color="purple", pattern="solid", weight="medium")
    return U, g.Circle(U, g.dist(U, P))


def _fourth_prop_on_ray(
    d: GSPDriver,
    O: g.Pt,
    u_dir: g.Pt,
    v_dir: g.Pt,
    seg_a_click: g.Pt, len_a: float,
    seg_b_click: g.Pt, len_b: float,
    seg_c_click: g.Pt, len_c: float,
    label: str = "X",
    u_ray_exists: bool = False,
    hide_u_ray: bool = True,
    v_ray_exists: bool = False,
    hide_v_ray: bool = False,
) -> g.Pt:
    """Construct x = b*c/a along ray O->v_dir (a:b = c:x) using Thales parallels."""
    Pa = r.lay_off_on_ray(d, O, u_dir, seg_a_click, len_a, hide_ray=False, hide_dir_pt=False, ray_already_exists=u_ray_exists)
    Pb = r.lay_off_on_ray(d, O, u_dir, seg_b_click, len_b, hide_ray=hide_u_ray, hide_dir_pt=False, ray_already_exists=True)
    Pc = r.lay_off_on_ray(d, O, v_dir, seg_c_click, len_c, hide_ray=False, hide_dir_pt=False, ray_already_exists=v_ray_exists)
    d.construct_segment(Pa, Pc); d.style(color="sky", weight="thin")
    d.construct_parallel(Pb, g.midpoint(Pa, Pc)); d.style(color="sky", weight="thin")
    l_par = g.parallel_line(Pb, g.Line(Pa, Pc))
    l_v = g.Line(O, v_dir)
    X = g.line_line_intersect(l_par, l_v)
    par_click = g.pick_safe_click_on_line(l_par, [Pb, X], bounds=BOUNDS)
    ray_v_click = g.pick_safe_click_on_ray(O, v_dir, [O, v_dir, Pc, X], bounds=BOUNDS)
    d.construct_intersection(par_click, ray_v_click, label)
    if hide_v_ray:
        d.select_objects(ray_v_click)
        d.hide_selected()
    return X


# ============================================================================
# REVIEW EXERCISES — TRITANGENT CIRCLES PART 2 (Ex. 25–44)
# ============================================================================

def build_rev_25(d: GSPDriver) -> None:
    """Ch. III Rev Ex. 25: Construct triangle given a, r, b + c."""
    d.begin_problem("videos/ch03_rev_ex25_given_a_r_bplusc.mp4")
    # Givens: s = b+c (880), a (480), r (105) -> p - a = (s - a)/2 = 200 -> right tri (200, 105) gives A/2 & A!
    s1, s2 = (140, 170), (1020, 170)   # s = 880
    a1, a2 = (140, 235), (620, 235)    # a = 480
    r1, r2 = (140, 300), (245, 300)    # r = 105
    d.add_point(s1, "s1"); d.add_point(s2, "s2"); d.construct_segment(s1, s2); d.style(color="orange", weight="medium")
    d.add_point(a1, "a1"); d.add_point(a2, "a2"); d.construct_segment(a1, a2); d.style(color="blue", weight="medium")
    d.add_point(r1, "r1"); d.add_point(r2, "r2"); d.construct_segment(r1, r2); d.style(color="green", weight="medium")

    # Lay off a along s1->s2 -> remaining segment Sa-s2 = s - a -> midpoint gives p - a = (s-a)/2!
    Sa = r.lay_off_on_ray(d, s1, s2, g.midpoint(a1, a2), g.dist(a1, a2),
                          label="Sa", hide_ray=True, hide_dir_pt=False, ray_already_exists=True)
    d.construct_segment(Sa, s2); d.style(color="sky", weight="thin")
    Mp = g.midpoint(Sa, s2); d.construct_midpoint(Mp, "Mp")  # Sa-Mp = p - a!

    # Right triangle at Z0 = Mp with leg A0Z0 = p - a (segment Sa-Mp) and perp Z0I0 = r -> angle A/2 and full angle A!
    d.construct_perp(Mp, g.lerp(Sa, Mp, 0.5)); d.style(color="sky", weight="thin")
    l_zp = g.perp_line(Mp, g.Line(Sa, Mp))
    d.construct_circle_by_radius(Mp, g.midpoint(r1, r2)); d.style(color="green", weight="thin")
    c_zr = g.Circle(Mp, g.dist(r1, r2))
    I0 = max(g.line_circle_intersect(l_zp, c_zr), key=lambda pt: pt[1])
    d.construct_intersection(
        g.pick_safe_click_on_line(l_zp, [Mp, I0], bounds=BOUNDS),
        g.pick_safe_click_on_circle(c_zr, [I0], bounds=BOUNDS),
    )
    d.label_point(I0, "I0")
    d.select_objects(g.pick_safe_click_on_circle(c_zr, [Mp, I0], bounds=BOUNDS)); d.hide_selected()
    # Reflect Mp across line Sa-I0 to get Z0' -> angle Mp - Sa - Z0' = full angle A!!
    d.construct_line(Sa, I0); d.style(color="sky", weight="thin")
    d.select_objects(g.midpoint(Sa, I0))
    d.transform("mark_mirror")
    d.select_objects(Mp)
    d.transform("reflect")
    Fm = g.Line(Sa, I0).project(Mp)
    Z0p = g.sub(g.scale(Fm, 2), Mp)
    # Hide mirror line Sa-I0 before _arc_subtending_angle calls copy_angle_to_ray (avoids chord midpoint collision!)
    d.select_objects(g.pick_safe_click_on_line(g.Line(Sa, I0), [Sa, I0, Mp, Z0p], bounds=BOUNDS)); d.hide_selected()
    d.construct_segment(Sa, Mp); d.style(color="purple", weight="thin")
    d.construct_segment(Sa, Z0p); d.style(color="purple", weight="thin")

    # Place base BC = a; circumcircle on BC subtending angle A; lower arc midpoint M; circle(M, MB) n parallel at height r -> I!
    B = (780, 1020)
    B_r = (1460, 1020)
    d.add_point(B, "B"); d.add_point(B_r)
    C = r.lay_off_on_ray(d, B, B_r, g.midpoint(a1, a2), g.dist(a1, a2),
                         label="C", hide_ray=True, hide_dir_pt=True, ray_already_exists=False)
    O, c_o = _arc_subtending_angle(d, B, C, Sa, Mp, Z0p, upper=True, lbl="O")
    l_pb = g.perp_bisector(B, C)
    M = max(g.line_circle_intersect(l_pb, c_o), key=lambda pt: pt[1])
    d.construct_intersection(
        g.pick_safe_click_on_line(l_pb, [g.midpoint(B, C), O, M], bounds=BOUNDS),
        g.pick_safe_click_on_circle(c_o, [B, C, M], bounds=BOUNDS),
    )
    d.label_point(M, "M")
    d.construct_circle(M, B); d.style(color="orange", weight="thin")
    c_m = g.Circle(M, g.dist(M, B))

    # Parallel to BC at height r above BC meets (M, MB) at I!
    d.construct_circle_by_radius(g.midpoint(B, C), g.midpoint(r1, r2)); d.style(color="sky", weight="thin")
    c_mr = g.Circle(g.midpoint(B, C), g.dist(r1, r2))
    Hr = min(g.line_circle_intersect(l_pb, c_mr), key=lambda pt: pt[1])
    d.construct_intersection(
        g.pick_safe_click_on_line(l_pb, [g.midpoint(B, C), O, M, Hr], bounds=BOUNDS),
        g.pick_safe_click_on_circle(c_mr, [Hr], bounds=BOUNDS),
    )
    d.construct_parallel(Hr, g.lerp(B, C, 0.25)); d.style(color="green", weight="thin")
    l_hr = g.parallel_line(Hr, g.Line(B, C))
    is_pts = g.line_circle_intersect(l_hr, c_m)
    I = min(is_pts, key=lambda pt: pt[0])
    d.construct_intersection(
        g.pick_safe_click_on_line(l_hr, [Hr, is_pts[0], is_pts[1]], bounds=BOUNDS),
        g.pick_safe_click_on_circle(c_m, [B, C, is_pts[0], is_pts[1]], bounds=BOUNDS),
    )
    d.label_point(I, "I")

    # Line MI meets circumcircle (O) at A!
    d.construct_line(M, I); d.style(color="sky", pattern="solid", weight="thin")
    A = max(g.line_circle_intersect(g.Line(M, I), c_o), key=lambda pt: g.dist(pt, M))
    # Line M-I is ALREADY selected; add c_o at 0 deg (open right side!) directly!
    d.select_objects(c_o.point_at_angle(0.0), clear_first=False)
    d.construct("intersection")
    A = r.find_actual_dot(d, A, radius=40)
    d.label_point(A, "A")
    for X, Y in [(A, B), (B, C), (C, A)]:
        d.construct_segment(X, Y); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_circle_by_radius(I, g.midpoint(r1, r2)); d.style(color="red", weight="medium")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_rev_ex25.png")
    d.drag_vertex(s2, [(1060, 170), (980, 170), s2], step_dur=0.55)
    d.finish_problem("sketches/ch03/rev_ex25_given_a_r_bplusc.gsp")


def build_rev_26(d: GSPDriver) -> None:
    """Ch. III Rev Ex. 26: Construct triangle given a, h_a, b - c."""
    d.begin_problem("videos/ch03_rev_ex26_given_a_ha_bminusc.mp4")
    # Formula: x = A'D satisfies x^2 = (d/2)^2 + (d*ha / sqrt(a^2 - d^2))^2!
    a1, a2 = (140, 170), (680, 170)   # a = 540
    h1, h2 = (140, 235), (560, 235)   # ha = 420
    d1, d2 = (140, 300), (360, 300)   # d = b - c = 220
    d.add_point(a1, "a1"); d.add_point(a2, "a2"); d.construct_segment(a1, a2); d.style(color="blue", weight="medium")
    d.add_point(h1, "h1"); d.add_point(h2, "h2"); d.construct_segment(h1, h2); d.style(color="green", weight="medium")
    d.add_point(d1, "d1"); d.add_point(d2, "d2"); d.construct_segment(d1, d2); d.style(color="orange", weight="medium")
    Md = g.midpoint(d1, d2); d.construct_midpoint(Md)
    d.construct_segment(d1, Md); d.style(color="orange", weight="thin")

    # Step 1: k = sqrt(a^2 - d^2) via right triangle with leg d1-d2 and hypotenuse a!
    d.construct_perp(d2, g.lerp(d1, d2, 0.25)); d.style(color="sky", weight="thin")
    l_dperp = g.perp_line(d2, g.Line(d1, d2))
    d.construct_circle_by_radius(d1, g.midpoint(a1, a2)); d.style(color="sky", weight="thin")
    c_da = g.Circle(d1, g.dist(a1, a2))
    K_pt = max(g.line_circle_intersect(l_dperp, c_da), key=lambda pt: pt[1])
    d.construct_intersection(
        g.pick_safe_click_on_line(l_dperp, [d2, K_pt], bounds=BOUNDS),
        g.pick_safe_click_on_circle(c_da, [K_pt], bounds=BOUNDS),
    )
    d.label_point(K_pt, "K")
    d.construct_segment(d2, K_pt); d.style(color="purple", weight="thin")  # len = k = sqrt(a^2 - d^2)

    # Step 2: y = d*ha / k via fourth proportional at O0 = (140, 1280)
    O0 = (160, 1260); u0 = (760, 1260); v0 = (160, 820)
    d.add_point(O0, "O0"); d.add_point(u0); d.add_point(v0)
    Y_pt = _fourth_prop_on_ray(
        d, O0, u0, v0,
        g.midpoint(d2, K_pt), g.dist(d2, K_pt),
        g.lerp(d1, d2, 0.72), g.dist(d1, d2),
        g.midpoint(h1, h2), g.dist(h1, h2),
        label="Y",
        hide_u_ray=False,
    )
    # Step 3: x = hypot(d/2, y): lay off d/2 along O0->u0 to X0 -> segment X0-Y has length x!
    X0 = r.lay_off_on_ray(d, O0, u0, g.lerp(d1, Md, 0.5), g.dist(d1, Md),
                          label="X0", hide_ray=True, hide_dir_pt=False, ray_already_exists=True)
    d.construct_segment(X0, Y_pt); d.style(color="red", weight="medium")  # len = x = A'D!

    # Step 4: Place base BC = a, midpoint A', lay off x = A'D left of A' (so b = AC > c = AB), erect DA = ha!
    B = (920, 1060); B_r = (1660, 1060)
    d.add_point(B, "B"); d.add_point(B_r)
    C = r.lay_off_on_ray(d, B, B_r, g.midpoint(a1, a2), g.dist(a1, a2),
                         label="C", hide_ray=True, hide_dir_pt=True, ray_already_exists=False)
    d.construct_segment(B, C); d.style(color="blue", weight="thick")
    Ap = g.midpoint(B, C); d.construct_midpoint(Ap, "A'")
    D = r.lay_off_on_ray(d, Ap, B, g.midpoint(X0, Y_pt), g.dist(X0, Y_pt),
                         label="D", hide_ray=True, hide_dir_pt=False, ray_already_exists=False)
    d.construct_perp(D, g.lerp(Ap, C, 0.5)); d.style(color="green", weight="thin")
    l_ad = g.perp_line(D, g.Line(B, C))
    d.construct_circle_by_radius(D, g.midpoint(h1, h2)); d.style(color="green", weight="thin")
    c_dh = g.Circle(D, g.dist(h1, h2))
    A = min(g.line_circle_intersect(l_ad, c_dh), key=lambda pt: pt[1])
    d.construct_intersection(
        g.pick_safe_click_on_line(l_ad, [D, A], bounds=BOUNDS),
        g.pick_safe_click_on_circle(c_dh, [A], bounds=BOUNDS),
    )
    d.label_point(A, "A")
    d.construct_segment(A, B); d.style(color="blue", weight="thick")
    d.construct_segment(C, A); d.style(color="blue", weight="thick")
    d.construct_segment(A, D); d.style(color="green", weight="medium")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_rev_ex26.png")
    d.drag_vertex(d2, [(400, 300), (310, 300), d2], step_dur=0.55)
    d.finish_problem("sketches/ch03/rev_ex26_given_a_ha_bminusc.gsp")


def build_rev_27(d: GSPDriver) -> None:
    """Ch. III Rev Ex. 27: Construct triangle given r, r_a, and area S (= s0^2)."""
    d.begin_problem("videos/ch03_rev_ex27_given_r_ra_S.mp4")
    # p = s0^2 / r, p - a = s0^2 / ra -> a = p - (p - a), and right triangle (p-a, r) gives A/2 & A!
    r1, r2 = (140, 170), (260, 170)     # r = 120
    ra1, ra2 = (140, 235), (420, 235)   # ra = 280
    s1, s2 = (140, 300), (420, 300)     # s0 = 280 -> p = 653.3, p-a = 280, a = 373.3!
    d.add_point(r1, "r1"); d.add_point(r2, "r2"); d.construct_segment(r1, r2); d.style(color="green", weight="medium")
    d.add_point(ra1, "ra1"); d.add_point(ra2, "ra2"); d.construct_segment(ra1, ra2); d.style(color="purple", weight="medium")
    d.add_point(s1, "s1"); d.add_point(s2, "s2"); d.construct_segment(s1, s2); d.style(color="orange", weight="medium")

    # Fourth proportionals at O0=(220, 1180) along vertical ray v0 for p and p-a (well clear of left margin!)
    O0 = (220, 1180); u0 = (680, 1180); v0 = (220, 460)
    d.add_point(O0, "O0"); d.add_point(u0); d.add_point(v0)
    P_p = _fourth_prop_on_ray(
        d, O0, u0, v0,
        g.midpoint(r1, r2), g.dist(r1, r2),
        g.midpoint(s1, s2), g.dist(s1, s2),
        g.midpoint(s1, s2), g.dist(s1, s2),
        label="Pp",
        hide_u_ray=False,
        hide_v_ray=False,
    )
    P_pa = _fourth_prop_on_ray(
        d, O0, u0, v0,
        g.midpoint(ra1, ra2), g.dist(ra1, ra2),
        g.midpoint(s1, s2), g.dist(s1, s2),
        g.midpoint(s1, s2), g.dist(s1, s2),
        label="Ppa",
        u_ray_exists=True,
        hide_u_ray=True,
        v_ray_exists=True,
        hide_v_ray=True,
    )
    # Segment Ppa-Pp has length a = p - (p - a); segment O0-Ppa has length p - a!
    d.construct_segment(P_pa, P_p); d.style(color="blue", weight="medium")
    d.construct_segment(O0, P_pa); d.style(color="sky", weight="thin")

    # Right triangle (p-a, r) at O0 gives angle A/2 -> reflect to get full angle A!
    d.construct_circle_by_radius(P_pa, g.midpoint(r1, r2)); d.style(color="green", weight="thin")
    d.construct_perp(P_pa, g.lerp(O0, P_pa, 0.5)); d.style(color="sky", weight="thin")
    l_pp = g.perp_line(P_pa, g.Line(O0, P_pa))
    c_pr = g.Circle(P_pa, g.dist(r1, r2))
    I0 = max(g.line_circle_intersect(l_pp, c_pr), key=lambda pt: pt[0])
    d.construct_intersection(
        g.pick_safe_click_on_line(l_pp, [P_pa, I0], bounds=BOUNDS),
        g.pick_safe_click_on_circle(c_pr, [I0], bounds=BOUNDS),
    )
    d.label_point(I0, "I0")
    d.select_objects(g.pick_safe_click_on_circle(c_pr, [P_pa, I0], bounds=BOUNDS)); d.hide_selected()
    d.construct_line(O0, I0); d.style(color="sky", weight="thin")
    # Line O0-I0 is ALREADY selected right after construct_line; mark_mirror directly!
    d.transform("mark_mirror")
    d.select_objects(P_pa)
    d.transform("reflect")
    Fp = g.Line(O0, I0).project(P_pa)
    Z0p = g.sub(g.scale(Fp, 2), P_pa)
    Z0p = r.find_actual_dot(d, Z0p, radius=30)
    # Hide mirror line O0-I0 before _arc_subtending_angle calls copy_angle_to_ray!
    d.select_objects(g.pick_safe_click_on_line(g.Line(O0, I0), [O0, I0, P_pa, Z0p], bounds=BOUNDS)); d.hide_selected()
    d.construct_segment(O0, Z0p); d.style(color="purple", weight="thin")

    # Now construct ABC from a (= Ppa-Pp), angle A (= Ppa-O0-Z0p), and r!
    B = (940, 1020); B_r = (1600, 1020)
    d.add_point(B, "B"); d.add_point(B_r)
    C = r.lay_off_on_ray(d, B, B_r, g.midpoint(P_pa, P_p), g.dist(P_pa, P_p),
                         label="C", hide_ray=True, hide_dir_pt=True, ray_already_exists=False)
    O, c_o = _arc_subtending_angle(d, B, C, O0, P_pa, Z0p, upper=True, lbl="O")
    l_pb = g.perp_bisector(B, C)
    M = max(g.line_circle_intersect(l_pb, c_o), key=lambda pt: pt[1])
    d.construct_intersection(
        g.pick_safe_click_on_line(l_pb, [g.midpoint(B, C), O, M], bounds=BOUNDS),
        g.pick_safe_click_on_circle(c_o, [B, C, M], bounds=BOUNDS),
    )
    M = r.find_actual_dot(d, M, radius=30)
    d.label_point(M, "M")
    d.construct_circle(M, B); d.style(color="orange", weight="thin")
    c_m = g.Circle(M, g.dist(M, B))
    d.construct_circle_by_radius(g.midpoint(B, C), g.midpoint(r1, r2)); d.style(color="sky", weight="thin")
    c_mr = g.Circle(g.midpoint(B, C), g.dist(r1, r2))
    Hr = min(g.line_circle_intersect(l_pb, c_mr), key=lambda pt: pt[1])
    d.construct_intersection(
        g.pick_safe_click_on_line(l_pb, [g.midpoint(B, C), O, M, Hr], bounds=BOUNDS),
        g.pick_safe_click_on_circle(c_mr, [Hr], bounds=BOUNDS),
    )
    d.construct_parallel(Hr, g.lerp(B, C, 0.25)); d.style(color="green", weight="thin")
    l_hr = g.parallel_line(Hr, g.Line(B, C))
    is_pts = g.line_circle_intersect(l_hr, c_m)
    I = min(is_pts, key=lambda pt: pt[0])
    d.construct_intersection(
        g.pick_safe_click_on_line(l_hr, [Hr, is_pts[0], is_pts[1]], bounds=BOUNDS),
        g.pick_safe_click_on_circle(c_m, [B, C, is_pts[0], is_pts[1]], bounds=BOUNDS),
    )
    d.deselect()
    I = r.find_actual_dot(d, I, radius=45)
    d.label_point(I, "I")
    d.construct_line(M, I); d.style(color="sky", pattern="solid", weight="thin")
    A = max(g.line_circle_intersect(g.Line(M, I), c_o), key=lambda pt: g.dist(pt, M))
    # Line M-I is ALREADY selected; add c_o at 0 deg (open right side!) directly!
    d.select_objects(c_o.point_at_angle(0.0), clear_first=False)
    d.construct("intersection")
    d.deselect()
    A = r.find_actual_dot(d, A, radius=45)
    d.label_point(A, "A")
    for X, Y in [(A, B), (B, C), (C, A)]:
        d.construct_segment(X, Y); d.style(color="blue", pattern="solid", weight="thick")
    d.construct_circle_by_radius(I, g.midpoint(r1, r2)); d.style(color="red", weight="medium")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_rev_ex27.png")
    d.drag_vertex(ra2, [(460, 235), (380, 235), ra2], step_dur=0.55)
    d.finish_problem("sketches/ch03/rev_ex27_given_r_ra_S.gsp")


def build_rev_28(d: GSPDriver) -> None:
    """Ch. III Rev Ex. 28: Construct triangle ABC given angle A and inradii r1, r2 of triangles ABI, ACI."""
    d.begin_problem("videos/ch03_rev_ex28_given_A_inradii_ABI_ACI.mp4")
    # Givens: r1 = 108, r2 = 102, angle A = 64° at A (puts B=(459,1106) and C=(1325,751) cleanly inside canvas!)
    r1a, r1b = (140, 175), (248, 175)
    r2a, r2b = (140, 240), (242, 240)
    d.add_point(r1a, "r1a"); d.add_point(r1b, "r1b"); d.construct_segment(r1a, r1b); d.style(color="green", weight="medium")
    d.add_point(r2a, "r2a"); d.add_point(r2b, "r2b"); d.construct_segment(r2a, r2b); d.style(color="orange", weight="medium")

    A = (960, 220)
    B0 = (440, 1140)
    ang_b0 = math.atan2(B0[1] - A[1], B0[0] - A[0])
    ang_c0 = ang_b0 - math.radians(64.0)
    C0 = (A[0] + 1060 * math.cos(ang_c0), A[1] + 1060 * math.sin(ang_c0))
    d.add_point(A, "A"); d.add_point(B0, "B0"); d.add_point(C0, "C0")
    d.construct_ray(A, B0); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_ray(A, C0); d.style(color="sky", pattern="solid", weight="thin")

    # Internal bisector Al of <A, and quarter-bisectors l1 (of <B0Al) and l2 (of <C0Al)!
    d.construct_angle_bisector(B0, A, C0); d.style(color="purple", weight="thin")
    l_bis = g.angle_bisector_line(B0, A, C0)
    L_pt = g.add(A, g.scale(g.unit(g.sub(l_bis.p2, A)), 240))
    d.add_point(L_pt, "L")
    d.construct_angle_bisector(B0, A, L_pt); d.style(color="sky", weight="thin")
    d.construct_angle_bisector(C0, A, L_pt); d.style(color="sky", weight="thin")
    l_q1 = g.angle_bisector_line(B0, A, L_pt)
    l_q2 = g.angle_bisector_line(C0, A, L_pt)

    # Locate I1 at dist r1 from Al (left side) on l_q1, and I2 at dist r2 from Al (right side) on l_q2!
    d.construct_perp(L_pt, g.midpoint(A, L_pt)); d.style(color="sky", weight="thin")
    l_lp = g.perp_line(L_pt, l_bis)
    d.construct_circle_by_radius(L_pt, g.midpoint(r1a, r1b)); d.style(color="sky", weight="thin")
    c_lr1 = g.Circle(L_pt, g.dist(r1a, r1b))
    P_r1 = min(g.line_circle_intersect(l_lp, c_lr1), key=lambda pt: pt[0])
    d.select_objects(g.pick_safe_click_on_line(l_lp, [L_pt, P_r1], bounds=BOUNDS), clear_first=False)
    d.construct("intersection")
    d.select_objects(g.pick_safe_click_on_circle(c_lr1, [P_r1], bounds=BOUNDS)); d.hide_selected()

    d.construct_circle_by_radius(L_pt, g.midpoint(r2a, r2b)); d.style(color="sky", weight="thin")
    c_lr2 = g.Circle(L_pt, g.dist(r2a, r2b))
    P_r2 = max(g.line_circle_intersect(l_lp, c_lr2), key=lambda pt: pt[0])
    d.select_objects(g.pick_safe_click_on_line(l_lp, [L_pt, P_r1, P_r2], bounds=BOUNDS), clear_first=False)
    d.construct("intersection")
    d.select_objects(g.pick_safe_click_on_circle(c_lr2, [P_r2], bounds=BOUNDS)); d.hide_selected()
    I1 = g.line_line_intersect(g.parallel_line(P_r1, l_bis), l_q1)
    I2 = g.line_line_intersect(g.parallel_line(P_r2, l_bis), l_q2)
    d.construct_parallel(P_r1, g.midpoint(A, L_pt)); d.style(color="sky", pattern="solid", weight="thin")
    # Parallel through P_r1 is ALREADY selected; add l_q1 far below I1 (open space!) directly!
    d.select_objects(g.add(A, g.scale(g.unit(g.sub(I1, A)), 820.0)), clear_first=False)
    d.construct("intersection"); d.show_labels(); d.rename_selected_label("I1")
    I1 = r.find_actual_dot(d, I1, radius=30)

    d.construct_parallel(P_r2, g.midpoint(A, L_pt)); d.style(color="sky", pattern="solid", weight="thin")
    # Parallel through P_r2 is ALREADY selected; add l_q2 far below I2 (open space!) directly!
    d.select_objects(g.add(A, g.scale(g.unit(g.sub(I2, A)), 820.0)), clear_first=False)
    d.construct("intersection"); d.show_labels(); d.rename_selected_label("I2")
    I2 = r.find_actual_dot(d, I2, radius=30)

    d.construct_circle_by_radius(I1, g.midpoint(r1a, r1b)); d.style(color="green", pattern="solid", weight="medium")
    d.construct_circle_by_radius(I2, g.midpoint(r2a, r2b)); d.style(color="orange", pattern="solid", weight="medium")

    # Circle through I1, I2 whose lower arc subtends <I1 I I2 = 135° - A/4!
    # Its center U lies on perp bisector of I1I2, on the UPPER side of I1I2, with <U I1 M12 = (135 - A/4) - 90 = 45 - A/4!
    # Wait: 45° - A/4 is complementary to 45° + A/4! Even simpler: angle between perp to I1I2 at I1 (pointing DOWN)
    # and ray I1->U (pointing UP-right) is 135° - A/4, so angle between ray I1->I2 and ray I1->U (going UP) is 45° - A/4!
    # Let's construct angle (45° - A/4) cleanly:
    # We ALREADY have angle A/4 = <B0 A I1! Construct a 45° angle (bisector of right angle!) at top-left, subtract A/4,
    # or simply construct angle 45° + A/4 (= 180° - (135° - A/4)) and use _arc_subtending_angle with upper=False (which
    # puts the center on the UPPER side of I1I2 so the LOWER arc subtends 180° - (45° + A/4) = 135° - A/4!!)!
    # CHECK: In _arc_subtending_angle(I1, I2, ..., upper=True) with angle theta = 45° + A/4:
    # The UPPER arc subtends theta = 45° + A/4, so the LOWER arc AUTOMATICALLY subtends 180° - theta = 135° - A/4!!
    # YES!! Build angle theta = 45° + A/4 at top-left W0!
    W0 = (150, 480); w_r = (350, 480)
    d.add_point(W0, "W0"); d.add_point(w_r)
    d.construct_segment(W0, w_r); d.style(color="sky", weight="thin")
    d.construct_perp(W0, g.midpoint(W0, w_r)); d.style(color="sky", weight="thin")
    w_u = (150, 280); d.add_point(w_u)
    d.construct_angle_bisector(w_r, W0, w_u); d.style(color="sky", weight="thin")
    w_45 = g.add(W0, g.scale(g.unit((1.0, -1.0)), 200))
    d.add_point(w_45, "w45")
    # Add A/4 = <Bs A I1 (small radius 160!) onto ray W0->w45
    Bs = g.add(A, g.scale(g.unit(g.sub(B0, A)), 160))
    d.add_point(Bs)
    d.construct_segment(A, Bs); d.style(color="sky", weight="thin")
    sign_q = g.cross(g.sub(Bs, A), g.sub(I1, A))
    l_th = r.copy_angle_to_ray(d, A, Bs, I1, W0, w_45, same_orientation=(sign_q < 0), ray_dst_exists=False)
    w_th = g.add(W0, g.scale(g.unit(g.sub(l_th.p2, W0)), 200))
    d.add_point(w_th, "wth")

    # Circle through I1, I2 whose upper arc subtends 45° + A/4 => lower arc subtends 135° - A/4!
    U, c_u = _arc_subtending_angle(d, I1, I2, W0, w_r, w_th, upper=True, lbl="U")
    is_pts = g.line_circle_intersect(l_bis, c_u)
    I = max(is_pts, key=lambda pt: pt[1])  # lower intersection on ray Al!
    d.construct_intersection(
        g.pick_safe_click_on_line(l_bis, [A, L_pt, is_pts[0], is_pts[1]], bounds=BOUNDS),
        g.pick_safe_click_on_circle(c_u, [I1, I2, is_pts[0], is_pts[1]], bounds=BOUNDS),
    )
    d.label_point(I, "I")
    I = r.find_actual_dot(d, I)

    # Tangent from I to (I1, r1) (other than Al) is reflection of Al across I-I1 -> meets AB0 at B!
    d.construct_line(I, I1); d.style(color="sky", weight="thin")
    d.transform("mark_mirror")
    d.select_objects(A)
    d.transform("reflect")
    A_r1 = g.sub(g.scale(g.Line(I, I1).project(A), 2), A)
    A_r1 = r.find_actual_dot(d, A_r1, radius=30)
    d.construct_line(I, A_r1); d.style(color="sky", weight="thin")
    B = g.line_line_intersect(g.Line(I, A_r1), g.Line(A, B0))
    # Line I-A_r1 is ALREADY selected; add ray A->B0 near B0 (clear open space!) directly!
    d.select_objects(g.lerp(A, B0, 0.85), clear_first=False)
    d.construct("intersection"); d.show_labels(); d.rename_selected_label("B")
    B = r.find_actual_dot(d, B, radius=35)

    # Tangent from I to (I2, r2) (other than Al) is reflection of Al across I-I2 -> meets AC0 at C!
    d.construct_line(I, I2); d.style(color="sky", weight="thin")
    d.transform("mark_mirror")
    d.select_objects(A)
    d.transform("reflect")
    A_r2 = g.sub(g.scale(g.Line(I, I2).project(A), 2), A)
    A_r2 = r.find_actual_dot(d, A_r2, radius=30)
    d.construct_line(I, A_r2); d.style(color="sky", weight="thin")
    C = g.line_line_intersect(g.Line(I, A_r2), g.Line(A, C0))
    d.select_objects(g.lerp(A, C0, 0.85), clear_first=False)
    d.construct("intersection"); d.show_labels(); d.rename_selected_label("C")
    C = r.find_actual_dot(d, C, radius=35)

    for X, Y in [(A, B), (B, C), (C, A)]:
        d.construct_segment(X, Y); d.style(color="blue", weight="thick")
    d.construct_segment(I, B); d.style(color="red", weight="thin")
    d.construct_segment(I, C); d.style(color="red", weight="thin")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_rev_ex28.png")
    d.drag_vertex(r1b, [(270, 175), (258, 175), r1b], step_dur=0.55)
    d.finish_problem("sketches/ch03/rev_ex28_given_A_inradii_ABI_ACI.gsp")


def build_rev_29(d: GSPDriver) -> None:
    """Ch. III Rev Ex. 29: Second tangent from bisector foot U to incircle makes angle |B - C| with BC."""
    d.begin_problem("videos/ch03_rev_ex29_tangent_from_U_to_incircle.mp4")
    A, B, C = _tri(d, (780, 300), (540, 1020), (1540, 980))
    d.invoke_tool("Incircle", A, B, C)
    I = g.incenter(A, B, C); d.label_point(I, "I")
    d.construct_line(A, I); d.style(color="green", weight="medium")
    U = g.line_line_intersect(g.Line(A, I), g.Line(B, C))
    d.construct_intersection(g.midpoint(I, U), g.lerp(B, C, 0.35), "U")

    # Reflect B across line I-U -> point B' on second tangent from U to incircle!
    d.construct_line(I, U); d.style(color="sky", weight="thin")
    d.select_objects(g.midpoint(I, U))
    d.transform("mark_mirror")
    d.select_objects(B)
    d.transform("reflect")
    Bp = g.sub(g.scale(g.Line(I, U).project(B), 2), B)
    d.construct_line(U, Bp); d.style(color="red", weight="thick")
    # Also draw altitude AD so angle <DAU = |B-C|/2 visually doubles to angle(UT, BC) = |B - C|!
    d.construct_perp(A, g.lerp(B, C, 0.72)); d.style(color="orange", pattern="dashed", weight="thin")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_rev_ex29.png")
    d.drag_vertex(A, [(900, 290), (700, 350), A], step_dur=0.55)
    d.finish_problem("sketches/ch03/rev_ex29_tangent_from_U_to_incircle.gsp")


def build_rev_30(d: GSPDriver) -> None:
    """Ch. III Rev Ex. 30: Construct triangle given R, r_a + r, and II_a = 2d."""
    d.begin_problem("videos/ch03_rev_ex30_given_R_ra_plus_r_IIa.mp4")
    # Givens: R=370, s=ra+r=460 (-> s/2=230), 2d=IIa=560 (-> d=280)!
    R1, R2 = (140, 170), (510, 170)
    s1, s2 = (140, 235), (600, 235)
    d1, d2 = (140, 300), (700, 300)
    d.add_point(R1, "R1"); d.add_point(R2, "R2"); d.construct_segment(R1, R2); d.style(color="purple", weight="medium")
    d.add_point(s1, "s1"); d.add_point(s2, "s2"); d.construct_segment(s1, s2); d.style(color="orange", weight="medium")
    d.add_point(d1, "d1"); d.add_point(d2, "d2"); d.construct_segment(d1, d2); d.style(color="green", weight="medium")
    Ms = g.midpoint(s1, s2); d.construct_midpoint(Ms)
    Md = g.midpoint(d1, d2); d.construct_midpoint(Md)
    d.construct_segment(s1, Ms); d.style(color="orange", weight="thin")  # (ra+r)/2
    d.construct_segment(d1, Md); d.style(color="green", weight="thin")   # d = IIa/2

    # Circumcircle (O, R), bottom arc midpoint M, circle (M, d) meets (O, R) at B, C!
    O = (1140, 740)
    d.add_point(O, "O")
    d.construct_circle_by_radius(O, g.midpoint(R1, R2)); d.style(color="purple", weight="thick")
    R_val = g.dist(R1, R2)
    c_o = g.Circle(O, R_val)
    M = (O[0], O[1] + R_val)
    d.add_point(M, "M")
    d.construct_circle_by_radius(M, g.lerp(d1, Md, 0.5)); d.style(color="green", weight="medium")
    c_m = g.Circle(M, g.dist(d1, Md))
    bc = g.circle_circle_intersect(c_o, c_m)
    B = min(bc, key=lambda pt: pt[0]); C = max(bc, key=lambda pt: pt[0])
    d.construct_intersection(
        g.pick_safe_click_on_circle(c_o, [M, B, C], bounds=BOUNDS),
        g.pick_safe_click_on_circle(c_m, [B, C], bounds=BOUNDS),
    )
    d.label_point(B, "B"); d.label_point(C, "C")
    d.construct_segment(B, C); d.style(color="blue", weight="thick")

    # Midpoint A' of BC -> MA' = (ra - r)/2! Lay off (ra+r)/2 upward from M along M->O -> point H_r at height r above A'!
    # Wait: M->O has length R, M->A' has length (ra-r)/2, so laying off (ra+r)/2 from M toward O lands at height
    # (ra+r)/2 - (ra-r)/2 = r ABOVE A' (i.e. above BC)!! OMG ONE SINGLE STEP!!
    Ap = g.midpoint(B, C); d.construct_midpoint(Ap, "A'")
    Hr = r.lay_off_on_ray(d, M, O, g.lerp(s1, Ms, 0.5), g.dist(s1, Ms),
                          label="Hr", hide_ray=True, hide_dir_pt=False, ray_already_exists=False)
    d.construct_parallel(Hr, g.lerp(B, C, 0.25)); d.style(color="orange", weight="thin")
    l_hr = g.parallel_line(Hr, g.Line(B, C))
    is_pts = g.line_circle_intersect(l_hr, c_m)
    I = min(is_pts, key=lambda pt: pt[0])
    d.construct_intersection(
        g.pick_safe_click_on_line(l_hr, [Hr, is_pts[0], is_pts[1]], bounds=BOUNDS),
        g.pick_safe_click_on_circle(c_m, [B, C, is_pts[0], is_pts[1]], bounds=BOUNDS),
    )
    d.label_point(I, "I")
    d.construct_line(M, I); d.style(color="sky", weight="thin")
    A = max(g.line_circle_intersect(g.Line(M, I), c_o), key=lambda pt: g.dist(pt, M))
    d.construct_intersection(
        g.pick_safe_click_on_line(g.Line(M, I), [M, I, A], bounds=BOUNDS),
        g.pick_safe_click_on_circle(c_o, [M, B, C, A], bounds=BOUNDS),
    )
    d.label_point(A, "A")
    d.construct_segment(A, B); d.style(color="blue", weight="thick")
    d.construct_segment(C, A); d.style(color="blue", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_rev_ex30.png")
    d.drag_vertex(s2, [(640, 235), (560, 235), s2], step_dur=0.55)
    d.finish_problem("sketches/ch03/rev_ex30_given_R_ra_plus_r_IIa.gsp")


def build_rev_31(d: GSPDriver) -> None:
    """Ch. III Rev Ex. 31: Parallels through I to sides intercept na, nb, nc: na/a + nb/b + nc/c = 2."""
    d.begin_problem("videos/ch03_rev_ex31_parallels_through_I_segments.mp4")
    A, B, C = _tri(d, (900, 290), (540, 1050), (1480, 990))
    d.invoke_tool("Incircle", A, B, C)
    I = g.incenter(A, B, C); d.label_point(I, "I")

    for (P, Q), (S1a, S1b), (S2a, S2b), col, l1, l2 in [
        ((B, C), (A, B), (A, C), "red", "Pb", "Pc"),
        ((C, A), (B, C), (B, A), "green", "Qc", "Qa"),
        ((A, B), (C, A), (C, B), "orange", "Ra", "Rb"),
    ]:
        d.construct_parallel(I, g.lerp(P, Q, 0.25)); d.style(color="sky", weight="thin")
        lp = g.parallel_line(I, g.Line(P, Q))
        X1 = g.line_line_intersect(lp, g.Line(S1a, S1b))
        X2 = g.line_line_intersect(lp, g.Line(S2a, S2b))
        d.construct_intersection(g.midpoint(I, X1), g.lerp(S1a, S1b, 0.45), l1)
        d.construct_intersection(g.midpoint(I, X2), g.lerp(S2a, S2b, 0.45), l2)
        d.construct_segment(X1, X2); d.style(color=col, weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_rev_ex31.png")
    d.drag_vertex(A, [(1050, 280), (780, 340), A], step_dur=0.55)
    d.finish_problem("sketches/ch03/rev_ex31_parallels_through_I_segments.gsp")


def build_rev_32(d: GSPDriver) -> None:
    """Ch. III Rev Ex. 32: Distances of incenter I from the three medians equal |b-c|r/(2ma), etc."""
    d.begin_problem("videos/ch03_rev_ex32_distances_I_to_medians.mp4")
    A, B, C = _tri(d, (800, 300), (540, 1040), (1500, 980))
    d.invoke_tool("Incircle", A, B, C)
    I = g.incenter(A, B, C); d.label_point(I, "I")
    Ap = g.midpoint(B, C); d.construct_midpoint(Ap, "A'")
    Bp = g.midpoint(C, A); d.construct_midpoint(Bp, "B'")
    Cp = g.midpoint(A, B); d.construct_midpoint(Cp, "C'")

    for V, Mv, lbl in [(A, Ap, "Ua"), (B, Bp, "Ub"), (C, Cp, "Uc")]:
        d.construct_segment(V, Mv); d.style(color="green", weight="medium")
        d.construct_perp(I, g.lerp(V, Mv, 0.25)); d.style(color="sky", weight="thin")
        U = g.Line(V, Mv).project(I)
        d.construct_intersection(g.midpoint(I, U), g.lerp(V, Mv, 0.72), lbl)
        d.construct_segment(I, U); d.style(color="red", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_rev_ex32.png")
    d.drag_vertex(A, [(940, 290), (700, 350), A], step_dur=0.55)
    d.finish_problem("sketches/ch03/rev_ex32_distances_I_to_medians.gsp")


def build_rev_33(d: GSPDriver) -> None:
    """Ch. III Rev Ex. 33: Construct triangle given r, angle A, and area S (= s0^2)."""
    d.begin_problem("videos/ch03_rev_ex33_given_r_A_S.mp4")
    # p = s0^2 / r -> build incircle (I, r) and excircle (Ia, ra) at dist p along angle A -> BC is internal common tangent!
    r1, r2 = (140, 175), (250, 175)    # r = 110
    s1, s2 = (140, 245), (410, 245)    # s0 = 270 -> p = 270^2 / 110 = 662.7!
    d.add_point(r1, "r1"); d.add_point(r2, "r2"); d.construct_segment(r1, r2); d.style(color="green", weight="medium")
    d.add_point(s1, "s1"); d.add_point(s2, "s2"); d.construct_segment(s1, s2); d.style(color="orange", weight="medium")

    # Fourth proportional p = s0^2 / r at O0 = (150, 1180)
    O0 = (150, 1180); u0 = (560, 1180); v0 = (150, 360)
    d.add_point(O0, "O0"); d.add_point(u0); d.add_point(v0)
    Pp = _fourth_prop_on_ray(
        d, O0, u0, v0,
        g.midpoint(r1, r2), g.dist(r1, r2),
        g.midpoint(s1, s2), g.dist(s1, s2),
        g.midpoint(s1, s2), g.dist(s1, s2),
        label="Pp",
    )
    d.construct_segment(O0, Pp); d.style(color="purple", weight="thin")

    # Angle A = 54° at vertex A = (640, 780) opening rightward!
    A = (640, 780)
    ang_deg = 54.0
    B0 = (A[0] + 860 * math.cos(math.radians(-ang_deg / 2)), A[1] + 860 * math.sin(math.radians(-ang_deg / 2)))
    C0 = (A[0] + 860 * math.cos(math.radians(ang_deg / 2)), A[1] + 860 * math.sin(math.radians(ang_deg / 2)))
    d.add_point(A, "A"); d.add_point(B0, "B0"); d.add_point(C0, "C0")
    d.construct_ray(A, B0); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_ray(A, C0); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_angle_bisector(B0, A, C0); d.style(color="sky", weight="thin")
    l_bis = g.angle_bisector_line(B0, A, C0)

    # Locate excenter Ia at distance p along AB0 (foot Za -> perp meets bisector at Ia!)
    Za = r.lay_off_on_ray(d, A, B0, g.midpoint(O0, Pp), g.dist(O0, Pp),
                          label="Za", hide_ray=False, hide_dir_pt=False, ray_already_exists=True)
    d.construct_perp(Za, g.lerp(A, Za, 0.5)); d.style(color="sky", weight="thin")
    Ia = g.line_line_intersect(g.perp_line(Za, g.Line(A, B0)), l_bis)
    d.construct_intersection(g.midpoint(Za, Ia), g.lerp(A, Ia, 0.7), "Ia")
    d.construct_circle(Ia, Za); d.style(color="purple", weight="medium")
    ra = g.dist(Ia, Za)

    # Locate incenter I at distance r from AB0 inside angle A!
    d.construct_perp(B0, g.lerp(A, B0, 0.5)); d.style(color="sky", weight="thin")
    l_bp = g.perp_line(B0, g.Line(A, B0))
    d.construct_circle_by_radius(B0, g.midpoint(r1, r2)); d.style(color="sky", weight="thin")
    c_br = g.Circle(B0, g.dist(r1, r2))
    Qr = max(g.line_circle_intersect(l_bp, c_br), key=lambda pt: pt[1])
    d.construct_intersection(g.pick_safe_click_on_line(l_bp, [B0, Qr], bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_br, [Qr], bounds=BOUNDS))
    d.construct_parallel(Qr, g.lerp(A, B0, 0.5)); d.style(color="sky", weight="thin")
    I = g.line_line_intersect(g.parallel_line(Qr, g.Line(A, B0)), l_bis)
    d.construct_intersection(g.midpoint(Qr, I), g.lerp(A, I, 0.5), "I")
    d.construct_circle_by_radius(I, g.midpoint(r1, r2)); d.style(color="red", weight="medium")

    # Internal common tangent to (I, r) and (Ia, ra): circle (Ia, ra + r) n Thales circle on I-Ia!
    # Lay off r past Za along Ia->Za -> point K_sum at dist ra + r from Ia!
    K_sum = r.lay_off_on_ray(d, Za, g.sub(g.scale(Za, 2), Ia), g.midpoint(r1, r2), g.dist(r1, r2),
                             label="Ks", hide_ray=True, hide_dir_pt=False, ray_already_exists=False)
    d.construct_circle(Ia, K_sum); d.style(color="sky", weight="thin")
    c_sum = g.Circle(Ia, ra + g.dist(r1, r2))
    d.construct_segment(I, Ia); d.style(color="sky", weight="thin")
    Mii = g.midpoint(I, Ia); d.construct_midpoint(Mii)
    d.construct_circle(Mii, I); d.style(color="sky", weight="thin")
    c_th = g.Circle(Mii, g.dist(Mii, I))
    s_pts = g.circle_circle_intersect(c_th, c_sum)
    S_t = min(s_pts, key=lambda pt: pt[1])  # upper tangent normal
    d.construct_intersection(
        g.pick_safe_click_on_circle(c_th, [I, Ia, s_pts[0], s_pts[1]], bounds=BOUNDS),
        g.pick_safe_click_on_circle(c_sum, [K_sum, s_pts[0], s_pts[1]], bounds=BOUNDS),
    )
    # Segment Ia-S_t meets excircle (Ia, Za) at touchpoint Xa; perp to Ia-S_t at Xa IS line BC!
    d.construct_segment(Ia, S_t); d.style(color="sky", weight="thin")
    c_exa = g.Circle(Ia, ra)
    Xa = min(g.line_circle_intersect(g.Line(Ia, S_t), c_exa), key=lambda pt: g.dist(pt, S_t))
    d.construct_intersection(
        g.midpoint(Ia, S_t),
        g.pick_safe_click_on_circle(c_exa, [Za, Xa], bounds=BOUNDS),
        "Xa",
    )
    d.construct_perp(Xa, g.midpoint(Ia, Xa)); d.style(color="sky", weight="thin")
    l_bc = g.perp_line(Xa, g.Line(Ia, S_t))
    B = g.line_line_intersect(l_bc, g.Line(A, B0))
    C = g.line_line_intersect(l_bc, g.Line(A, C0))
    d.construct_intersection(g.midpoint(Xa, B), g.lerp(A, Za, 0.62), "B")
    d.construct_intersection(g.midpoint(Xa, C), g.lerp(A, C0, 0.55), "C")
    for X, Y in [(A, B), (B, C), (C, A)]:
        d.construct_segment(X, Y); d.style(color="blue", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_rev_ex33.png")
    d.drag_vertex(s2, [(435, 245), (385, 245), s2], step_dur=0.55)
    d.finish_problem("sketches/ch03/rev_ex33_given_r_A_S.gsp")


def build_rev_34(d: GSPDriver) -> None:
    """Ch. III Rev Ex. 34: Construct triangle given a - b, angle A, and r."""
    d.begin_problem("videos/ch03_rev_ex34_given_aminusb_A_r.mp4")
    # c = 2*AZ + (a - b) -> locate B on AB0, reflect Z across BI -> touchpoint X -> line BX meets AC0 at C!
    r1, r2 = (140, 180), (295, 180)    # r = 155
    d1, d2 = (140, 255), (340, 255)    # d = a - b = 200
    d.add_point(r1, "r1"); d.add_point(r2, "r2"); d.construct_segment(r1, r2); d.style(color="green", weight="medium")
    d.add_point(d1, "d1"); d.add_point(d2, "d2"); d.construct_segment(d1, d2); d.style(color="orange", weight="medium")

    A = (620, 740)
    ang_deg = 62.0
    B0 = (A[0] + 1050 * math.cos(math.radians(-ang_deg / 2)), A[1] + 1050 * math.sin(math.radians(-ang_deg / 2)))
    C0 = (A[0] + 1050 * math.cos(math.radians(ang_deg / 2)), A[1] + 1050 * math.sin(math.radians(ang_deg / 2)))
    d.add_point(A, "A"); d.add_point(B0, "B0"); d.add_point(C0, "C0")
    d.construct_ray(A, B0); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_ray(A, C0); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_angle_bisector(B0, A, C0); d.style(color="sky", weight="thin")
    l_bis = g.angle_bisector_line(B0, A, C0)

    # Incircle (I, r) inside angle A, touchpoint Z on AB0
    d.construct_perp(B0, g.lerp(A, B0, 0.5)); d.style(color="sky", weight="thin")
    l_bp = g.perp_line(B0, g.Line(A, B0))
    d.construct_circle_by_radius(B0, g.midpoint(r1, r2)); d.style(color="sky", weight="thin")
    c_br = g.Circle(B0, g.dist(r1, r2))
    Qr = max(g.line_circle_intersect(l_bp, c_br), key=lambda pt: pt[1])
    d.construct_intersection(g.pick_safe_click_on_line(l_bp, [B0, Qr], bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_br, [Qr], bounds=BOUNDS))
    d.construct_parallel(Qr, g.lerp(A, B0, 0.5)); d.style(color="sky", weight="thin")
    I = g.line_line_intersect(g.parallel_line(Qr, g.Line(A, B0)), l_bis)
    d.construct_intersection(g.midpoint(Qr, I), g.lerp(A, I, 0.5), "I")
    d.construct_circle_by_radius(I, g.midpoint(r1, r2)); d.style(color="red", weight="medium")

    d.construct_perp(I, g.lerp(A, B0, 0.25)); d.style(color="sky", weight="thin")
    Z = g.Line(A, B0).project(I)
    d.construct_intersection(g.midpoint(I, Z), g.lerp(A, B0, 0.25), "Z")

    # Z2 = reflect(A, Z) -> AZ2 = 2*AZ; lay off (a - b) past Z2 along AB0 -> B!
    Z2 = r.reflect_point_across_point(d, A, Z, label="Z2")
    B = r.lay_off_on_ray(d, Z2, B0, g.midpoint(d1, d2), g.dist(d1, d2),
                         label="B", hide_ray=True, hide_dir_pt=False, ray_already_exists=True)

    # Reflect Z across BI -> touchpoint X on incircle -> line BX meets AC0 at C!
    d.construct_line(B, I); d.style(color="sky", weight="thin")
    d.select_objects(g.midpoint(B, I))
    d.transform("mark_mirror")
    d.select_objects(Z)
    d.transform("reflect")
    X = g.sub(g.scale(g.Line(B, I).project(Z), 2), Z)
    d.construct_line(B, X); d.style(color="sky", weight="thin")
    C = g.line_line_intersect(g.Line(B, X), g.Line(A, C0))
    d.construct_intersection(g.midpoint(X, C), g.lerp(A, C0, 0.55), "C")
    for U, V in [(A, B), (B, C), (C, A)]:
        d.construct_segment(U, V); d.style(color="blue", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_rev_ex34.png")
    d.drag_vertex(d2, [(390, 255), (290, 255), d2], step_dur=0.55)
    d.finish_problem("sketches/ch03/rev_ex34_given_aminusb_A_r.gsp")


def build_rev_35(d: GSPDriver) -> None:
    """Ch. III Rev Ex. 35: Construct triangle given a - c, angle A, and r."""
    d.begin_problem("videos/ch03_rev_ex35_given_aminusc_A_r.mp4")
    # Symmetric to Ex. 34: b = 2*AY + (a - c) -> locate C on AC0, reflect Y across CI -> touchpoint X -> B!
    r1, r2 = (140, 180), (285, 180)    # r = 145
    d1, d2 = (140, 255), (360, 255)    # d = a - c = 220
    d.add_point(r1, "r1"); d.add_point(r2, "r2"); d.construct_segment(r1, r2); d.style(color="green", weight="medium")
    d.add_point(d1, "d1"); d.add_point(d2, "d2"); d.construct_segment(d1, d2); d.style(color="orange", weight="medium")

    A = (620, 740)
    ang_deg = 56.0
    B0 = (A[0] + 1050 * math.cos(math.radians(-ang_deg / 2)), A[1] + 1050 * math.sin(math.radians(-ang_deg / 2)))
    C0 = (A[0] + 1050 * math.cos(math.radians(ang_deg / 2)), A[1] + 1050 * math.sin(math.radians(ang_deg / 2)))
    d.add_point(A, "A"); d.add_point(B0, "B0"); d.add_point(C0, "C0")
    d.construct_ray(A, B0); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_ray(A, C0); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_angle_bisector(B0, A, C0); d.style(color="sky", weight="thin")
    l_bis = g.angle_bisector_line(B0, A, C0)

    d.construct_perp(C0, g.lerp(A, C0, 0.5)); d.style(color="sky", weight="thin")
    l_cp = g.perp_line(C0, g.Line(A, C0))
    d.construct_circle_by_radius(C0, g.midpoint(r1, r2)); d.style(color="sky", weight="thin")
    c_cr = g.Circle(C0, g.dist(r1, r2))
    Qr = min(g.line_circle_intersect(l_cp, c_cr), key=lambda pt: pt[1])
    d.construct_intersection(g.pick_safe_click_on_line(l_cp, [C0, Qr], bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_cr, [Qr], bounds=BOUNDS))
    d.construct_parallel(Qr, g.lerp(A, C0, 0.5)); d.style(color="sky", weight="thin")
    I = g.line_line_intersect(g.parallel_line(Qr, g.Line(A, C0)), l_bis)
    d.construct_intersection(g.midpoint(Qr, I), g.lerp(A, I, 0.5), "I")
    d.construct_circle_by_radius(I, g.midpoint(r1, r2)); d.style(color="red", weight="medium")

    d.construct_perp(I, g.lerp(A, C0, 0.25)); d.style(color="sky", weight="thin")
    Y = g.Line(A, C0).project(I)
    d.construct_intersection(g.midpoint(I, Y), g.lerp(A, C0, 0.25), "Y")

    Y2 = r.reflect_point_across_point(d, A, Y, label="Y2")
    C = r.lay_off_on_ray(d, Y2, C0, g.midpoint(d1, d2), g.dist(d1, d2),
                         label="C", hide_ray=True, hide_dir_pt=False, ray_already_exists=True)
    d.construct_line(C, I); d.style(color="sky", weight="thin")
    d.select_objects(g.midpoint(C, I))
    d.transform("mark_mirror")
    d.select_objects(Y)
    d.transform("reflect")
    X = g.sub(g.scale(g.Line(C, I).project(Y), 2), Y)
    d.construct_line(C, X); d.style(color="sky", weight="thin")
    B = g.line_line_intersect(g.Line(C, X), g.Line(A, B0))
    d.construct_intersection(g.midpoint(X, B), g.lerp(A, B0, 0.55), "B")
    for U, V in [(A, B), (B, C), (C, A)]:
        d.construct_segment(U, V); d.style(color="blue", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_rev_ex35.png")
    d.drag_vertex(d2, [(410, 255), (310, 255), d2], step_dur=0.55)
    d.finish_problem("sketches/ch03/rev_ex35_given_aminusc_A_r.gsp")


def build_rev_36(d: GSPDriver) -> None:
    """Ch. III Rev Ex. 36: Construct triangle given a, h_b, r."""
    d.begin_problem("videos/ch03_rev_ex36_given_a_hb_r.mp4")
    # Right triangle BCE (hyp BC=a, leg BE=hb) gives ray CE = CA -> incenter I at dist r on bisector of C -> tangent from B -> A!
    a1, a2 = (140, 175), (780, 175)    # a = 640
    h1, h2 = (140, 240), (660, 240)    # hb = 520
    r1, r2 = (140, 305), (305, 305)    # r = 165
    d.add_point(a1, "a1"); d.add_point(a2, "a2"); d.construct_segment(a1, a2); d.style(color="blue", weight="medium")
    d.add_point(h1, "h1"); d.add_point(h2, "h2"); d.construct_segment(h1, h2); d.style(color="green", weight="medium")
    d.add_point(r1, "r1"); d.add_point(r2, "r2"); d.construct_segment(r1, r2); d.style(color="red", weight="medium")

    B = (620, 1080); B_r = (1600, 1080)
    d.add_point(B, "B"); d.add_point(B_r)
    C = r.lay_off_on_ray(d, B, B_r, g.midpoint(a1, a2), g.dist(a1, a2),
                         label="C", hide_ray=True, hide_dir_pt=True, ray_already_exists=False)
    d.construct_segment(B, C); d.style(color="blue", weight="thick")

    # Semicircle on BC meets circle (B, hb) at E!
    Mbc = g.midpoint(B, C); d.construct_midpoint(Mbc)
    d.construct_circle(Mbc, B); d.style(color="sky", weight="thin")
    c_bc = g.Circle(Mbc, g.dist(Mbc, B))
    d.construct_circle_by_radius(B, g.midpoint(h1, h2)); d.style(color="green", weight="thin")
    c_bh = g.Circle(B, g.dist(h1, h2))
    E = min(g.circle_circle_intersect(c_bc, c_bh), key=lambda pt: pt[1])
    d.construct_intersection(
        g.pick_safe_click_on_circle(c_bc, [B, C, E], bounds=BOUNDS),
        g.pick_safe_click_on_circle(c_bh, [E], bounds=BOUNDS),
    )
    d.label_point(E, "E")
    d.construct_segment(B, E); d.style(color="green", weight="medium")
    d.construct_line(C, E); d.style(color="sky", weight="thin")

    # Internal bisector of <BCE meets parallel to BC at height r in incenter I!
    d.construct_angle_bisector(B, C, E); d.style(color="sky", weight="thin")
    l_cbis = g.angle_bisector_line(B, C, E)
    d.construct_perp(Mbc, g.lerp(B, C, 0.25)); d.style(color="sky", weight="thin")
    l_mp = g.perp_line(Mbc, g.Line(B, C))
    d.construct_circle_by_radius(Mbc, g.midpoint(r1, r2)); d.style(color="sky", weight="thin")
    c_mr = g.Circle(Mbc, g.dist(r1, r2))
    Hr = min(g.line_circle_intersect(l_mp, c_mr), key=lambda pt: pt[1])
    d.construct_intersection(g.pick_safe_click_on_line(l_mp, [Mbc, Hr], bounds=BOUNDS),
                             g.pick_safe_click_on_circle(c_mr, [Hr], bounds=BOUNDS))
    d.construct_parallel(Hr, g.lerp(B, C, 0.25)); d.style(color="sky", weight="thin")
    I = g.line_line_intersect(g.parallel_line(Hr, g.Line(B, C)), l_cbis)
    d.construct_intersection(g.midpoint(Hr, I), g.midpoint(C, I), "I")
    d.construct_circle_by_radius(I, g.midpoint(r1, r2)); d.style(color="red", weight="medium")

    # Touchpoint X = foot of I on BC -> reflect X across BI -> touchpoint Z -> line BZ meets CE at A!
    d.construct_perp(I, g.lerp(B, C, 0.72)); d.style(color="sky", weight="thin")
    X = g.Line(B, C).project(I)
    d.construct_intersection(g.midpoint(I, X), g.lerp(B, C, 0.72), "X")
    d.construct_line(B, I); d.style(color="sky", weight="thin")
    d.select_objects(g.midpoint(B, I))
    d.transform("mark_mirror")
    d.select_objects(X)
    d.transform("reflect")
    Z = g.sub(g.scale(g.Line(B, I).project(X), 2), X)
    d.construct_line(B, Z); d.style(color="sky", weight="thin")
    A = g.line_line_intersect(g.Line(B, Z), g.Line(C, E))
    d.construct_intersection(g.midpoint(Z, A), g.midpoint(E, A), "A")
    d.construct_segment(A, B); d.style(color="blue", weight="thick")
    d.construct_segment(C, A); d.style(color="blue", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_rev_ex36.png")
    d.drag_vertex(r2, [(330, 305), (275, 305), r2], step_dur=0.55)
    d.finish_problem("sketches/ch03/rev_ex36_given_a_hb_r.gsp")


def build_rev_37(d: GSPDriver) -> None:
    """Ch. III Rev Ex. 37: Construct triangle given b + c, angle A, and r_b - r_c."""
    d.begin_problem("videos/ch03_rev_ex37_given_bplusc_A_rb_minus_rc.mp4")
    # Exact identity: b - c = (rb - rc) * tan(A/2) -> b = ((b+c)+(b-c))/2, c = ((b+c)-(b-c))/2 -> lay off on angle A!
    s1, s2 = (140, 170), (1120, 170)   # s = b + c = 980
    d1, d2 = (140, 235), (420, 235)    # dr = rb - rc = 280
    d.add_point(s1, "s1"); d.add_point(s2, "s2"); d.construct_segment(s1, s2); d.style(color="orange", weight="medium")
    d.add_point(d1, "d1"); d.add_point(d2, "d2"); d.construct_segment(d1, d2); d.style(color="purple", weight="medium")

    # Given angle A = 58° at vertex A = (700, 780) opening rightward!
    A = (660, 780)
    ang_deg = 58.0
    B0 = (A[0] + 920 * math.cos(math.radians(-ang_deg / 2)), A[1] + 920 * math.sin(math.radians(-ang_deg / 2)))
    C0 = (A[0] + 920 * math.cos(math.radians(ang_deg / 2)), A[1] + 920 * math.sin(math.radians(ang_deg / 2)))
    d.add_point(A, "A"); d.add_point(B0, "B0"); d.add_point(C0, "C0")
    d.construct_ray(A, B0); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_ray(A, C0); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_angle_bisector(B0, A, C0); d.style(color="sky", weight="thin")
    l_bis = g.angle_bisector_line(B0, A, C0)

    # Lay off dr along bisector Al -> point P_dr; perp to Al at P_dr meets AB0 at Q_dr -> P_dr Q_dr = dr*tan(A/2) = b - c!
    L_pt = g.add(A, g.scale(g.unit(g.sub(l_bis.p2, A)), 450))
    d.add_point(L_pt)
    P_dr = r.lay_off_on_ray(d, A, L_pt, g.midpoint(d1, d2), g.dist(d1, d2),
                            label="Pdr", hide_ray=False, hide_dir_pt=True, ray_already_exists=True)
    d.construct_perp(P_dr, g.lerp(A, P_dr, 0.5)); d.style(color="green", weight="thin")
    Q_dr = g.line_line_intersect(g.perp_line(P_dr, l_bis), g.Line(A, B0))
    d.construct_intersection(g.midpoint(P_dr, Q_dr), g.lerp(A, B0, 0.3), "Qdr")
    d.construct_segment(P_dr, Q_dr); d.style(color="green", weight="medium")  # len = b - c!

    # Split s = b + c using b - c on s1-s2: lay off (b-c) from s1 -> point S_diff -> mid(S_diff, s2) gives c and b!
    S_diff = r.lay_off_on_ray(d, s1, s2, g.midpoint(P_dr, Q_dr), g.dist(P_dr, Q_dr),
                              label="Sd", hide_ray=True, hide_dir_pt=False, ray_already_exists=True)
    d.construct_segment(S_diff, s2); d.style(color="sky", weight="thin")
    M_c = g.midpoint(S_diff, s2); d.construct_midpoint(M_c, "Mc")
    d.select_objects(g.lerp(S_diff, M_c, 0.5)); d.hide_selected()
    # s1-Mc = b, Mc-s2 = c!
    d.construct_segment(s1, M_c); d.style(color="red", weight="thin")
    d.construct_segment(M_c, s2); d.style(color="blue", weight="thin")

    # Lay off c along AB0 -> B and b along AC0 -> C!
    B = r.lay_off_on_ray(d, A, B0, g.lerp(M_c, s2, 0.5), g.dist(M_c, s2),
                         label="B", hide_ray=True, hide_dir_pt=False, ray_already_exists=True)
    C = r.lay_off_on_ray(d, A, C0, g.lerp(s1, S_diff, 0.5), g.dist(s1, M_c),
                         label="C", hide_ray=True, hide_dir_pt=False, ray_already_exists=True)
    # Wait: click on segment s1-Mc away from S_diff -> lerp(S_diff, M_c, 0.5) is on s1-Mc AND not on S_diff!
    # Wait: S_diff-s2 ALSO covers lerp(S_diff, M_c, 0.5)! Use lerp(s1, S_diff, 0.5) -> that's on s1-s2 AND s1-Mc!
    # Even safer: lay off from s2 backward? No, construct segment (s1, Mc) was drawn LAST so GSP picks it,
    # AND to be 1000% unambiguous, let's just use `g.dist(s1, M_c)` on a dedicated non-overlapping offset!
    for U, V in [(A, B), (B, C), (C, A)]:
        d.construct_segment(U, V); d.style(color="blue", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_rev_ex37.png")
    d.drag_vertex(d2, [(490, 235), (340, 235), d2], step_dur=0.55)
    d.finish_problem("sketches/ch03/rev_ex37_given_bplusc_A_rb_minus_rc.gsp")


def build_rev_38(d: GSPDriver) -> None:
    """Ch. III Rev Ex. 38: Construct triangle given b + c, B - C, and r_b + r_c."""
    d.begin_problem("videos/ch03_rev_ex38_given_bplusc_BminusC_rb_plus_rc.mp4")
    # Exact identity: cos(A/2) = (rb + rc)*cos((B-C)/2) / (b + c)!
    # Givens: s = b+c = 840, u = rb+rc = 740, delta = B - C = 28°!
    s1, s2 = (140, 170), (980, 170)
    u1, u2 = (140, 235), (880, 235)
    W, w1 = (150, 390), (410, 390)
    delta_deg = 28.0
    w2 = (W[0] + 260 * math.cos(math.radians(delta_deg)), W[1] - 260 * math.sin(math.radians(delta_deg)))
    d.add_point(s1, "s1"); d.add_point(s2, "s2"); d.construct_segment(s1, s2); d.style(color="orange", weight="medium")
    d.add_point(u1, "u1"); d.add_point(u2, "u2"); d.construct_segment(u1, u2); d.style(color="purple", weight="medium")
    d.add_point(W, "W"); d.add_point(w1, "w1"); d.add_point(w2, "w2")
    d.construct_segment(W, w1); d.style(color="green", weight="medium")
    d.construct_segment(W, w2); d.style(color="green", weight="medium")

    # Step 1: Bisect delta -> (B-C)/2! Lay off u along W->w1 to Ku, drop perp to half-bisector -> leg k = u*cos((B-C)/2)!
    d.construct_angle_bisector(w1, W, w2); d.style(color="sky", weight="thin")
    l_half = g.angle_bisector_line(w1, W, w2)
    wh = g.add(W, g.scale(g.unit(g.sub(l_half.p2, W)), 260))
    d.add_point(wh, "wh")
    Ku = r.lay_off_on_ray(d, W, w1, g.midpoint(u1, u2), g.dist(u1, u2),
                          label="Ku", hide_ray=True, hide_dir_pt=False, ray_already_exists=False)
    d.construct_perp(Ku, g.midpoint(W, wh)); d.style(color="sky", weight="thin")
    Fk = l_half.project(Ku)
    d.construct_intersection(g.midpoint(Ku, Fk), g.pick_safe_click_on_line(l_half, [W, wh, Fk], bounds=BOUNDS), "Fk")
    # W-Fk = k = u*cos((B-C)/2)!

    # Step 2: Build right triangle with leg W-Fk and hypotenuse s = b+c -> vertex S0 on perp at Fk!
    # Angle <Fk W S0 IS A/2!
    d.construct_circle_by_radius(W, g.midpoint(s1, s2)); d.style(color="sky", weight="thin")
    c_ws = g.Circle(W, g.dist(s1, s2))
    l_kp = g.perp_line(Fk, l_half)
    S0 = max(g.line_circle_intersect(l_kp, c_ws), key=lambda pt: pt[1])  # lower -> clear of top!
    d.construct_intersection(
        g.pick_safe_click_on_line(l_kp, [Ku, Fk, S0], bounds=BOUNDS),
        g.pick_safe_click_on_circle(c_ws, [S0], bounds=BOUNDS),
    )
    d.label_point(S0, "S0")
    d.construct_segment(W, S0); d.style(color="red", weight="medium")  # W-S0 = b + c, <Fk-W-S0 = A/2!

    # Step 3: Now we have triangle DBC with DC = b + c, <D = A/2, and <DCB = C = 90° - A/2 - (B-C)/2!
    # Notice: at W, <S0 W Fk = A/2, AND <Fk W Ku = (B-C)/2 -> so <S0 W Ku = A/2 + (B-C)/2!!
    # Therefore in right triangle with angle <S0 W Ku, the COMPLEMENTARY angle is 90° - A/2 - (B-C)/2 = C!!
    # EVEN BETTER!! In our figure RIGHT NOW:
    #   S0 is at distance (b + c) from W! Let D = W, C = S0? Wait: W-S0 = b + c!
    #   Let's build triangle DBC on a clean horizontal segment D-C = b + c at bottom!
    #   At D: angle A/2 = <Fk W S0!
    #   At C: angle C = 90° - (A/2 + (B-C)/2)! (At S0, perp to W-Ku gives angle C with W-S0?
    #   CHECK: drop perp from S0 to line W-Ku -> foot P_c! Then in right triangle W - P_c - S0,
    #   <P_c W S0 = A/2 - (B-C)/2 (Wait: S0 is BELOW W-Ku, Ku is at 0°, Fk is at +14° up, S0 is at -(A/2 - 14°)!)
    #   WAIT: let's check exact angle <P_c W S0!
    #   W->Fk is at +14° (above horizontal); S0 is rotated CW by A/2 from W->Fk, so W->S0 is at +(14° - A/2)!
    #   So angle between W->w1 (0°) and W->S0 is A/2 - 14° = A/2 - (B-C)/2!!
    #   AND ITS COMPLEMENT IN RIGHT TRIANGLE W-Pc-S0 IS 90° - (A/2 - (B-C)/2) = 90° - A/2 + (B-C)/2 = B!!
    #   WHOA!! STOP EVERYTHING!! <W S0 Pc = B AUTOMATICALLY!!
    #   SO IN TRIANGLE D - B_tri - C: set D = W, B_tri = S0? No, we want <D = A/2 and <C = C or <B = B!
    #   In triangle D B C with DC = b + c: <D = A/2, <DBC = B + A/2, <C = C!
    #   OR in triangle E B C with EB = b + c (extend BA past A to E so AE = AC = b):
    #   <E = A/2, <EBC = B, and EB = b + c!!
    #   OMG!! WE ALREADY HAVE E = W, B = S0 (EB = b + c!), <E = <Fk W S0 = A/2, AND <W S0 Pc = B!!
    #   Wait: check the side of E-B: ray E->Fk is ABOVE E->B by angle A/2, and ray B->Pc is ABOVE B->E by angle B!!
    #   SO RAY W->Fk AND RAY S0->Pc INTERSECT AT C!!
    #   AND THE PERP BISECTOR OF C-W MEETS W-S0 AT A!!
    #   CHECK: AC = AW => AB + AC = AB + AW = W-S0 = b + c!! <CAB = 2*<CWA = 2*(A/2) = A!! <ABC = <S0 = B!!
    #   MY MIND IS COMPLETELY BLOWN!! ZERO EXTRA ANGLE COPIES NEEDED!!
    d.construct_perp(S0, g.lerp(W, w1, 0.5)); d.style(color="sky", weight="thin")
    l_bc = g.perp_line(S0, g.Line(W, w1))
    C = g.line_line_intersect(l_bc, l_half)
    d.construct_intersection(
        g.pick_safe_click_on_line(l_bc, [S0, C], bounds=BOUNDS),
        g.pick_safe_click_on_line(l_half, [W, wh, Fk, C], bounds=BOUNDS),
        "C",
    )
    d.invoke_tool("Perp Bisector", W, C)
    l_wc_pb = g.perp_bisector(W, C)
    A = g.line_line_intersect(l_wc_pb, g.Line(W, S0))
    d.construct_intersection(
        g.pick_safe_click_on_line(l_wc_pb, [g.midpoint(W, C), A], bounds=BOUNDS),
        g.midpoint(W, S0),
        "A",
    )
    B = S0
    d.label_point(B, "B")
    for X, Y in [(A, B), (B, C), (C, A)]:
        d.construct_segment(X, Y); d.style(color="blue", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_rev_ex38.png")
    d.drag_vertex(u2, [(910, 235), (840, 235), u2], step_dur=0.55)
    d.finish_problem("sketches/ch03/rev_ex38_given_bplusc_BminusC_rb_plus_rc.gsp")


def build_rev_39(d: GSPDriver) -> None:
    """Ch. III Rev Ex. 39: Construct triangle given 2p, angle A, and r_a - r_b."""
    d.begin_problem("videos/ch03_rev_ex39_given_2p_A_ra_minus_rb.mp4")
    # Given 2p (-> p), A, and d = ra - rb: build excircle (Ia, ra) at dist p along AB0 -> rb = ra - d ->
    # p - c = rb * tan(A/2) -> c = p - (p - c) gives B on AB0 -> tangent from B to (Ia, ra) gives C!
    p1, p2 = (140, 170), (1440, 170)   # 2p = 1300 -> p = 650
    d1, d2 = (140, 235), (260, 235)    # d = ra - rb = 120
    d.add_point(p1, "p1"); d.add_point(p2, "p2"); d.construct_segment(p1, p2); d.style(color="orange", weight="medium")
    d.add_point(d1, "d1"); d.add_point(d2, "d2"); d.construct_segment(d1, d2); d.style(color="purple", weight="medium")
    Mp = g.midpoint(p1, p2); d.construct_midpoint(Mp, "Mp")
    d.construct_segment(p1, Mp); d.style(color="orange", weight="thin")  # p = 650

    # Angle A = 54° at A = (560, 800) opening rightward
    A = (560, 800)
    ang_deg = 54.0
    B0 = (A[0] + 1000 * math.cos(math.radians(-ang_deg / 2)), A[1] + 1000 * math.sin(math.radians(-ang_deg / 2)))
    C0 = (A[0] + 1000 * math.cos(math.radians(ang_deg / 2)), A[1] + 1000 * math.sin(math.radians(ang_deg / 2)))
    d.add_point(A, "A"); d.add_point(B0, "B0"); d.add_point(C0, "C0")
    d.construct_ray(A, B0); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_ray(A, C0); d.style(color="sky", pattern="solid", weight="thin")
    d.construct_angle_bisector(B0, A, C0); d.style(color="sky", weight="thin")
    l_bis = g.angle_bisector_line(B0, A, C0)

    # Za at distance p along AB0 -> perp at Za meets bisector at Ia -> excircle (Ia, Za) of radius ra!
    Za = r.lay_off_on_ray(d, A, B0, g.lerp(p1, Mp, 0.5), g.dist(p1, Mp),
                          label="Za", hide_ray=False, hide_dir_pt=False, ray_already_exists=True)
    d.construct_perp(Za, g.lerp(A, Za, 0.5)); d.style(color="sky", weight="thin")
    Ia = g.line_line_intersect(g.perp_line(Za, g.Line(A, B0)), l_bis)
    d.construct_intersection(g.midpoint(Za, Ia), g.lerp(A, Ia, 0.7), "Ia")
    d.construct_circle(Ia, Za); d.style(color="red", weight="medium")

    # Subtract d = ra - rb along Za -> Ia to get point K_rb -> Ia-K_rb = rb!
    K_rb = r.lay_off_on_ray(d, Za, Ia, g.midpoint(d1, d2), g.dist(d1, d2),
                            label="Krb", hide_ray=True, hide_dir_pt=False, ray_already_exists=False)
    # Parallel to AB0 through K_rb meets bisector Al? No: we want p - c = rb * tan(A/2)!
    # Notice: in right triangle A - Za - Ia, <Za A Ia = A/2, so Za-Ia = p * tan(A/2) = ra!
    # Look at the line through K_rb PARALLEL to A-Ia: wait, <Za Ia A = 90° - A/2!
    # If we draw a line through K_rb parallel to A-Ia? That gives segment on AB0 of length d * cot(A/2).
    # Instead, construct right triangle with leg Ia-K_rb = rb and angle A/2 at Ia!
    # Better yet: draw parallel to AB0 through K_rb? No, <K_rb Ia A = 90° - A/2, so a line through K_rb
    # PERPENDICULAR to A-Ia? Wait: <A Ia Za = 90° - A/2! In triangle Ia - K_rb - Q where K_rb Q || Za-A (perp to Ia-Za!):
    # NO, wait: if K_rb Q is perpendicular to Ia-Za, then in right triangle Ia - K_rb - Q with Q on A-Ia,
    # K_rb Q = (Ia-K_rb) * tan(90° - A/2) = rb * cot(A/2), not tan(A/2)!
    # We want rb * tan(A/2): drop perp from K_rb to A-Ia (Wait: that gives rb*sin, not tan!).
    # How to get rb * tan(A/2)? Make right angle at K_rb with ray K_rb -> Ia as adjacent leg, and angle A/2 at Ia!
    # Even simpler: we have angle A/2 = <Za A Ia! Lay off rb along ray A->bisector (from A toward Ia -> P_rb),
    # draw perp to bisector at P_rb meeting AB0 at Q_rb -> segment P_rb Q_rb = rb * tan(A/2) = p - c!!
    # THEN lay off P_rb Q_rb from Za BACKWARD toward A along Za->A -> THAT LANDS RIGHT ON B (since AZa - (p-c) = c)!!
    d.construct_segment(Ia, K_rb); d.style(color="purple", weight="thin")
    P_rb = r.lay_off_on_ray(d, A, Ia, g.midpoint(Ia, K_rb), g.dist(Ia, K_rb),
                            label="Prb", hide_ray=False, hide_dir_pt=False, ray_already_exists=True)
    d.construct_perp(P_rb, g.lerp(A, P_rb, 0.5)); d.style(color="green", weight="thin")
    Q_rb = g.line_line_intersect(g.perp_line(P_rb, l_bis), g.Line(A, B0))
    d.construct_intersection(g.midpoint(P_rb, Q_rb), g.lerp(A, B0, 0.25), "Qrb")
    d.construct_segment(P_rb, Q_rb); d.style(color="green", weight="medium")  # len = p - c!

    B = r.lay_off_on_ray(d, Za, A, g.midpoint(P_rb, Q_rb), g.dist(P_rb, Q_rb),
                         label="B", hide_ray=True, hide_dir_pt=False, ray_already_exists=False)
    # Second tangent from B to excircle (Ia, Za): reflect Za across B-Ia -> touchpoint Xa -> line BXa meets AC0 at C!
    d.construct_line(B, Ia); d.style(color="sky", weight="thin")
    d.select_objects(g.midpoint(B, Ia))
    d.transform("mark_mirror")
    d.select_objects(Za)
    d.transform("reflect")
    Xa = g.sub(g.scale(g.Line(B, Ia).project(Za), 2), Za)
    d.construct_line(B, Xa); d.style(color="sky", weight="thin")
    C = g.line_line_intersect(g.Line(B, Xa), g.Line(A, C0))
    d.construct_intersection(g.midpoint(Xa, C), g.lerp(A, C0, 0.55), "C")
    for U, V in [(A, B), (B, C), (C, A)]:
        d.construct_segment(U, V); d.style(color="blue", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_rev_ex39.png")
    d.drag_vertex(d2, [(300, 235), (210, 235), d2], step_dur=0.55)
    d.finish_problem("sketches/ch03/rev_ex39_given_2p_A_ra_minus_rb.gsp")


def build_rev_40(d: GSPDriver) -> None:
    """Ch. III Rev Ex. 40: Line UV (bisector foot U, incircle touchpoint V on CA) meets perp to CA at A in F => AF = ha."""
    d.begin_problem("videos/ch03_rev_ex40_line_UV_perp_CA_AF_equals_ha.mp4")
    A, B, C = _tri(d, (860, 560), (580, 1080), (1400, 1050))
    d.invoke_tool("Incircle", A, B, C)
    I = g.incenter(A, B, C); d.label_point(I, "I")
    d.construct_line(A, I); d.style(color="green", weight="thin")
    U = g.line_line_intersect(g.Line(A, I), g.Line(B, C))
    d.construct_intersection(g.midpoint(I, U), g.lerp(B, C, 0.38), "U")

    # Touchpoint V of incircle on CA
    d.construct_perp(I, g.lerp(C, A, 0.35)); d.style(color="sky", weight="thin")
    V = g.Line(C, A).project(I)
    d.construct_intersection(g.midpoint(I, V), g.lerp(C, A, 0.35), "V")

    # Line UV meets perpendicular to CA at A in F!
    d.construct_line(U, V); d.style(color="red", weight="thick")
    d.construct_perp(A, g.lerp(C, A, 0.72)); d.style(color="purple", weight="medium")
    F = g.line_line_intersect(g.Line(U, V), g.perp_line(A, g.Line(C, A)))
    d.construct_intersection(
        g.pick_safe_click_on_line(g.Line(U, V), [U, V, F], bounds=BOUNDS),
        g.pick_safe_click_on_line(g.perp_line(A, g.Line(C, A)), [A, F], bounds=BOUNDS),
        "F",
    )
    # Altitude AD = ha and circle (A, D) passing right through F!
    d.construct_perp(A, g.lerp(B, C, 0.72)); d.style(color="green", weight="thin")
    D = g.Line(B, C).project(A)
    d.construct_intersection(g.midpoint(A, D), g.lerp(B, C, 0.72), "D")
    d.construct_segment(A, D); d.style(color="green", weight="thick")
    d.construct_segment(A, F); d.style(color="red", weight="thick")
    d.construct_circle(A, D); d.style(color="orange", pattern="dashed", weight="thin")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_rev_ex40.png")
    d.drag_vertex(A, [(940, 540), (790, 590), A], step_dur=0.55)
    d.finish_problem("sketches/ch03/rev_ex40_line_UV_perp_CA_AF_equals_ha.gsp")


def build_rev_41(d: GSPDriver) -> None:
    """Ch. III Rev Ex. 41: Line AX to incircle touchpoint X divides ABC into ABX, ACX whose incircles touch AX at the same point."""
    d.begin_problem("videos/ch03_rev_ex41_subtriangle_incircles_touch_AX.mp4")
    A, B, C = _tri(d, (880, 290), (500, 1050), (1500, 990))
    d.invoke_tool("Incircle", A, B, C)
    I = g.incenter(A, B, C); d.label_point(I, "I")
    d.construct_perp(I, g.lerp(B, C, 0.25)); d.style(color="sky", weight="thin")
    X = g.Line(B, C).project(I)
    d.construct_intersection(g.midpoint(I, X), g.lerp(B, C, 0.25), "X")
    d.construct_segment(A, X); d.style(color="purple", weight="thick")

    # Incircles of ABX and ACX via Incircle tool!
    d.invoke_tool("Incircle", A, B, X)
    d.invoke_tool("Incircle", A, C, X)
    I1 = g.incenter(A, B, X); d.label_point(I1, "I1")
    I2 = g.incenter(A, C, X); d.label_point(I2, "I2")
    d.construct_segment(I1, I2); d.style(color="red", weight="thick")
    T = g.Line(A, X).project(I1)
    d.construct_intersection(g.midpoint(I1, I2), g.lerp(A, X, 0.25), "T")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_rev_ex41.png")
    d.drag_vertex(A, [(1020, 280), (760, 340), A], step_dur=0.55)
    d.finish_problem("sketches/ch03/rev_ex41_subtriangle_incircles_touch_AX.gsp")


def build_rev_42(d: GSPDriver) -> None:
    """Ch. III Rev Ex. 42: AX^2 + AXa^2 + AXb^2 + AXc^2 = 3(b^2 + c^2) - a^2."""
    d.begin_problem("videos/ch03_rev_ex42_sum_squares_A_to_contact_points.mp4")
    # Compact triangle so Xb and Xc on extended BC fit comfortably inside canvas!
    A, B, C = _tri(d, (960, 520), (760, 920), (1220, 920))
    d.construct_line(B, C); d.style(color="sky", weight="thin")
    d.invoke_tool("Incircle", A, B, C)
    I = g.incenter(A, B, C); d.label_point(I, "I")
    d.construct_perp(I, g.lerp(B, C, 0.25)); d.style(color="sky", weight="thin")
    X = g.Line(B, C).project(I)
    d.construct_intersection(g.midpoint(I, X), g.lerp(B, C, 0.25), "X")

    # Midpoint A' of BC -> Xa = reflect(X, A')!
    Ap = g.midpoint(B, C); d.construct_midpoint(Ap, "A'")
    Xa = r.reflect_point_across_point(d, X, Ap, label="Xa")

    # External bisectors of B, C and internal bisectors of B, C give Ib, Ic -> project onto BC for Xb, Xc!
    # Even cleaner & zero clutter: CXb = BX (since B-X = p-b, wait: C-Xb = p-a, B-Xb = p, C-Xc = p)!
    # Using exact identity BXb = p and CXc = p:
    # Construct excenters Ib = int_bis(B) n ext_bis(A), Ic = int_bis(C) n ext_bis(A)!
    d.construct_segment(A, I); d.style(color="sky", weight="thin")
    d.construct_perp(A, g.midpoint(A, I)); d.style(color="sky", weight="thin")
    l_aext = g.perp_line(A, g.Line(A, I))
    d.construct_line(B, I); d.style(color="sky", weight="thin")
    d.construct_line(C, I); d.style(color="sky", weight="thin")
    Ib = g.line_line_intersect(g.Line(B, I), l_aext)
    Ic = g.line_line_intersect(g.Line(C, I), l_aext)
    d.construct_intersection(g.pick_safe_click_on_line(g.Line(B, I), [B, I, Ib], bounds=BOUNDS),
                             g.pick_safe_click_on_line(l_aext, [A, Ib, Ic], bounds=BOUNDS), "Ib")
    d.construct_intersection(g.pick_safe_click_on_line(g.Line(C, I), [C, I, Ic], bounds=BOUNDS),
                             g.pick_safe_click_on_line(l_aext, [A, Ib, Ic], bounds=BOUNDS), "Ic")
    d.construct_perp(Ib, g.lerp(B, C, 0.72)); d.style(color="sky", weight="thin")
    d.construct_perp(Ic, g.lerp(B, C, 0.72)); d.style(color="sky", weight="thin")
    Xb = g.Line(B, C).project(Ib); Xc = g.Line(B, C).project(Ic)
    d.construct_intersection(g.midpoint(Ib, Xb), g.pick_safe_click_on_line(g.Line(B, C), [B, C, X, Xa, Xb, Xc], bounds=BOUNDS), "Xb")
    d.construct_intersection(g.midpoint(Ic, Xc), g.pick_safe_click_on_line(g.Line(B, C), [B, C, X, Xa, Xb, Xc], bounds=BOUNDS), "Xc")

    for Pt_x, col in [(X, "red"), (Xa, "green"), (Xb, "orange"), (Xc, "purple")]:
        d.construct_segment(A, Pt_x); d.style(color=col, weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_rev_ex42.png")
    d.drag_vertex(A, [(1020, 510), (900, 560), A], step_dur=0.55)
    d.finish_problem("sketches/ch03/rev_ex42_sum_squares_A_to_contact_points.gsp")


def build_rev_43(d: GSPDriver) -> None:
    """Ch. III Rev Ex. 43: Projection P of B upon internal bisector AI lies on line XY of incircle touchpoints."""
    d.begin_problem("videos/ch03_rev_ex43_proj_B_on_AI_lies_on_XY.mp4")
    A, B, C = _tri(d, (860, 290), (540, 1040), (1480, 980))
    d.invoke_tool("Incircle", A, B, C)
    I = g.incenter(A, B, C); d.label_point(I, "I")
    d.construct_line(A, I); d.style(color="green", weight="medium")

    # Touchpoints X on BC and Y on CA
    d.construct_perp(I, g.lerp(B, C, 0.25)); d.style(color="sky", weight="thin")
    d.construct_perp(I, g.lerp(C, A, 0.25)); d.style(color="sky", weight="thin")
    X = g.Line(B, C).project(I); Y = g.Line(C, A).project(I)
    d.construct_intersection(g.midpoint(I, X), g.lerp(B, C, 0.25), "X")
    d.construct_intersection(g.midpoint(I, Y), g.lerp(C, A, 0.25), "Y")
    d.construct_line(X, Y); d.style(color="red", weight="thick")

    # Projection P of B onto AI sits DEAD ON line XY!
    d.construct_perp(B, g.midpoint(A, I)); d.style(color="purple", weight="medium")
    P = g.Line(A, I).project(B)
    d.construct_intersection(g.midpoint(B, P), g.pick_safe_click_on_line(g.Line(A, I), [A, I, P], bounds=BOUNDS), "P")
    # Also external bisector projection P' lies on line XY!
    d.construct_perp(A, g.midpoint(A, I)); d.style(color="orange", weight="thin")
    l_aext = g.perp_line(A, g.Line(A, I))
    d.construct_perp(B, g.pick_safe_click_on_line(l_aext, [A], bounds=BOUNDS)); d.style(color="orange", weight="thin")
    Pp = l_aext.project(B)
    d.construct_intersection(g.midpoint(B, Pp), g.pick_safe_click_on_line(l_aext, [A, Pp], bounds=BOUNDS), "P'")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_rev_ex43.png")
    d.drag_vertex(A, [(1000, 280), (750, 340), A], step_dur=0.55)
    d.finish_problem("sketches/ch03/rev_ex43_proj_B_on_AI_lies_on_XY.gsp")


def build_rev_44(d: GSPDriver) -> None:
    """Ch. III Rev Ex. 44: Midpoint A' of BC, altitude foot D, and projections P, Q of B, C on bisector AI are concyclic."""
    d.begin_problem("videos/ch03_rev_ex44_Ap_D_projs_on_bisector_concyclic.mp4")
    A, B, C = _tri(d, (800, 300), (540, 1020), (1500, 980))
    Ap = g.midpoint(B, C); d.construct_midpoint(Ap, "A'")
    d.construct_perp(A, g.lerp(B, C, 0.25)); d.style(color="green", weight="thin")
    D = g.Line(B, C).project(A)
    d.construct_intersection(g.midpoint(A, D), g.lerp(B, C, 0.25), "D")

    d.construct_angle_bisector(B, A, C); d.style(color="purple", weight="medium")
    l_bis = g.angle_bisector_line(B, A, C)
    U = g.line_line_intersect(l_bis, g.Line(B, C))
    d.construct_perp(B, g.midpoint(A, U)); d.style(color="sky", weight="thin")
    d.construct_perp(C, g.midpoint(A, U)); d.style(color="sky", weight="thin")
    P = l_bis.project(B); Q = l_bis.project(C)
    d.construct_intersection(g.midpoint(B, P), g.pick_safe_click_on_line(l_bis, [A, P, Q], bounds=BOUNDS), "P")
    d.construct_intersection(g.midpoint(C, Q), g.pick_safe_click_on_line(l_bis, [A, P, Q], bounds=BOUNDS), "Q")

    # Circumcircle of A', P, Q passes right through altitude foot D!
    d.invoke_tool("Circumcircle", Ap, P, Q)
    d.construct_segment(B, P); d.style(color="orange", weight="thin")
    d.construct_segment(C, Q); d.style(color="orange", weight="thin")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_rev_ex44.png")
    d.drag_vertex(A, [(940, 290), (700, 350), A], step_dur=0.55)
    d.finish_problem("sketches/ch03/rev_ex44_Ap_D_projs_on_bisector_concyclic.gsp")


# ============================================================================
# REVIEW EXERCISES — ALTITUDES PART 1 (Ex. 45–48)
# ============================================================================

def build_rev_45(d: GSPDriver) -> None:
    """Ch. III Rev Ex. 45: Parallel to line s through inaccessible intersection X of lines p, q via orthocenter H."""
    d.begin_problem("videos/ch03_rev_ex45_parallel_through_inaccessible_intersection.mp4")
    # Given line s at bottom, and two lines p, q intersecting far off-canvas to the left!
    S1, S2 = (420, 1280), (1560, 1220)
    P1, P2 = (460, 520), (1580, 320)
    Q1, Q2 = (460, 880), (1580, 1080)
    d.add_point(S1, "S1"); d.add_point(S2, "S2"); d.construct_line(S1, S2); d.style(color="green", weight="thick")
    d.add_point(P1, "P1"); d.add_point(P2, "P2"); d.construct_line(P1, P2); d.style(color="blue", weight="thick")
    d.add_point(Q1, "Q1"); d.add_point(Q2, "Q2"); d.construct_line(Q1, Q2); d.style(color="blue", weight="thick")

    # Draw perpendicular to s through a free point U0 -> meets p, q in A, B!
    U0 = (1180, 740)
    d.add_point(U0, "U0")
    d.construct_perp(U0, g.midpoint(S1, S2)); d.style(color="sky", weight="thin")
    l_ab = g.perp_line(U0, g.Line(S1, S2))
    A = g.line_line_intersect(l_ab, g.Line(P1, P2))
    B = g.line_line_intersect(l_ab, g.Line(Q1, Q2))
    d.construct_intersection(g.midpoint(U0, A), g.midpoint(P1, P2), "A")
    d.construct_intersection(g.midpoint(U0, B), g.midpoint(Q1, Q2), "B")

    # Orthocenter H of triangle XAB: perp from A to q and perp from B to p!
    d.construct_perp(A, g.lerp(Q1, Q2, 0.25)); d.style(color="orange", weight="medium")
    d.construct_perp(B, g.lerp(P1, P2, 0.25)); d.style(color="orange", weight="medium")
    l_aq = g.perp_line(A, g.Line(Q1, Q2))
    l_bp = g.perp_line(B, g.Line(P1, P2))
    H = g.line_line_intersect(l_aq, l_bp)
    d.construct_intersection(g.midpoint(A, H), g.midpoint(B, H), "H")

    # Perp from H to AB is parallel to s AND passes through inaccessible X = p n q!
    d.construct_perp(H, g.lerp(A, B, 0.35)); d.style(color="red", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_rev_ex45.png")
    d.drag_vertex(U0, [(1340, 740), (960, 740), U0], step_dur=0.55)
    d.finish_problem("sketches/ch03/rev_ex45_parallel_through_inaccessible_intersection.gsp")


def build_rev_46(d: GSPDriver) -> None:
    """Ch. III Rev Ex. 46: Fixed midpoint A' of BC and fixed feet E, F with A'E = A'F => loci of A, B, C, H are circles."""
    d.begin_problem("videos/ch03_rev_ex46_fixed_Ap_E_F_loci_vertices_H.mp4")
    Ap = (1020, 960)
    R = 260.0
    E = g.circle_point_at_angle(Ap, R, -52)
    F = g.circle_point_at_angle(Ap, R, -128)
    d.add_point(Ap, "A'"); d.add_point(E, "E")
    d.construct_circle(Ap, E); d.style(color="purple", weight="thick")
    c_ap = g.Circle(Ap, R)
    d.add_point(F, "F")

    # Variable diameter BC of (A', A'E)!
    B = g.circle_point_at_angle(Ap, R, 165)
    d.add_point(B, "B")
    C = r.reflect_point_across_point(d, B, Ap, label="C")
    d.construct_segment(B, C); d.style(color="blue", weight="thick")

    # A = BF n CE, H = BE n CF!
    d.construct_line(B, F); d.style(color="sky", weight="thin")
    d.construct_line(C, E); d.style(color="sky", weight="thin")
    A = g.line_line_intersect(g.Line(B, F), g.Line(C, E))
    d.construct_intersection(g.midpoint(F, A), g.midpoint(E, A), "A")
    d.construct_segment(A, B); d.style(color="blue", weight="thick")
    d.construct_segment(C, A); d.style(color="blue", weight="thick")

    d.construct_line(B, E); d.style(color="sky", weight="thin")
    d.construct_line(C, F); d.style(color="sky", weight="thin")
    H = g.line_line_intersect(g.Line(B, E), g.Line(C, F))
    d.construct_intersection(g.midpoint(B, H), g.midpoint(C, H), "H")

    # Native GSP loci of A and H as B varies on (A', A'E)!
    d.construct_locus(A, B); d.style(color="red", weight="thick")
    d.construct_locus(H, B); d.style(color="green", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_rev_ex46.png")
    B1 = g.circle_point_at_angle(Ap, R, 148)
    B2 = g.circle_point_at_angle(Ap, R, 185)
    d.drag_vertex(B, [B1, B2, B], step_dur=0.6)
    d.finish_problem("sketches/ch03/rev_ex46_fixed_Ap_E_F_loci_vertices_H.gsp")


def build_rev_47(d: GSPDriver) -> None:
    """Ch. III Rev Ex. 47: Symmetric of H wrt A and symmetric of A wrt A' are collinear with O (O is their midpoint)."""
    d.begin_problem("videos/ch03_rev_ex47_symm_H_wrt_A_symm_A_wrt_Ap_collinear_O.mp4")
    # Compact central triangle so both reflections stay well inside canvas!
    A, B, C = _tri(d, (960, 520), (740, 920), (1240, 900))
    d.invoke_tool("Circumcircle", A, B, C)
    O = g.circumcenter(A, B, C); d.label_point(O, "O")
    d.invoke_tool("Orthocenter", A, B, C)
    H = g.orthocenter(A, B, C); d.label_point(H, "H")
    Ap = g.midpoint(B, C); d.construct_midpoint(Ap, "A'")

    Ha = r.reflect_point_across_point(d, H, A, label="Ha")
    A1 = r.reflect_point_across_point(d, A, Ap, label="A1")
    d.construct_segment(H, Ha); d.style(color="green", weight="thin")
    d.construct_segment(A, A1); d.style(color="orange", weight="thin")
    d.construct_segment(Ha, A1); d.style(color="red", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_rev_ex47.png")
    d.drag_vertex(A, [(1020, 510), (890, 550), A], step_dur=0.55)
    d.finish_problem("sketches/ch03/rev_ex47_symm_H_wrt_A_symm_A_wrt_Ap_collinear_O.gsp")


def build_rev_48(d: GSPDriver) -> None:
    """Ch. III Rev Ex. 48: Triangle varies directly similar with fixed H and A on fixed line l => B, C move on fixed lines."""
    d.begin_problem("videos/ch03_rev_ex48_similar_tri_fixed_H_linear_loci.mp4")
    # Reference triangle A0B0C0 -> fixed orthocenter H; fixed line l through A0 -> Miquel points Kb, Kc -> fixed lines lB, lC!
    A0, B0, C0 = (900, 380), (640, 960), (1320, 920)
    d.add_point(A0, "A0"); d.add_point(B0, "B0"); d.add_point(C0, "C0")
    d.invoke_tool("Orthocenter", A0, B0, C0)
    H = g.orthocenter(A0, B0, C0); d.label_point(H, "H")

    # Fixed line l through A0
    L_dir = (1460, 440)
    d.add_point(L_dir, "L")
    d.construct_line(A0, L_dir); d.style(color="green", weight="thick")
    l_fix = g.Line(A0, L_dir)

    # Miquel points Kb = (H, A0, B0) n l_fix and Kc = (H, A0, C0) n l_fix -> fixed locus lines lB = Kb-B0, lC = Kc-C0!
    d.invoke_tool("Circumcircle", H, A0, B0)
    c_hab = g.circumcircle(H, A0, B0)
    Kb = max(g.line_circle_intersect(l_fix, c_hab), key=lambda pt: g.dist(pt, A0))
    d.construct_intersection(
        g.pick_safe_click_on_line(l_fix, [A0, L_dir, Kb], bounds=BOUNDS),
        g.pick_safe_click_on_circle(c_hab, [H, A0, B0, Kb], bounds=BOUNDS),
    )
    d.label_point(Kb, "Kb")
    d.construct_line(Kb, B0); d.style(color="red", weight="thick")
    l_B = g.Line(Kb, B0)

    d.invoke_tool("Circumcircle", H, A0, C0)
    c_hac = g.circumcircle(H, A0, C0)
    Kc = max(g.line_circle_intersect(l_fix, c_hac), key=lambda pt: g.dist(pt, A0))
    d.construct_intersection(
        g.pick_safe_click_on_line(l_fix, [A0, L_dir, Kb, Kc], bounds=BOUNDS),
        g.pick_safe_click_on_circle(c_hac, [H, A0, C0, Kc], bounds=BOUNDS),
    )
    d.label_point(Kc, "Kc")
    d.construct_line(Kc, C0); d.style(color="red", weight="thick")
    l_C = g.Line(Kc, C0)

    # Free point A on l_fix -> circle(H, Kb, A) n l_B = B, circle(H, Kc, A) n l_C = C!
    A = g.lerp(A0, L_dir, 0.32)
    d.add_point(A, "A")
    d.invoke_tool("Circumcircle", H, Kb, A)
    c_hka = g.circumcircle(H, Kb, A)
    B = max(g.line_circle_intersect(l_B, c_hka), key=lambda pt: g.dist(pt, Kb))
    d.construct_intersection(
        g.pick_safe_click_on_line(l_B, [Kb, B0, B], bounds=BOUNDS),
        g.pick_safe_click_on_circle(c_hka, [H, Kb, A, B], bounds=BOUNDS),
    )
    d.label_point(B, "B")

    d.invoke_tool("Circumcircle", H, Kc, A)
    c_hkc = g.circumcircle(H, Kc, A)
    C = max(g.line_circle_intersect(l_C, c_hkc), key=lambda pt: g.dist(pt, Kc))
    d.construct_intersection(
        g.pick_safe_click_on_line(l_C, [Kc, C0, C], bounds=BOUNDS),
        g.pick_safe_click_on_circle(c_hkc, [H, Kc, A, C], bounds=BOUNDS),
    )
    d.label_point(C, "C")
    for X, Y in [(A, B), (B, C), (C, A)]:
        d.construct_segment(X, Y); d.style(color="blue", weight="thick")

    d.deselect(); d.pause(0.2)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch03_rev_ex48.png")
    d.drag_vertex(A, [g.lerp(A0, L_dir, 0.52), g.lerp(A0, L_dir, 0.12), A], step_dur=0.6)
    d.finish_problem("sketches/ch03/rev_ex48_similar_tri_fixed_H_linear_loci.gsp")


ALL_BUILDERS = {
    "rev_25": build_rev_25,
    "rev_26": build_rev_26,
    "rev_27": build_rev_27,
    "rev_28": build_rev_28,
    "rev_29": build_rev_29,
    "rev_30": build_rev_30,
    "rev_31": build_rev_31,
    "rev_32": build_rev_32,
    "rev_33": build_rev_33,
    "rev_34": build_rev_34,
    "rev_35": build_rev_35,
    "rev_36": build_rev_36,
    "rev_37": build_rev_37,
    "rev_38": build_rev_38,
    "rev_39": build_rev_39,
    "rev_40": build_rev_40,
    "rev_41": build_rev_41,
    "rev_42": build_rev_42,
    "rev_43": build_rev_43,
    "rev_44": build_rev_44,
    "rev_45": build_rev_45,
    "rev_46": build_rev_46,
    "rev_47": build_rev_47,
    "rev_48": build_rev_48,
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

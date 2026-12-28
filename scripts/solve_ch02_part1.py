"""
Chapter II — Similitude and Homothecy (Part 1: Showcase & Core Constructions)
from Nathan Altshiller-Court's *College Geometry* (2nd ed., Dover) in GSP 5.11.

Problems included:
  - s31_06: Ch. II, §31, Ex. 6 (p. 37) — Triangle given side ratios a:b:c and circumradius R
  - s44_05: Ch. II, §44, Ex. 5 (p. 43) — Line through P and inaccessible intersection of two lines
  - s46_03: Ch. II, §46, Ex. 3 (p. 45) — Inscribe a square in a given triangle ABC (Homothecy)
  - s50_01: Ch. II, §50, Ex. 1 (p. 49) — Chord through P on circle bisected by a given chord AB
  - supp_02: Ch. II, Supp. Ex. 2 (p. 52) — Rhombus circumcenters midpoints form a similar rhombus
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


# Ch. II, §31, Ex. 6: Construct triangle ABC given side ratios a:b:c and circumradius R
def build_s31_ex06(d: GSPDriver) -> None:
    d.begin_problem("videos/ch02_s31_ex06_triangle_ratio_R.mp4")
    # Given ratio segments a0=220, b0=190, c0=170 and target circumradius R=280
    a1, a2, seg_a, la = r.add_given_segment(d, (220, 190), (440, 190))
    b1, b2, seg_b, lb = r.add_given_segment(d, (220, 245), (410, 245))
    c1, c2, seg_c, lc = r.add_given_segment(d, (220, 300), (390, 300))
    r1, r2, seg_r, lR = r.add_given_segment(d, (220, 365), (500, 365), color="purple")

    # Build auxiliary similar triangle A0 B0 C0 with sides a0, b0, c0!
    B0, X = (920, 880), (1460, 880)
    d.add_point(B0, "B0"); d.add_point(X)
    C0 = r.lay_off_on_ray(d, B0, X, seg_a, la, label="C0")
    d.construct_circle_by_radius(B0, seg_c); d.style(color="sky", pattern="dashed", weight="thin")
    d.construct_circle_by_radius(C0, seg_b); d.style(color="sky", pattern="dashed", weight="thin")
    cb, cc = g.Circle(B0, lc), g.Circle(C0, lb)
    pts = g.circle_circle_intersect(cb, cc)
    A0 = pts[0] if pts[0][1] < pts[1][1] else pts[1]
    A0_low = pts[1] if A0 == pts[0] else pts[0]
    avoid = [B0, C0, A0, A0_low]
    cb_pt = g.pick_safe_click_on_circle(cb, avoid, bounds=BOUNDS)
    cc_pt = g.pick_safe_click_on_circle(cc, avoid, bounds=BOUNDS)
    d.construct_intersection(cb_pt, cc_pt)
    d.label_point(A0, "A0")
    d.select_objects(cb_pt, cc_pt, A0_low); d.hide_selected()
    r.draw_triangle(d, A0, B0, C0, color="green", weight="medium")

    # Invoke our Circumcircle Custom Tool on (A0, B0, C0) -> circumcenter O!
    d.invoke_tool("Circumcircle", A0, B0, C0)
    c0 = g.circumcircle(A0, B0, C0)
    O = c0.center
    d.label_point(O, "O")

    # Homothety centered at O scaling circumcircle to target radius R!
    d.construct_circle_by_radius(O, seg_r); d.style(color="purple", pattern="solid", weight="medium")
    c_R = g.Circle(O, lR)
    verts = []
    for V0, lbl in [(A0, "A"), (B0, "B"), (C0, "C")]:
        d.construct_ray(O, V0); d.style(color="sky", pattern="dashed", weight="thin")
        ux, uy = g.Line(O, V0).direction()
        V = (O[0] + ux * lR, O[1] + uy * lR)
        c_R_pt = g.pick_safe_click_on_circle(c_R, [O, A0, B0, C0, V] + verts, bounds=BOUNDS)
        ray_pt = (O[0] + ux * (lR + 110), O[1] + uy * (lR + 110))
        d.construct_intersection(c_R_pt, ray_pt, lbl)
        verts.append(V)

    r.draw_triangle(d, verts[0], verts[1], verts[2], color="blue", weight="thick")
    d.deselect(); d.pause(0.25)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch02_s31_ex06.png")
    d.drag_vertex(r2, [(560, 365), (440, 365), (500, 365)], step_dur=0.6)
    d.finish_problem("sketches/ch02/s31_ex06_triangle_ratio_R.gsp")


# Ch. II, §44, Ex. 5: Through P draw a line passing through the inaccessible intersection of l1, l2!
def build_s44_ex05(d: GSPDriver) -> None:
    d.begin_problem("videos/ch02_s44_ex05_inaccessible_intersection.mp4")
    # Two nearly-parallel lines l1, l2 whose intersection is far off-screen to the right (x ~ 2900)!
    L1a, L1b = (260, 420), (1760, 620)
    L2a, L2b = (260, 1140), (1760, 940)
    P = (640, 760)
    d.add_point(L1a); d.add_point(L1b); d.add_point(L2a); d.add_point(L2b); d.add_point(P, "P")
    d.construct_line(L1a, L1b); d.style(color="black", pattern="solid", weight="thick")
    d.construct_line(L2a, L2b); d.style(color="black", pattern="solid", weight="thick")

    l1, l2 = g.Line(L1a, L1b), g.Line(L2a, L2b)
    # Auxiliary triangle PQR with Q on l1, R on l2
    Q = l1.point_at(0.32)
    R = l2.point_at(0.30)
    d.add_point(Q, "Q"); d.add_point(R, "R")
    r.draw_triangle(d, P, Q, R, color="green", weight="medium")

    # Homothetic triangle P'Q'R' with Q' on l1 -> Q'R' || QR meets l2 at R', P'Q' || PQ & P'R' || PR!
    Qp = l1.point_at(0.68)
    d.add_point(Qp, "Q'")
    d.construct_parallel(Qp, g.midpoint(Q, R)); d.style(color="sky", pattern="dashed", weight="thin")
    par_qr = g.parallel_line(Qp, g.Line(Q, R))
    Rp = g.line_line_intersect(par_qr, l2)
    d.construct_intersection(g.midpoint(Qp, Rp), l2.point_at(0.85), "R'")

    d.construct_parallel(Qp, g.midpoint(Q, P)); d.style(color="sky", pattern="dashed", weight="thin")
    d.construct_parallel(Rp, g.midpoint(R, P)); d.style(color="sky", pattern="dashed", weight="thin")
    par_qp = g.parallel_line(Qp, g.Line(Q, P))
    par_rp = g.parallel_line(Rp, g.Line(R, P))
    Pp = g.line_line_intersect(par_qp, par_rp)
    d.construct_intersection(g.midpoint(Qp, Pp), g.midpoint(Rp, Pp), "P'")
    r.draw_triangle(d, Pp, Qp, Rp, color="purple", weight="medium")

    # Line P P' passes DEAD-CENTER through the inaccessible intersection (l1, l2)!
    d.construct_line(P, Pp); d.style(color="red", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.25)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch02_s44_ex05.png")
    d.drag_vertex(P, [(640, 620), (640, 920), (640, 760)], step_dur=0.6)
    d.finish_problem("sketches/ch02/s44_ex05_inaccessible_intersection.gsp")


# Ch. II, §46, Ex. 3: Inscribe a square DEFG in a given triangle ABC via Homothecy!
def build_s46_ex03(d: GSPDriver) -> None:
    d.begin_problem("videos/ch02_s46_ex03_inscribed_square_homothecy.mp4")
    A, B, C = (860, 320), (440, 1140), (1560, 1140)
    d.add_point(A, "A"); d.add_point(B, "B"); d.add_point(C, "C")
    r.draw_triangle(d, A, B, C, color="black", weight="thick")

    # Arbitrary point G' on AB -> build auxiliary square D'E'F'G' with D', E' on BC!
    Gp = g.lerp(B, A, 0.35)
    d.add_point(Gp, "G'")
    l_bc = g.Line(B, C)
    Dp = g.foot_of_perp(Gp, l_bc)
    d.construct_perp(Gp, g.lerp(B, C, 0.7)); d.style(color="sky", pattern="dashed", weight="thin")
    d.construct_intersection(g.midpoint(Gp, Dp), g.lerp(B, C, 0.7), "D'")

    # Circle (D', G') meets BC to the right at E' -> side = D'G'!
    d.construct_circle(Dp, Gp); d.style(color="sky", pattern="dashed", weight="thin")
    s0 = g.dist(Dp, Gp)
    c_dp = g.Circle(Dp, s0)
    Ep = (Dp[0] + s0, Dp[1])
    Ep_left = (Dp[0] - s0, Dp[1])
    c_dp_pt = g.pick_safe_click_on_circle(c_dp, [B, C, Gp, Dp, Ep, Ep_left], bounds=BOUNDS)
    d.construct_intersection(c_dp_pt, g.lerp(Ep, C, 0.5))
    d.label_point(Ep, "E'")
    d.select_objects(c_dp_pt, Ep_left); d.hide_selected()

    d.construct_perp(Ep, g.lerp(B, C, 0.85)); d.style(color="sky", pattern="dashed", weight="thin")
    d.construct_parallel(Gp, g.lerp(B, C, 0.85)); d.style(color="sky", pattern="dashed", weight="thin")
    Fp = (Ep[0], Gp[1])
    d.construct_intersection((Ep[0], Fp[1] - 110), (Fp[0] + 120, Fp[1]), "F'")
    for u, v in [(Dp, Ep), (Ep, Fp), (Fp, Gp), (Gp, Dp)]:
        d.construct_segment(u, v); d.style(color="green", pattern="dashed", weight="medium")

    # Homothecy from B: ray BF' meets AC at F -> exact vertex of the inscribed square!
    d.construct_ray(B, Fp); d.style(color="red", pattern="dashed", weight="medium")
    F = g.line_line_intersect(g.Line(B, Fp), g.Line(A, C))
    d.construct_intersection(g.midpoint(Fp, F), g.lerp(A, C, 0.25), "F")

    # Drop FE perp BC, draw FG || BC meeting AB at G, drop GD perp BC -> inscribed square DEFG!
    d.construct_perp(F, g.lerp(B, C, 0.85)); d.style(color="sky", pattern="dashed", weight="thin")
    E = g.foot_of_perp(F, l_bc)
    d.construct_intersection(g.midpoint(F, E), g.lerp(B, C, 0.85), "E")
    d.construct_parallel(F, g.lerp(B, C, 0.85)); d.style(color="sky", pattern="dashed", weight="thin")
    G = g.line_line_intersect(g.parallel_line(F, l_bc), g.Line(A, B))
    d.construct_intersection(g.midpoint(F, G), g.lerp(A, G, 0.4), "G")
    d.construct_perp(G, g.lerp(B, C, 0.85)); d.style(color="sky", pattern="dashed", weight="thin")
    D = g.foot_of_perp(G, l_bc)
    d.construct_intersection(g.midpoint(G, D), g.lerp(B, D, 0.4), "D")

    for u, v in [(D, E), (E, F), (F, G), (G, D)]:
        d.construct_segment(u, v); d.style(color="blue", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.25)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch02_s46_ex03.png")
    # Drag vertex A -> inscribed square DEFG stays 100% locked inside triangle ABC!
    d.drag_vertex(A, [(1240, 360), (660, 460), (860, 320)], step_dur=0.7)
    d.finish_problem("sketches/ch02/s46_ex03_inscribed_square_homothecy.gsp")


# Ch. II, §50, Ex. 1: Through P on circle (O) draw a chord bisected by given chord AB!
def build_s50_ex01(d: GSPDriver) -> None:
    d.begin_problem("videos/ch02_s50_ex01_chord_bisected_by_chord.mp4")
    O, Rpt = (980, 780), (1320, 780)  # R = 340
    c_o = g.Circle(O, 340.0)
    d.add_point(O, "O"); d.add_point(Rpt)
    d.construct_circle(O, Rpt); d.style(color="black", pattern="solid", weight="thick")

    A = c_o.point_at_angle(200)
    B = c_o.point_at_angle(-25)
    P = c_o.point_at_angle(-100)
    d.add_point(A, "A"); d.add_point(B, "B"); d.add_point(P, "P")
    d.construct_segment(A, B); d.style(color="blue", pattern="solid", weight="thick")

    # Homothety H(P, 1/2) maps circle (O, R) to circle (M_op, R/2) where M_op = mid(O, P)!
    d.construct_segment(O, P); d.style(color="sky", pattern="dashed", weight="thin")
    Mop = g.midpoint(O, P)
    d.construct_midpoint(Mop, "M0")
    d.construct_circle(Mop, P); d.style(color="green", pattern="dashed", weight="medium")
    c_hom = g.Circle(Mop, 170.0)

    # Intersections M1, M2 of homothetic circle with chord AB are the EXACT midpoints of required chords!
    m_pts = g.line_circle_intersect(g.Line(A, B), c_hom)
    M1, M2 = m_pts[0], m_pts[1]
    avoid = [O, Rpt, A, B, P, Mop, M1, M2]
    d.construct_intersection(g.pick_safe_click_on_circle(c_hom, avoid, bounds=BOUNDS),
                             g.pick_safe_click_on_line(g.Line(A, B), avoid, bounds=BOUNDS))
    d.label_point(M1, "M1")

    # Reflect P across M1 -> Q on circle (O), so chord PQ is bisected at M1 on AB!
    Q = r.reflect_point_across_point(d, P, M1, label="Q")
    d.construct_segment(P, Q); d.style(color="red", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.25)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch02_s50_ex01.png")
    d.drag_vertex(P, [c_o.point_at_angle(-125), c_o.point_at_angle(-65), c_o.point_at_angle(-100)], step_dur=0.65)
    d.finish_problem("sketches/ch02/s50_ex01_chord_bisected_by_chord.gsp")


# Ch. II, Supplementary Ex. 2 (p. 52):
# ABCD is a rhombus; P, Q, R, S are circumcenters of BCD, CDA, DAB, ABC;
# midpoints of AP, BQ, CR, DS form a rhombus similar to ABCD!
def build_supp_ex02(d: GSPDriver) -> None:
    d.begin_problem("videos/ch02_supp_ex02_rhombus_circumcenters.mp4")
    # Build a genuinely dynamic rhombus ABCD: A, B free, C on circle (B, A), D = reflect(B, mid(A, C))!
    # Choose acute angle ~66 deg so all 4 circumcenters P, Q, R, S stay comfortably inside canvas!
    A = (660, 780)
    B = (960, 580)   # side = sqrt(300^2 + 200^2) = 360.6
    d.add_point(A, "A"); d.add_point(B, "B")
    d.construct_circle(B, A); d.style(color="sky", pattern="dashed", weight="thin")
    side = g.dist(A, B)
    c_b = g.Circle(B, side)
    # Place C on c_b horizontally right of A: C = (A.x + 2*(B.x - A.x), A.y) = (1260, 780) -> perfect rhombus!
    C = (1260, 780)
    d.add_point(C, "C")
    d.select_objects(g.pick_safe_click_on_circle(c_b, [A, B, C], bounds=BOUNDS)); d.hide_selected()

    # D = reflection of B across line AC!
    d.construct_line(A, C); d.style(color="sky", pattern="dashed", weight="thin")
    d.transform("mark_mirror")
    d.select_objects(B); d.transform("reflect")
    d.show_labels(); d.rename_selected_label("D")
    D = (960, 980)

    for u, v in [(A, B), (B, C), (C, D), (D, A)]:
        d.construct_segment(u, v); d.style(color="black", pattern="solid", weight="thick")

    # Invoke our Circumcircle Custom Tool FOUR TIMES on (B,C,D), (C,D,A), (D,A,B), (A,B,C)!
    d.invoke_tool("Circumcircle", B, C, D)
    d.invoke_tool("Circumcircle", C, D, A)
    d.invoke_tool("Circumcircle", D, A, B)
    d.invoke_tool("Circumcircle", A, B, C)

    P = g.circumcircle(B, C, D).center
    Q = g.circumcircle(C, D, A).center
    R = g.circumcircle(D, A, B).center
    S = g.circumcircle(A, B, C).center

    # Connect AP, BQ, CR, DS and construct their midpoints M1, M2, M3, M4!
    mids = []
    for V, Ctr, lbl in [(A, P, "M1"), (B, Q, "M2"), (C, R, "M3"), (D, S, "M4")]:
        d.construct_segment(V, Ctr); d.style(color="green", pattern="dashed", weight="thin")
        m = g.midpoint(V, Ctr)
        d.construct_midpoint(m, lbl)
        mids.append(m)

    # Connect M1-M2-M3-M4 in thick crimson -> a rhombus SIMILAR to ABCD!!
    for i in range(4):
        d.construct_segment(mids[i], mids[(i + 1) % 4])
        d.style(color="red", pattern="solid", weight="thick")

    d.deselect(); d.pause(0.25)
    d.vnc.screenshot(HOST_PROJECT_ROOT / "scratch/qa/ch02_supp_ex02.png")
    # Drag vertex B up/down -> rhombus ABCD flexes and inner red rhombus stays similar!
    d.drag_vertex(B, [(960, 520), (960, 640), (960, 580)], step_dur=0.7)
    d.finish_problem("sketches/ch02/supp_ex02_rhombus_circumcenters.gsp")


def main() -> None:
    which = sys.argv[1:] or ["s31_06", "s44_05", "s46_03", "s50_01", "supp_02"]
    host, port, pw = discover_vnc_endpoint()
    vnc = VNCClient(host, port, pw)
    vnc.connect()
    d = GSPDriver(vnc, speed=1.20)
    jobs = {
        "s31_06": build_s31_ex06,
        "s44_05": build_s44_ex05,
        "s46_03": build_s46_ex03,
        "s50_01": build_s50_ex01,
        "supp_02": build_supp_ex02,
    }
    for key in which:
        print(f"=== Running {key} ===", flush=True)
        jobs[key](d)
    vnc.close()
    print("CHAPTER II PART 1 COMPLETE!", flush=True)


if __name__ == "__main__":
    main()

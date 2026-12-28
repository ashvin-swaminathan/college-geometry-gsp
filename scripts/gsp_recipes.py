"""
Reusable Euclidean construction subroutines for Geometer's Sketchpad 5.11.
Every construction uses genuine GSP tools/menus (zero hardcoded dependent
points) and keeps all auxiliary objects well inside the viewport bounds to
prevent canvas auto-scrolling.
"""
from __future__ import annotations

import math
from typing import Optional, Tuple

import geom as g
from gsp_driver import BOUNDS, GSPDriver

Pt = g.Pt


def add_given_segment(
    d: GSPDriver,
    p1: Pt,
    p2: Pt,
    color: str = "red",
    labels: Optional[Tuple[str, str]] = None,
) -> Tuple[Pt, Pt, Pt, float]:
    """Place a draggable given segment p1-p2; returns (p1, p2, click_pt, length)."""
    d.add_point(p1, labels[0] if labels else None)
    d.add_point(p2, labels[1] if labels else None)
    d.construct_segment(p1, p2)
    d.style(color=color, pattern="solid", weight="medium")
    return (p1, p2, g.midpoint(p1, p2), g.dist(p1, p2))


def add_given_angle(
    d: GSPDriver,
    vertex: Pt,
    len_ray: float = 160.0,
    deg1: float = 0.0,
    deg2: float = -48.0,
    label: Optional[str] = None,
) -> Tuple[Pt, Pt, Pt]:
    """Place a draggable given angle (P1 - V - P2) with rays; returns (V, P1, P2)."""
    p1 = (vertex[0] + len_ray * math.cos(math.radians(deg1)), vertex[1] + len_ray * math.sin(math.radians(deg1)))
    p2 = (vertex[0] + len_ray * math.cos(math.radians(deg2)), vertex[1] + len_ray * math.sin(math.radians(deg2)))
    d.add_point(vertex, label)
    d.add_point(p1)
    d.add_point(p2)
    d.construct_segment(vertex, p1)
    d.style(color="red", pattern="solid", weight="medium")
    d.construct_segment(vertex, p2)
    d.style(color="red", pattern="solid", weight="medium")
    return (vertex, p1, p2)


def lay_off_on_ray(
    d: GSPDriver,
    origin: Pt,
    dir_pt: Pt,
    seg_click_pt: Pt,
    seg_len: float,
    label: Optional[str] = None,
    hide_ray: bool = True,
    hide_dir_pt: bool = True,
    ray_already_exists: bool = False,
) -> Pt:
    """
    Lay off length `seg_len` (from given segment at `seg_click_pt`) along ray
    from `origin` through `dir_pt`. Returns the exact constructed endpoint.
    """
    l = g.Line(origin, dir_pt)
    ux, uy = l.direction()
    end_pt = (origin[0] + ux * seg_len, origin[1] + uy * seg_len)
    if not ray_already_exists:
        d.construct_ray(origin, dir_pt)
    d.construct_circle_by_radius(origin, seg_click_pt)
    c = g.Circle(origin, seg_len)
    avoid = [origin, dir_pt, end_pt]
    c_pt = g.pick_safe_click_on_circle(c, avoid, bounds=BOUNDS)
    # Pick a point on the ray strictly on the positive side of origin
    ray_click = (origin[0] + ux * (seg_len + 110.0), origin[1] + uy * (seg_len + 110.0))
    if not (BOUNDS[0] <= ray_click[0] <= BOUNDS[2] and BOUNDS[1] <= ray_click[1] <= BOUNDS[3]):
        ray_click = (origin[0] + ux * (seg_len * 0.55), origin[1] + uy * (seg_len * 0.55))
    d.construct_intersection(c_pt, ray_click, label)
    to_hide = [c_pt]
    if hide_ray:
        to_hide.append(ray_click)
    if hide_dir_pt:
        to_hide.append(dir_pt)
    d.select_objects(*to_hide)
    d.hide_selected()
    return end_pt


def reflect_point_across_point(d: GSPDriver, pt: Pt, center: Pt, label: Optional[str] = None) -> Pt:
    """Construct 2*center - pt purely via perp mirror at center (zero dialogs!)."""
    out = (2.0 * center[0] - pt[0], 2.0 * center[1] - pt[1])
    d.construct_line(pt, center)
    l = g.Line(pt, center)
    l_pt = g.pick_safe_click_on_line(l, [pt, center, out], bounds=BOUNDS)
    d.construct_perp(center, l_pt)
    perp = g.perp_line(center, l)
    perp_pt = g.pick_safe_click_on_line(perp, [pt, center, out], bounds=BOUNDS)
    d.transform("mark_mirror")
    d.select_objects(pt)
    d.transform("reflect")
    if label:
        d.show_labels()
        d.rename_selected_label(label)
    d.select_objects(l_pt, perp_pt)
    d.hide_selected()
    return out


def copy_angle_to_ray(
    d: GSPDriver,
    v_src: Pt,
    p1_src: Pt,
    p2_src: Pt,
    v_dst: Pt,
    dir_dst: Pt,
    same_orientation: bool = True,
    ray_dst_exists: bool = False,
) -> g.Line:
    """
    Pure Euclidean compass-and-straightedge transfer of angle (p1_src - v_src - p2_src)
    onto ray (v_dst -> dir_dst). Assumes dist(v_src, p1_src) == dist(v_src, p2_src) == r,
    or uses r = dist(v_src, p1_src) cleanly. Returns the constructed second ray Line.
    """
    r = g.dist(v_src, p1_src)
    # Ensure point u2 on ray (v_src -> p2_src) at distance r
    l_s2 = g.Line(v_src, p2_src)
    u2x, u2y = l_s2.direction()
    U1 = p1_src
    U2 = (v_src[0] + u2x * r, v_src[1] + u2y * r)
    # If p2_src is already at distance r (as created by add_given_angle), chord is U1-p2_src!
    if abs(g.dist(v_src, p2_src) - r) > 1.5:
        d.construct_circle(v_src, p1_src)
        c_s = g.Circle(v_src, r)
        c_s_pt = g.pick_safe_click_on_circle(c_s, [v_src, p1_src, p2_src, U2], bounds=BOUNDS)
        d.construct_intersection(c_s_pt, g.midpoint(v_src, p2_src))
        d.select_objects(c_s_pt)
        d.hide_selected()
    else:
        U2 = p2_src

    # Chord segment U1-U2 and radius segment v_src-U1
    d.construct_segment(U1, U2)
    chord_pt = g.midpoint(U1, U2)
    chord_len = g.dist(U1, U2)
    rad_pt = g.lerp(v_src, U1, 0.5)

    # At v_dst: circle of radius r meets ray (v_dst -> dir_dst) at W1
    if not ray_dst_exists:
        d.construct_ray(v_dst, dir_dst)
    l_d = g.Line(v_dst, dir_dst)
    dx, dy = l_d.direction()
    W1 = (v_dst[0] + dx * r, v_dst[1] + dy * r)
    d.construct_circle_by_radius(v_dst, rad_pt)
    c_d = g.Circle(v_dst, r)
    c_d_pt = g.pick_safe_click_on_circle(c_d, [v_dst, dir_dst, W1], bounds=BOUNDS)
    ray_click = (v_dst[0] + dx * (r + 90.0), v_dst[1] + dy * (r + 90.0))
    if not (BOUNDS[0] <= ray_click[0] <= BOUNDS[2] and BOUNDS[1] <= ray_click[1] <= BOUNDS[3]):
        ray_click = (v_dst[0] + dx * (r * 0.55), v_dst[1] + dy * (r * 0.55))
    d.construct_intersection(c_d_pt, ray_click)

    # Circle (W1, chord_len) meets c_d at two points; pick the one matching orientation!
    d.construct_circle_by_radius(W1, chord_pt)
    c_ch = g.Circle(W1, chord_len)
    w_pts = g.circle_circle_intersect(c_d, c_ch)

    # Signed angle of src: cross((U1-v_src), (U2-v_src))
    src_cross = (U1[0] - v_src[0]) * (U2[1] - v_src[1]) - (U1[1] - v_src[1]) * (U2[0] - v_src[0])
    want_sign = (1 if src_cross >= 0 else -1) * (1 if same_orientation else -1)
    c0 = (W1[0] - v_dst[0]) * (w_pts[0][1] - v_dst[1]) - (W1[1] - v_dst[1]) * (w_pts[0][0] - v_dst[0])
    W2 = w_pts[0] if (c0 * want_sign >= 0) else w_pts[1]
    W2_other = w_pts[1] if W2 == w_pts[0] else w_pts[0]

    avoid = [v_dst, dir_dst, W1, W2, W2_other]
    c_d_pt2 = g.pick_safe_click_on_circle(c_d, avoid, bounds=BOUNDS)
    c_ch_pt = g.pick_safe_click_on_circle(c_ch, avoid, bounds=BOUNDS)
    d.construct_intersection(c_d_pt2, c_ch_pt)
    d.construct_ray(v_dst, W2)

    # Hide auxiliary circles, chord, W1, W2, W2_other
    to_hide = [chord_pt, c_d_pt2, c_ch_pt, W1, W2, W2_other]
    d.select_objects(*to_hide)
    d.hide_selected()
    return g.Line(v_dst, W2)


def draw_triangle(d: GSPDriver, A: Pt, B: Pt, C: Pt, color: str = "blue", weight: str = "thick") -> None:
    for u, v in [(A, B), (B, C), (C, A)]:
        d.construct_segment(u, v)
        d.style(color=color, pattern="solid", weight=weight)

"""
Reusable Euclidean construction subroutines for Geometer's Sketchpad 5.11.
Every construction uses genuine GSP tools/menus (zero hardcoded dependent
points) and keeps all auxiliary objects well inside the viewport bounds to
prevent canvas auto-scrolling.
"""
from __future__ import annotations

import math
from typing import Optional, Tuple

import numpy as np

import geom as g
from gsp_driver import BOUNDS, GSPDriver

Pt = g.Pt


def find_actual_dot(d: GSPDriver, approx_pt: Pt, radius: int = 44) -> Pt:
    """
    Read the live GSP frame and return the exact pixel centroid of the red GSP
    point dot nearest `approx_pt` (within `radius` px). Eliminates accumulated
    10-25px angular drift after copy_angle_to_ray / multi-step intersections.
    """
    if not hasattr(d.vnc, "get_frame"):
        return approx_pt
    frame = d.vnc.get_frame()
    h, w, _ = frame.shape
    cx0, cy0 = int(round(approx_pt[0])), int(round(approx_pt[1]))
    x0, x1 = max(0, cx0 - radius), min(w, cx0 + radius + 1)
    y0, y1 = max(0, cy0 - radius), min(h, cy0 + radius + 1)
    box = frame[y0:y1, x0:x1]
    if box.size == 0:
        return approx_pt
    # GSP point dots are saturated red (R > 160, G < 85, B < 85)
    red = (box[:, :, 0] > 160) & (box[:, :, 1] < 85) & (box[:, :, 2] < 85)
    ys, xs = np.where(red)
    if len(xs) < 6:
        return approx_pt
    # Find nearest connected red pixel to approx_pt, then compute centroid of its local 11x11 dot patch!
    gx = xs + x0
    gy = ys + y0
    d2 = (gx - approx_pt[0]) ** 2 + (gy - approx_pt[1]) ** 2
    idx = int(np.argmin(d2))
    px, py = gx[idx], gy[idx]
    near = (np.abs(gx - px) <= 9) & (np.abs(gy - py) <= 9)
    if near.sum() < 4:
        return approx_pt
    return (float(gx[near].mean()), float(gy[near].mean()))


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
    vx, vy = float(round(vertex[0])), float(round(vertex[1]))
    vertex = (vx, vy)
    p1 = (
        float(round(vx + len_ray * math.cos(math.radians(deg1)))),
        float(round(vy + len_ray * math.sin(math.radians(deg1)))),
    )
    p2 = (
        float(round(vx + len_ray * math.cos(math.radians(deg2)))),
        float(round(vy + len_ray * math.sin(math.radians(deg2)))),
    )
    d.add_point(vertex, label)
    d.add_point(p1)
    d.add_point(p2)
    d.construct_segment(vertex, p1)
    d.style(color="red", pattern="solid", weight="medium")
    d.construct_segment(vertex, p2)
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
    f_pre_ray = d.vnc.get_frame() if (not ray_already_exists and hasattr(d.vnc, "get_frame")) else None
    if not ray_already_exists:
        # Auto-add dir_pt if caller passed a raw coordinate tuple that wasn't placed on canvas yet!
        if f_pre_ray is not None:
            ix, iy = int(round(dir_pt[0])), int(round(dir_pt[1]))
            box = f_pre_ray[max(0, iy - 7) : iy + 8, max(0, ix - 7) : ix + 8]
            has_red_dot = box.size > 0 and ((box[:, :, 0] > 150) & (box[:, :, 1] < 95) & (box[:, :, 2] < 95)).sum() >= 4
            if not has_red_dot:
                d.add_point(dir_pt)
                f_pre_ray = d.vnc.get_frame()
        d.construct_ray(origin, dir_pt)
    f_before = d.vnc.get_frame() if hasattr(d.vnc, "get_frame") else None
    d.construct_circle_by_radius(origin, seg_click_pt)
    actual_r = seg_len
    c_pt = None
    if f_before is not None:
        f_after = d.vnc.get_frame()
        diff = np.abs(f_after.astype(np.int16) - f_before.astype(np.int16)).max(axis=2)
        h_img, w_img = diff.shape
        r_lo = max(14, int(round(seg_len)) - 38)
        r_hi = int(round(seg_len)) + 38
        radii_found = []
        best_pt = None
        for deg in range(15, 360, 20):
            rad = math.radians(deg)
            ca, sa = math.cos(rad), math.sin(rad)
            band = []
            for rr in range(r_lo, r_hi + 1):
                px = int(round(origin[0] + ca * rr))
                py = int(round(origin[1] + sa * rr))
                if not (BOUNDS[0] <= px <= BOUNDS[2] and BOUNDS[1] <= py <= BOUNDS[3]):
                    continue
                if 0 <= py < h_img and 0 <= px < w_img and diff[py, px] > 45:
                    band.append(rr)
                elif band:
                    break
            if band:
                rmid = 0.5 * (band[0] + band[-1])
                px = int(round(origin[0] + ca * rmid))
                py = int(round(origin[1] + sa * rmid))
                patch = f_before[max(0, py - 3):py + 4, max(0, px - 3):px + 4]
                if patch.size > 0 and patch.min() > 235:
                    radii_found.append(rmid)
                    if best_pt is None and all(g.dist((px, py), p) >= 28.0 for p in [origin, dir_pt, end_pt]):
                        best_pt = (float(px), float(py))
        if radii_found:
            actual_r = float(np.median(radii_found))
            end_pt = (origin[0] + ux * actual_r, origin[1] + uy * actual_r)
        if best_pt is not None:
            c_pt = best_pt
    c = g.Circle(origin, actual_r)
    avoid = [origin, dir_pt, end_pt]
    if c_pt is None:
        c_pt = g.pick_safe_click_on_circle(c, avoid, bounds=BOUNDS)
    # Pick a point on the ray close to origin first (minimizes angular drift, avoids crossing lines & red dots!)
    ray_click = None
    dist_cands = [actual_r * 0.50, actual_r * 0.35, actual_r * 0.68, actual_r * 0.25, actual_r * 0.80, actual_r * 0.18, actual_r * 0.88, actual_r + 70.0, actual_r + 120.0]
    if f_pre_ray is not None:
        for dist_try in dist_cands:
            cand = (origin[0] + ux * dist_try, origin[1] + uy * dist_try)
            if BOUNDS[0] <= cand[0] <= BOUNDS[2] and BOUNDS[1] <= cand[1] <= BOUNDS[3]:
                if all(g.dist(cand, p) >= 28.0 for p in avoid):
                    ix, iy = int(round(cand[0])), int(round(cand[1]))
                    patch_pre = f_pre_ray[max(0, iy - 6):iy + 7, max(0, ix - 6):ix + 7]
                    if patch_pre.size > 0 and patch_pre.min() > 230:
                        ray_click = cand
                        break
    if ray_click is None:
        for dist_try in dist_cands:
            cand = (origin[0] + ux * dist_try, origin[1] + uy * dist_try)
            if BOUNDS[0] <= cand[0] <= BOUNDS[2] and BOUNDS[1] <= cand[1] <= BOUNDS[3]:
                if all(g.dist(cand, p) >= 28.0 for p in avoid):
                    if f_before is not None:
                        ix, iy = int(round(cand[0])), int(round(cand[1]))
                        box = f_before[max(0, iy - 12):iy + 13, max(0, ix - 12):ix + 13]
                        if box.size > 0 and ((box[:, :, 0] > 160) & (box[:, :, 1] < 90) & (box[:, :, 2] < 90)).sum() >= 6:
                            continue
                    ray_click = cand
                    break
    if ray_click is None:
        ray_click = (origin[0] + ux * (seg_len * 0.52), origin[1] + uy * (seg_len * 0.52))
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
    f_pre = d.vnc.get_frame() if hasattr(d.vnc, "get_frame") else None
    d.construct_line(pt, center)
    l = g.Line(pt, center)
    # Line l is ALREADY selected; add `center` directly (immune to overlapping points/segments/circles!)
    d.select_objects(center, clear_first=False)
    d.construct("perpendicular_line")
    perp = g.perp_line(center, l)
    d.transform("mark_mirror")
    d.select_objects(pt)
    d.transform("reflect")
    if label:
        d.show_labels()
        d.rename_selected_label(label)

    def _clean_on_line(ln: g.Line) -> Pt:
        if f_pre is not None:
            h_img, w_img = f_pre.shape[:2]
            ux, uy = ln.direction()
            for dist_try in (95.0, -95.0, 155.0, -155.0, 230.0, -230.0, 320.0, -320.0, 440.0, -440.0):
                cx = center[0] + ux * dist_try
                cy = center[1] + uy * dist_try
                if BOUNDS[0] <= cx <= BOUNDS[2] and BOUNDS[1] <= cy <= BOUNDS[3]:
                    if all(g.dist((cx, cy), p) >= 30.0 for p in [pt, center, out]):
                        ix, iy = int(round(cx)), int(round(cy))
                        patch = f_pre[max(0, iy - 6):min(h_img, iy + 7), max(0, ix - 6):min(w_img, ix + 7)]
                        if patch.size > 0 and patch.min() > 230:
                            return (cx, cy)
        return g.pick_safe_click_on_line(ln, [pt, center, out], bounds=BOUNDS)

    l_pt = _clean_on_line(l)
    perp_pt = _clean_on_line(perp)
    d.select_objects(l_pt, perp_pt)
    d.hide_selected()
    return out


def pick_clean_click_on_circle(
    d: GSPDriver,
    circle: g.Circle,
    avoid: list[Pt],
    f_before: Optional[np.ndarray] = None,
    min_dist: float = 35.0,
) -> Pt:
    """
    Pick a visible point on `circle` that is far from `avoid` AND (when `f_before`
    is provided) was pure white BEFORE the circle was drawn — guaranteeing zero
    collision with any pre-existing circles, lines, or segments!
    """
    x0, y0, x1, y1 = BOUNDS
    if f_before is not None:
        h_img, w_img = f_before.shape[:2]
        for deg in range(15, 360, 15):
            pt = circle.point_at_angle(deg)
            px, py = int(round(pt[0])), int(round(pt[1]))
            if not (x0 <= px <= x1 and y0 <= py <= y1):
                continue
            if not all(g.dist(pt, a) >= min_dist for a in avoid):
                continue
            patch = f_before[max(0, py - 9):min(h_img, py + 10), max(0, px - 9):min(w_img, px + 10)]
            if patch.size > 0 and patch.min() > 235:
                return pt
    return g.pick_safe_click_on_circle(circle, avoid, min_dist=min_dist, bounds=BOUNDS)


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
        f_b0 = d.vnc.get_frame() if hasattr(d.vnc, "get_frame") else None
        d.construct_circle(v_src, p1_src)
        c_s = g.Circle(v_src, r)
        c_s_pt = pick_clean_click_on_circle(d, c_s, [v_src, p1_src, p2_src, U2], f_before=f_b0)
        d.construct_intersection(c_s_pt, g.lerp(v_src, p2_src, 0.28))
        d.select_objects(c_s_pt)
        d.hide_selected()
    else:
        U2 = p2_src

    # Radius segment v_src-U1
    rad_pt = g.lerp(v_src, U1, 0.28)

    # At v_dst: circle of radius r meets ray (v_dst -> dir_dst) at W1
    if not ray_dst_exists:
        d.construct_ray(v_dst, dir_dst)
    l_d = g.Line(v_dst, dir_dst)
    dx, dy = l_d.direction()
    W1 = (v_dst[0] + dx * r, v_dst[1] + dy * r)
    f_before_cd = d.vnc.get_frame() if hasattr(d.vnc, "get_frame") else None
    d.construct_circle_by_radius(v_dst, rad_pt)
    c_d = g.Circle(v_dst, r)
    ray_avoid = [v_dst, dir_dst, W1, g.midpoint(v_dst, dir_dst)]
    ray_click = None
    for dist_try in [r * 0.52, r + 95.0, r + 155.0, r * 0.32, r + 55.0]:
        cand = (v_dst[0] + dx * dist_try, v_dst[1] + dy * dist_try)
        if BOUNDS[0] <= cand[0] <= BOUNDS[2] and BOUNDS[1] <= cand[1] <= BOUNDS[3]:
            if all(g.dist(cand, p) >= 30.0 for p in ray_avoid):
                ray_click = cand
                break
    if ray_click is None:
        ray_click = (v_dst[0] + dx * (r * 0.55), v_dst[1] + dy * (r * 0.55))
    # c_d is ALREADY selected right after construct_circle_by_radius; add ray_click directly!
    d.select_objects(ray_click, clear_first=False)
    d.construct("intersection")
    d.deselect()
    W1 = find_actual_dot(d, W1, radius=26)

    # Construct chord U1-U2 NOW so it is ALREADY selected; add W1 directly for exact circle(W1, chord_len)!
    d.construct_segment(U1, U2)
    chord_pt = g.midpoint(U1, U2)
    chord_len = g.dist(U1, U2)
    f_before_cch = d.vnc.get_frame() if hasattr(d.vnc, "get_frame") else None
    d.select_objects(W1, clear_first=False)
    d.construct("circle_center_radius")
    c_ch = g.Circle(W1, chord_len)
    w_pts = g.circle_circle_intersect(c_d, c_ch)

    # Signed angle of src: cross((U1-v_src), (U2-v_src))
    src_cross = (U1[0] - v_src[0]) * (U2[1] - v_src[1]) - (U1[1] - v_src[1]) * (U2[0] - v_src[0])
    want_sign = (1 if src_cross >= 0 else -1) * (1 if same_orientation else -1)
    c0 = (W1[0] - v_dst[0]) * (w_pts[0][1] - v_dst[1]) - (W1[1] - v_dst[1]) * (w_pts[0][0] - v_dst[0])
    W2 = w_pts[0] if (c0 * want_sign >= 0) else w_pts[1]
    W2_other = w_pts[1] if W2 == w_pts[0] else w_pts[0]

    avoid = [v_dst, dir_dst, W1, W2, W2_other]
    c_d_pt2 = pick_clean_click_on_circle(d, c_d, avoid, f_before=f_before_cd)
    c_ch_pt = pick_clean_click_on_circle(d, c_ch, avoid, f_before=f_before_cch)
    # c_ch is ALREADY selected right after circle_by_radius; add c_d_pt2 directly!
    d.select_objects(c_d_pt2, clear_first=False)
    d.construct("intersection")
    d.deselect()
    W2 = find_actual_dot(d, W2, radius=26)
    W2_other = find_actual_dot(d, W2_other, radius=26)
    d.construct_ray(v_dst, W2)

    # Hide auxiliary circles, chord, W1, W2, W2_other
    to_hide = [chord_pt, c_d_pt2, c_ch_pt, W1, W2, W2_other]
    d.select_objects(*to_hide)
    d.hide_selected()

    # Re-select the newly constructed ray so an immediate d.style(...) styles it cleanly!
    out_line = g.Line(v_dst, W2)
    ox, oy = out_line.direction()
    for d_try in [r * 0.55, r + 90.0, r * 0.35]:
        rc = (v_dst[0] + ox * d_try, v_dst[1] + oy * d_try)
        if BOUNDS[0] <= rc[0] <= BOUNDS[2] and BOUNDS[1] <= rc[1] <= BOUNDS[3]:
            if all(g.dist(rc, p) >= 28.0 for p in [v_dst, W2, dir_dst]):
                d.select_objects(rc)
                break
    return out_line


def draw_triangle(d: GSPDriver, A: Pt, B: Pt, C: Pt, color: str = "blue", weight: str = "thick") -> None:
    d.construct_segment(A, B)
    d.style(color=color, pattern="solid", weight=weight)
    d.construct_segment(B, C)
    d.construct_segment(C, A)


def construct_parallel_at_distance(
    d: GSPDriver,
    A: Pt,
    B: Pt,
    h_seg_click: Pt,
    h_len: float,
    above: bool = True,
    line_exists: bool = True,
    color: str = "green",
    pattern: str = "solid",
    weight: str = "medium",
) -> Tuple[Pt, g.Line]:
    """
    Construct the line parallel to AB at distance h_len on the requested side
    (above=True means negative y normal if A->B goes right).
    Returns (foot_shifted_point_P, parallel_Line).
    """
    l_ab = g.Line(A, B)
    ux, uy = l_ab.direction()
    # Screen coords: +y is down. Left normal of (ux, uy) is (uy, -ux) -> if ux>0, uy=0, that's (0, -1) = UP!
    nx, ny = (uy, -ux) if above else (-uy, ux)
    P = (A[0] + nx * h_len, A[1] + ny * h_len)
    P_other = (A[0] - nx * h_len, A[1] - ny * h_len)

    if not line_exists:
        d.construct_line(A, B)
    ab_click = g.lerp(A, B, 0.27)
    d.construct_perp(A, ab_click)
    perp_a = g.perp_line(A, l_ab)
    d.construct_circle_by_radius(A, h_seg_click)
    c_h = g.Circle(A, h_len)
    avoid = [A, B, P, P_other]
    c_pt = g.pick_safe_click_on_circle(c_h, avoid, bounds=BOUNDS)
    perp_pt = g.pick_safe_click_on_line(perp_a, avoid, bounds=BOUNDS)
    d.construct_intersection(c_pt, perp_pt)
    d.construct_parallel(P, ab_click)
    d.style(color=color, pattern=pattern, weight=weight)
    d.select_objects(c_pt, perp_pt, P, P_other)
    d.hide_selected()
    return (P, g.parallel_line(P, l_ab))


def construct_locus7_circle(
    d: GSPDriver,
    A: Pt,
    B: Pt,
    v_ang: Pt,
    p1_ang: Pt,
    p2_ang: Pt,
    above: bool = True,
    seg_ab_exists: bool = True,
    color: str = "green",
    pattern: str = "solid",
    weight: str = "medium",
) -> Tuple[Pt, g.Circle]:
    """
    Construct the Locus 7 circle through A and B on whose arc (on the `above`
    side of A->B) segment AB subtends the given angle (p1_ang - v_ang - p2_ang).
    Works universally for acute, right, and obtuse angles!
    Returns (center_O, Circle).
    """
    # Compute angle magnitude alpha in (0, pi)
    v1 = (p1_ang[0] - v_ang[0], p1_ang[1] - v_ang[1])
    v2 = (p2_ang[0] - v_ang[0], p2_ang[1] - v_ang[1])
    dot = v1[0] * v2[0] + v1[1] * v2[1]
    alpha = math.acos(max(-1.0, min(1.0, dot / (math.hypot(*v1) * math.hypot(*v2)))))

    # Determine orientation needed to place tangent ray AT on the OPPOSITE side of AB from the desired arc.
    # Screen coords: cross(AB, AT) > 0 puts AT on the "below" (clockwise/+y when AB goes right) side.
    # We want AT on the opposite side of `above`: i.e. want_cross > 0 if above else < 0.
    src_cross = v1[0] * v2[1] - v1[1] * v2[0]
    want_cross = 1.0 if above else -1.0
    same_orient = (src_cross * want_cross) > 0

    ray_at = copy_angle_to_ray(d, v_ang, p1_ang, p2_ang, A, B, same_orientation=same_orient, ray_dst_exists=seg_ab_exists)
    # Pick a click on the POSITIVE side of the ray close to A (minimizes angular lever-arm drift!)
    ux, uy = ray_at.direction()
    at_click = (A[0] + ux * 78.0, A[1] + uy * 78.0)
    if not (BOUNDS[0] <= at_click[0] <= BOUNDS[2] and BOUNDS[1] <= at_click[1] <= BOUNDS[3]):
        at_click = (A[0] + ux * 55.0, A[1] + uy * 55.0)

    d.construct_perp(A, at_click)
    perp_at = g.perp_line(A, ray_at)

    # Perpendicular bisector of AB using our Custom Tool!
    d.invoke_tool("Perp Bisector", A, B)
    pb_ab = g.perp_bisector(A, B)
    O = g.line_line_intersect(perp_at, pb_ab)
    avoid = [A, B, O, at_click]
    perp_pt = g.pick_safe_click_on_line(perp_at, avoid, bounds=BOUNDS)
    pb_pt = g.pick_safe_click_on_line(pb_ab, avoid, bounds=BOUNDS)
    d.construct_intersection(perp_pt, pb_pt)
    d.construct_circle(O, A)
    d.style(color=color, pattern=pattern, weight=weight)
    d.select_objects(at_click, perp_pt, pb_pt, O)
    d.hide_selected()
    return (O, g.Circle(O, g.dist(O, A)))


def construct_apollonian_circle(
    d: GSPDriver,
    A: Pt,
    B: Pt,
    p_seg_click: Pt,
    p_len: float,
    q_seg_click: Pt,
    q_len: float,
    color: str = "green",
    pattern: str = "solid",
    weight: str = "medium",
) -> Tuple[Pt, g.Circle]:
    """
    Construct the Apollonian circle {M : MA / MB = p_len / q_len} via internal
    and external division points C, D of segment AB. Assumes p_len != q_len.
    Returns (center_O, Circle).
    """
    l_ab = g.Line(A, B)
    ux, uy = l_ab.direction()
    nx, ny = (uy, -ux)  # upward normal when A->B goes right
    # Auxiliary ray from A in direction (nx, ny)
    U = (A[0] + nx * 160.0, A[1] + ny * 160.0)
    d.add_point(U)
    d.construct_ray(A, U)
    P_pt = lay_off_on_ray(d, A, U, p_seg_click, p_len, hide_ray=False, hide_dir_pt=True, ray_already_exists=True)
    ray_au_click = (A[0] + nx * (p_len + 70.0), A[1] + ny * (p_len + 70.0))

    # Line through B parallel to AU
    d.construct_parallel(B, (A[0] + nx * (p_len * 0.5), A[1] + ny * (p_len * 0.5)))
    par_b = g.Line(B, (B[0] + nx * 100.0, B[1] + ny * 100.0))
    d.construct_circle_by_radius(B, q_seg_click)
    c_q = g.Circle(B, q_len)
    Q_plus = (B[0] + nx * q_len, B[1] + ny * q_len)   # same side as P_pt -> gives external D
    Q_minus = (B[0] - nx * q_len, B[1] - ny * q_len)  # opposite side -> gives internal C
    avoid = [A, B, P_pt, Q_plus, Q_minus]
    c_q_pt = g.pick_safe_click_on_circle(c_q, avoid, bounds=BOUNDS)
    par_b_pt = g.pick_safe_click_on_line(par_b, avoid, bounds=BOUNDS)
    d.construct_intersection(c_q_pt, par_b_pt)

    # Line AB (ensure full line exists for external intersection D)
    d.construct_line(A, B)
    C = g.lerp(A, B, p_len / (p_len + q_len))
    D = g.lerp(A, B, p_len / (p_len - q_len))
    avoid2 = avoid + [C, D]

    # Pick a click strictly OUTSIDE both segment AB and segment CD so we always select line(A, B) alone!
    ab_len = g.dist(A, B)
    t_c = p_len / (p_len + q_len)
    t_d = p_len / (p_len - q_len)
    s_min = min(0.0, t_c * ab_len, t_d * ab_len)
    s_max = max(ab_len, t_c * ab_len, t_d * ab_len)
    ab_pt1 = None
    for s in [s_max + 110.0, s_min - 110.0, s_max + 190.0, s_min - 190.0, s_max + 65.0, s_min - 65.0]:
        cand = (A[0] + ux * s, A[1] + uy * s)
        if BOUNDS[0] <= cand[0] <= BOUNDS[2] and BOUNDS[1] <= cand[1] <= BOUNDS[3]:
            if all(g.dist(cand, p) >= 35.0 for p in avoid2):
                ab_pt1 = cand
                break
    if ab_pt1 is None:
        ab_pt1 = g.pick_safe_click_on_line(l_ab, avoid2, bounds=BOUNDS)

    def _safe_line_click_avoid_cq(line: g.Line) -> Pt:
        x0, y0, x1, y1 = BOUNDS
        for t in [0.5, 0.35, 0.65, 0.25, 0.75, 1.3, -0.3, 1.6, -0.6, 0.15, 0.85, 2.0, -1.0]:
            cand = line.point_at(t)
            if x0 <= cand[0] <= x1 and y0 <= cand[1] <= y1:
                if all(g.dist(cand, p) >= 35.0 for p in avoid2) and abs(g.dist(cand, B) - q_len) >= 28.0:
                    return cand
        return g.pick_safe_click_on_line(line, avoid2, bounds=BOUNDS)

    # Internal point C = (P_pt Q_minus) n (AB)
    d.construct_line(P_pt, Q_minus)
    l_int = g.Line(P_pt, Q_minus)
    lint_pt = _safe_line_click_avoid_cq(l_int)
    d.construct_intersection(lint_pt, ab_pt1)

    # External point D = (P_pt Q_plus) n (AB)
    d.construct_line(P_pt, Q_plus)
    l_ext = g.Line(P_pt, Q_plus)
    lext_pt = _safe_line_click_avoid_cq(l_ext)
    d.construct_intersection(lext_pt, ab_pt1)

    # Circle on diameter CD (select CD strictly away from A, B, O, C, D!)
    d.construct_segment(C, D)
    O = g.midpoint(C, D)
    cd_avoid = [A, B, O, C, D]
    cd_click = O
    for t_try in [0.18, 0.82, 0.34, 0.66, 0.12, 0.88, 0.42, 0.58]:
        cand = g.lerp(C, D, t_try)
        if all(g.dist(cand, p) >= 32.0 for p in cd_avoid):
            cd_click = cand
            break
    d.construct_midpoint(cd_click)
    d.construct_circle(O, C)
    d.style(color=color, pattern=pattern, weight=weight)

    # Hide all auxiliary division objects (never touch A or B!)
    to_hide = [ray_au_click, par_b_pt, c_q_pt, P_pt, Q_plus, Q_minus, lint_pt, lext_pt, ab_pt1, cd_click, O, C, D]
    d.select_objects(*to_hide)
    d.hide_selected()
    return (O, g.Circle(O, g.dist(O, C)))

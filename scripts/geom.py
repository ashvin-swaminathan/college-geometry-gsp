"""
2D Euclidean geometry helper for analytically tracking exact canvas coordinates
of objects constructed in Geometer's Sketchpad.

Every object is still genuinely constructed using GSP's native tools and menus
(so dragging any free point moves the entire figure dynamically in GSP).
This module simply tells our VNC driver the exact pixel coordinate where GSP
placed each constructed point, line, or circle so every click lands dead-center.
"""
from __future__ import annotations

import math
from dataclasses import dataclass
from typing import Optional, Tuple

Pt = Tuple[float, float]


@dataclass(frozen=True)
class Line:
    """Line through p1 and p2."""
    p1: Pt
    p2: Pt

    def point_at(self, t: float) -> Pt:
        return (
            self.p1[0] + t * (self.p2[0] - self.p1[0]),
            self.p1[1] + t * (self.p2[1] - self.p1[1]),
        )

    def direction(self) -> Pt:
        dx = self.p2[0] - self.p1[0]
        dy = self.p2[1] - self.p1[1]
        n = math.hypot(dx, dy)
        return (dx / n, dy / n)

    def normal(self) -> Pt:
        ux, uy = self.direction()
        return (-uy, ux)

    def project(self, p: Pt) -> Pt:
        return foot_of_perp(p, self)


@dataclass(frozen=True)
class Circle:
    center: Pt
    radius: float

    def point_at_angle(self, deg: float) -> Pt:
        rad = math.radians(deg)
        return (
            self.center[0] + self.radius * math.cos(rad),
            self.center[1] + self.radius * math.sin(rad),
        )


def dist(a: Pt, b: Pt) -> float:
    return math.hypot(a[0] - b[0], a[1] - b[1])


def midpoint(a: Pt, b: Pt) -> Pt:
    return ((a[0] + b[0]) / 2.0, (a[1] + b[1]) / 2.0)


def lerp(a: Pt, b: Pt, t: float) -> Pt:
    return (a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1]))


def perp_line(through: Pt, to_line: Line) -> Line:
    nx, ny = to_line.normal()
    return Line(through, (through[0] + nx * 100.0, through[1] + ny * 100.0))


def parallel_line(through: Pt, to_line: Line) -> Line:
    ux, uy = to_line.direction()
    return Line(through, (through[0] + ux * 100.0, through[1] + uy * 100.0))


def perp_bisector(a: Pt, b: Pt) -> Line:
    return perp_line(midpoint(a, b), Line(a, b))


def angle_bisector(a: Pt, vertex: Pt, b: Pt) -> Line:
    """Internal angle bisector of angle A-vertex-B."""
    da = dist(vertex, a)
    db = dist(vertex, b)
    ux = (a[0] - vertex[0]) / da + (b[0] - vertex[0]) / db
    uy = (a[1] - vertex[1]) / da + (b[1] - vertex[1]) / db
    return Line(vertex, (vertex[0] + ux * 100.0, vertex[1] + uy * 100.0))


def line_line_intersect(l1: Line, l2: Line) -> Pt:
    x1, y1 = l1.p1
    x2, y2 = l1.p2
    x3, y3 = l2.p1
    x4, y4 = l2.p2
    denom = (x1 - x2) * (y3 - y4) - (y1 - y2) * (x3 - x4)
    if abs(denom) < 1e-9:
        raise ValueError("Lines are parallel")
    px = ((x1 * y2 - y1 * x2) * (x3 - x4) - (x1 - x2) * (x3 * y4 - y3 * x4)) / denom
    py = ((x1 * y2 - y1 * x2) * (y3 - y4) - (y1 - y2) * (x3 * y4 - y3 * x4)) / denom
    return (px, py)


def line_circle_intersect(line: Line, circle: Circle) -> Tuple[Pt, Pt]:
    cx, cy = circle.center
    ux, uy = line.direction()
    fx = line.p1[0] - cx
    fy = line.p1[1] - cy
    b = 2.0 * (fx * ux + fy * uy)
    c = fx * fx + fy * fy - circle.radius * circle.radius
    disc = b * b - 4.0 * c
    if disc < -1e-6:
        raise ValueError("Line does not intersect circle")
    s = math.sqrt(max(0.0, disc))
    t1 = (-b - s) / 2.0
    t2 = (-b + s) / 2.0
    p1 = (line.p1[0] + t1 * ux, line.p1[1] + t1 * uy)
    p2 = (line.p1[0] + t2 * ux, line.p1[1] + t2 * uy)
    return (p1, p2)


def circle_circle_intersect(c1: Circle, c2: Circle) -> Tuple[Pt, Pt]:
    x1, y1 = c1.center
    x2, y2 = c2.center
    d = math.hypot(x2 - x1, y2 - y1)
    if d < 1e-9 or d > c1.radius + c2.radius + 1e-6 or d < abs(c1.radius - c2.radius) - 1e-6:
        raise ValueError("Circles do not intersect")
    a = (c1.radius**2 - c2.radius**2 + d**2) / (2.0 * d)
    h = math.sqrt(max(0.0, c1.radius**2 - a**2))
    xm = x1 + a * (x2 - x1) / d
    ym = y1 + a * (y2 - y1) / d
    rx = -(y2 - y1) * (h / d)
    ry = (x2 - x1) * (h / d)
    return ((xm + rx, ym + ry), (xm - rx, ym - ry))


def circumcircle(a: Pt, b: Pt, c: Pt) -> Circle:
    o = line_line_intersect(perp_bisector(a, b), perp_bisector(b, c))
    return Circle(o, dist(o, a))


def circumcenter(a: Pt, b: Pt, c: Pt) -> Pt:
    return circumcircle(a, b, c).center


def incircle(a: Pt, b: Pt, c: Pt) -> Circle:
    sa = dist(b, c)
    sb = dist(c, a)
    sc = dist(a, b)
    p = sa + sb + sc
    inc = ((sa * a[0] + sb * b[0] + sc * c[0]) / p, (sa * a[1] + sb * b[1] + sc * c[1]) / p)
    area2 = abs((b[0] - a[0]) * (c[1] - a[1]) - (c[0] - a[0]) * (b[1] - a[1]))
    r = area2 / p
    return Circle(inc, r)


def incenter(a: Pt, b: Pt, c: Pt) -> Pt:
    return incircle(a, b, c).center


def excenter(a: Pt, b: Pt, c: Pt) -> Pt:
    """Excenter opposite vertex a of triangle abc."""
    sa = dist(b, c)
    sb = dist(c, a)
    sc = dist(a, b)
    den = -sa + sb + sc
    return ((-sa * a[0] + sb * b[0] + sc * c[0]) / den, (-sa * a[1] + sb * b[1] + sc * c[1]) / den)


def angle_bisector_line(a: Pt, vertex: Pt, b: Pt) -> Line:
    return angle_bisector(a, vertex, b)


def circle_point_at_angle(center: Pt, radius: float, deg: float) -> Pt:
    return Circle(center, radius).point_at_angle(deg)


def add(a: Pt, b: Pt) -> Pt:
    return (a[0] + b[0], a[1] + b[1])


def sub(a: Pt, b: Pt) -> Pt:
    return (a[0] - b[0], a[1] - b[1])


def scale(a: Pt, s: float) -> Pt:
    return (a[0] * s, a[1] * s)


def unit(v: Pt) -> Pt:
    n = math.hypot(v[0], v[1])
    return (v[0] / n, v[1] / n)


def cross(a: Pt, b: Pt) -> float:
    return a[0] * b[1] - a[1] * b[0]


def orthocenter(a: Pt, b: Pt, c: Pt) -> Pt:
    return line_line_intersect(perp_line(a, Line(b, c)), perp_line(b, Line(a, c)))


def centroid(a: Pt, b: Pt, c: Pt) -> Pt:
    return ((a[0] + b[0] + c[0]) / 3.0, (a[1] + b[1] + c[1]) / 3.0)


def foot_of_perp(p: Pt, line: Line) -> Pt:
    return line_line_intersect(line, perp_line(p, line))


def nine_point_circle(a: Pt, b: Pt, c: Pt) -> Circle:
    return circumcircle(midpoint(a, b), midpoint(b, c), midpoint(c, a))


def tangent_points_from_point(p: Pt, circle: Circle) -> Tuple[Pt, Pt]:
    """Points of tangency from external point p to circle."""
    m = midpoint(p, circle.center)
    thales = Circle(m, dist(m, p))
    return circle_circle_intersect(circle, thales)


def invert_point(p: Pt, circle: Circle) -> Pt:
    cx, cy = circle.center
    dx, dy = p[0] - cx, p[1] - cy
    d2 = dx * dx + dy * dy
    scale = (circle.radius ** 2) / d2
    return (cx + dx * scale, cy + dy * scale)


def pick_safe_click_on_line(line: Line, avoid: list[Pt], min_dist: float = 35.0, bounds=(90, 90, 1200, 740)) -> Pt:
    """Find a visible point along `line` far from all points in `avoid`."""
    x0, y0, x1, y1 = bounds
    for t in [0.5, 0.35, 0.65, 0.25, 0.75, 1.3, -0.3, 1.6, -0.6, 2.0, -1.0, 0.15, 0.85]:
        pt = line.point_at(t)
        if x0 <= pt[0] <= x1 and y0 <= pt[1] <= y1:
            if all(dist(pt, a) >= min_dist for a in avoid):
                return pt
    return line.point_at(0.5)


def pick_safe_click_on_ray(origin: Pt, dir_pt: Pt, avoid: list[Pt], min_dist: float = 32.0, bounds=(90, 90, 1200, 740)) -> Pt:
    """Find a visible point strictly on the positive ray origin -> dir_pt (t > 0), far from `avoid`."""
    x0, y0, x1, y1 = bounds
    ux, uy = Line(origin, dir_pt).direction()
    base = max(dist(origin, dir_pt), 100.0)
    for frac in [0.45, 0.62, 0.30, 0.78, 0.18, 1.25, 1.55, 1.90, 0.88, 2.30]:
        d_try = base * frac
        pt = (origin[0] + ux * d_try, origin[1] + uy * d_try)
        if x0 <= pt[0] <= x1 and y0 <= pt[1] <= y1:
            if all(dist(pt, a) >= min_dist for a in avoid):
                return pt
    return lerp(origin, dir_pt, 0.5)


def pick_safe_click_on_circle(circle: Circle, avoid: list[Pt], min_dist: float = 35.0, bounds=(90, 90, 1200, 740)) -> Pt:
    """Find a visible point on `circle` far from all points in `avoid`."""
    x0, y0, x1, y1 = bounds
    for deg in range(15, 360, 20):
        pt = circle.point_at_angle(deg)
        if x0 <= pt[0] <= x1 and y0 <= pt[1] <= y1:
            if all(dist(pt, a) >= min_dist for a in avoid):
                return pt
    return circle.point_at_angle(45)

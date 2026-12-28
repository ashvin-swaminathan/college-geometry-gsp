# Chapter I: Geometric Constructions

Exercises and constructions from Nathan Altshiller-Court, *College Geometry* (2nd ed., Dover), Chapter I (pp. 1–33).

## Custom Tools Built for Chapter I+ (`tools/CollegeGeometryTools.gsp`)

Before working through the exercises, we build and save a reusable Geometer's Sketchpad Custom Tools library (installed into GSP's Tool Folder so every tool is one click away in any sketch):

1. **Perpendicular Bisector** — Given 2 points $A, B$, constructs midpoint $M$ and perpendicular bisector of $AB$.
2. **Circumcircle & Circumcenter** — Given 3 non-collinear points $A, B, C$, constructs circumcenter $O$ and circumcircle $(O, OA)$.
3. **Incircle & Incenter** — Given 3 non-collinear points $A, B, C$, constructs incenter $I$, foot $D$ of perpendicular to $BC$, and incircle $(I, ID)$.
4. **Orthocenter & Altitudes** — Given 3 points $A, B, C$, constructs the three altitudes, feet $H_a, H_b, H_c$, and orthocenter $H$.
5. **Nine-Point Circle** — Given 3 points $A, B, C$, constructs the nine-point center $N$ and the nine-point circle passing through the midpoints of sides, altitude feet, and Euler points.
6. **Tangents from Point to Circle** — Given circle center $O$, circle point $A$, and external point $P$, constructs the Thales circle on $OP$, tangent points $T_1, T_2$, and tangent lines $PT_1, PT_2$.
7. **Fourth Proportional** — Given segments $a, b, c$, constructs $x$ such that $a : b = c : x$.
8. **Mean Proportional** — Given segments $a, b$, constructs $x = \sqrt{ab}$ via the semicircle altitude construction.

## Section A: Preliminaries (§2, pp. 1–2)

### Basic Constructions (§2) — Complete (9/9)
- [x] Divide a given segment into $n$ (= 5) equal parts (`secA_bc01_divide_equal_parts.gsp`)
- [x] Divide a given segment in a given ratio (i) internally; (ii) externally (`secA_bc02_divide_ratio_int_ext.gsp`)
- [x] Fourth proportional to three given segments (`secA_bc03_fourth_proportional.gsp`)
- [x] Mean proportional to two given segments (`secA_bc04_mean_proportional.gsp`)
- [x] Square equivalent to a given (i) rectangle; (ii) triangle (`secA_bc05_square_equiv_rect.gsp`)
- [x] Square equivalent to the sum of two or more given squares (`secA_bc06_sum_of_squares.gsp`)
- [x] Two segments given their sum and difference (`secA_bc07_sum_and_difference.gsp`)
- [x] Tangents from a given point to a given circle (`secA_bc08_tangents_and_polar.gsp`)
- [x] Internal and external common tangents of two given circles (`secA_bc09_common_tangents.gsp`)

### Section A Exercises (p. 2)
Construct a triangle, given:
1. $a, b, c$
2. $a, b, C$
3. $a, B, C$
4. $a, h_a, B$
5. [x] $a, b, m_a$ (`secA_ex05_triangle_a_b_ma.gsp`)
6. $a, B, t_b$
7. $A, h_a, t_a$

Construct a right triangle ($\angle A = 90^\circ$), given:
8. $a, B$
9. $b, C$
10. $a, b$
11. $b, c$

Construct a parallelogram $ABCD$, given:
12. $AB, BC, AC$
13. $AB, AC, B$
14. $AB, BD, \angle ABD$

Construct a quadrilateral $ABCD$, given:
15. $A, B, C, AB, AD$
16. $AB, BC, CD, B, C$
17. $A, B, C, AD, CD$

Additional Section A constructions:
18. Circle of given radius tangent at a given point to a given (i) line; (ii) circle
19. Circle through two given points (i) of given radius; (ii) center on a given line
20. Tangent to a given circle having a given direction
21. Divide a segment internally and externally in ratio $p^2 : q^2$
22. Right triangle given hypotenuse and ratio of squares of legs
23. Given $a, p, q$, construct $x$ with $x^2 : a^2 = p : q$
24. Equilateral triangle equivalent to a given triangle

## Completed Chapter I Highlights (Sections B, C, Supplementary & Review)
- [x] **Section B, Ex. 6 (p. 10):** Circle centered at $P$ bisecting a given circle $(O, A)$ (`secB_ex06_bisecting_circle.gsp`).
- [x] **Section B, Ex. 14 (p. 11):** Construct $\triangle ABC$ given $h_a$ and sub-triangle circumradii $R_1, R_2$ (`secB_ex14_altitude_two_circumradii.gsp`).
- [x] **Section C (Loci), Ex. 3 (p. 20):** Construct $\triangle ABC$ given $a, h_a, m_a$ (`secC_ex03_triangle_a_ha_ma.gsp`).
- [x] **Supplementary Ex. 9(i) (p. 28):** Equal chords through an intersection of two circles (`supp_ex09_equal_chords.gsp`).
- [x] **Review Ex. 29 (p. 30):** Van Schooten's Theorem: $PA = PB + PC$ for equilateral $\triangle ABC$ (`rev_ex29_van_schooten.gsp`).
- [x] **Review Ex. 44 (p. 31):** Circle touching $AB$ at $B$ through incenter $I$ meets $AC$ in $H, K$; prove $IC$ bisects $\angle HIK$ (`rev_ex44_incenter_circle.gsp`).
- [x] **Review Ex. 47 (p. 31):** Perpendicular bisectors of $AC, AB$ meet $AB, AC$ in $P, Q$; prove $B, C, P, Q, O$ are concyclic (`rev_ex47_concyclic_BCPQO.gsp`).
- [x] **Review Ex. 59 (p. 32, Locus):** Fixed $A, B, C, D$ on $(O)$, variable $P$, $PC \cap (O) = Q$, $PD \cap (O) = R$; locus of second intersection $S$ of $(PQB)$ and $(PRA)$ (`rev_ex59_olympiad_locus.gsp`).

# Chapter I, Section A — Basic Constructions & Exercises (§2, pp. 1–2)

## Basic Constructions (§2, pp. 1–2)

1. **BC-01: Divide a segment into $n$ (= 5) equal parts** ([sketch](../../sketches/ch01/secA_bc01_divide_equal_parts.gsp) · [video](../../videos/ch01_secA_bc01_divide_equal_parts.mp4))
   - Draw an auxiliary ray from $A$, lay off 5 equal consecutive steps $AP_1 = P_1P_2 = \dots = P_4P_5$, connect $P_5B$, and draw parallels through $P_1, \dots, P_4$ to $P_5B$ meeting $AB$ at the 4 division points.
2. **BC-02: Divide a segment in ratio $p:q$ internally and externally** ([sketch](../../sketches/ch01/secA_bc02_divide_ratio_int_ext.gsp) · [video](../../videos/ch01_secA_bc02_divide_ratio_int_ext.mp4))
   - Draw parallel lines through $A$ and $B$, lay off $AP = p$ on one and $BQ_{\text{int}} = BQ_{\text{ext}} = q$ on opposite sides of $B$ on the other; lines $PQ_{\text{int}}$ and $PQ_{\text{ext}}$ cut line $AB$ at the internal and external division points $M, N$.
3. **BC-03: Fourth proportional $x = bc/a$ to segments $a, b, c$** ([sketch](../../sketches/ch01/secA_bc03_fourth_proportional.gsp) · [video](../../videos/ch01_secA_bc03_fourth_proportional.mp4))
   - On two rays from $O$, lay off $OA = a, OB = b$ on the first and $OC = c$ on the second; the parallel through $B$ to $AC$ meets the second ray at $D$ with $OD = bc/a$.
4. **BC-04: Mean proportional $x = \sqrt{ab}$ to segments $a, b$** ([sketch](../../sketches/ch01/secA_bc04_mean_proportional.gsp) · [video](../../videos/ch01_secA_bc04_mean_proportional.mp4))
   - Lay off $AB = a$ and $BC = b$ consecutively on a line, construct the semicircle on diameter $AC$, and erect the perpendicular at $B$ meeting the semicircle at $D$; then $BD = \sqrt{ab}$.
5. **BC-05: Square equivalent to a given rectangle (and triangle)** ([sketch](../../sketches/ch01/secA_bc05_square_equiv_rect.gsp) · [video](../../videos/ch01_secA_bc05_square_equiv_rect.mp4))
   - For rectangle $ABCD$ ($w \times h$), extend $AB$ by $BE = h$, construct the semicircle on $AE$ meeting $BC$ extended at $F$, and erect square $BFHG$ of side $BF = \sqrt{wh}$. (For a triangle of base $a$ and altitude $h$, take $w = a, h' = h/2$.)
6. **BC-06: Square equivalent to the sum of three given squares** ([sketch](../../sketches/ch01/secA_bc06_sum_of_squares.gsp) · [video](../../videos/ch01_secA_bc06_sum_of_squares.mp4))
   - Chain right triangles: $OA = a$, $AB = b \perp OA$ ($OB = \sqrt{a^2+b^2}$), $BC = c \perp OB$ ($OC = \sqrt{a^2+b^2+c^2}$), and erect square $OCDE$ on side $OC$.
7. **BC-07: Two segments given their sum $s$ and difference $d$** ([sketch](../../sketches/ch01/secA_bc07_sum_and_difference.gsp) · [video](../../videos/ch01_secA_bc07_sum_and_difference.mp4))
   - Lay off $AB = s$ and $AC = d$ along $AB$; midpoint $M$ of $CB$ yields $AM = (s+d)/2$ and $MB = (s-d)/2$.
8. **BC-08: Tangents from an external point $P$ to a circle $(O, A)$** ([sketch](../../sketches/ch01/secA_bc08_tangents_and_polar.gsp) · [video](../../videos/ch01_secA_bc08_tangents_and_polar.mp4))
   - Intersect the Thales circle on diameter $OP$ with $(O, A)$ at $T_1, T_2$ (automated via our `Tangents (Pt to Circle)` Custom Tool; also shows polar chord $T_1T_2$ and inverse point $P'$).
9. **BC-09: External and internal common tangents of two circles** ([sketch](../../sketches/ch01/secA_bc09_common_tangents.gsp) · [video](../../videos/ch01_secA_bc09_common_tangents.mp4))
   - Apply our `Tangents (Pt to Circle)` Custom Tool from $O_2$ to auxiliary circles $(O_1, R_1 - R_2)$ (external) and $(O_1, R_1 + R_2)$ (internal), then shift each tangent radially by $R_2$ via parallels through the contact points on $(O_1, R_1)$.

---

## Section A Exercises (p. 2)

1. **Ex. A.1** ($a, b, c$) — Lay off $BC = a$, intersect $(B, c)$ and $(C, b)$ at $A$.
2. **Ex. A.2** ($a, b, C$) — Lay off $BC = a$, copy $\angle C$ at $C$, lay off $CA = b$.
3. **Ex. A.3** ($a, B, C$) — Lay off $BC = a$, copy $\angle B$ at $B$ and $\angle C$ at $C$; rays meet at $A$.
4. **Ex. A.4** ($a, h_a, B$) — Lay off $BC = a$, draw parallel to $BC$ at distance $h_a$, copy $\angle B$ at $B$; ray meets parallel at $A$.
5. **Ex. A.5** ($a, b, m_a$) — Lay off $BC = a$, find midpoint $M_a$, intersect $(C, b)$ and $(M_a, m_a)$ at $A$.
6. **Ex. A.6** ($a, B, t_b$) — Lay off $BC = a$, copy $\angle B$ at $B$, bisect $\angle B$ and lay off $BT_b = t_b$; line $CT_b$ meets the other side of $\angle B$ at $A$.
7. **Ex. A.7** ($A, h_a, t_a$) — Erect altitude $DA = h_a$ on base line $\ell$, intersect $(A, t_a)$ with $\ell$ at $T$, and copy $\angle A/2$ on both sides of $AT$ to meet $\ell$ at $B, C$.
8. **Ex. A.8** (Right $\triangle$, $a, B$) — Thales circle on hypotenuse $BC = a$, copy $\angle B$ at $B$ to meet circle at $A$.
9. **Ex. A.9** (Right $\triangle$, $b, C$) — Lay off $AC = b$, erect perpendicular at $A$, copy $\angle C$ at $C$ to meet perpendicular at $B$.
10. **Ex. A.10** (Right $\triangle$, $a, b$) — Thales circle on hypotenuse $BC = a$ intersected with $(C, b)$ at $A$.
11. **Ex. A.11** (Right $\triangle$, $b, c$) — Lay off $AC = b$, erect perpendicular at $A$, lay off $AB = c$.
12. **Ex. A.12** (Parallelogram, $AB, BC, AC$) — Construct $\triangle ABC$ (SSS), complete $D$ via parallels.
13. **Ex. A.13** (Parallelogram, $AB, AC, B$) — Lay off $AB$, copy $\angle B$ at $B$, intersect ray with $(A, AC)$ at $C$, complete $D$ via parallels.
14. **Ex. A.14** (Parallelogram, $AB, BD, \angle ABD$) — Lay off $AB$, copy $\angle ABD$ at $B$, lay off diagonal $BD$ to get $D$, complete $C$ via parallels to $AB$ and $AD$.
15. **Ex. A.15** (Quadrilateral, $A, B, C, AB, AD$) — Lay off $AB$, construct $AD$ at $\angle A$, ray $BX$ at $\angle B$, copy $\angle C$ at auxiliary $C' \in BX$, and draw parallel through $D$ meeting $BX$ at $C$.
16. **Ex. A.16** (Quadrilateral, $AB, BC, CD, B, C$) — Lay off $BC$, copy $\angle B$ and lay off $BA$, copy $\angle C$ and lay off $CD$.
17. **Ex. A.17** (Quadrilateral, $A, B, C, AD, CD$) — Lay off $AD$ along ray at $\angle A$ from $AX$, use auxiliary $B' \in AX$ and $C'$ to transfer the direction of $CD$, lay off $DC$, and draw parallel through $C$ to locate $B \in AX$.
18. **Ex. A.18** (Tangent circle of radius $r$ at $T$ to line / circle) — Lay off $r$ on the normal at $T$ (perpendicular to the line, or line $OT$ for the circle).
19. **Ex. A.19** (Circle through $A, B$ of radius $r$ / center on $\ell$) — Intersect $(A, r) \cap (B, r)$, or intersect $\operatorname{PerpBisector}(A, B)$ with $\ell$.
20. **Ex. A.20** (Tangent to $(O, A)$ parallel to direction $d$) — Perpendicular through $O$ to $d$ meets $(O, A)$ at $T_1, T_2$; parallels to $d$ through $T_1, T_2$.
21. **Ex. A.21** (Divide $AB$ in ratio $p^2:q^2$) — Build right $\triangle XYZ$ with legs $p, q$, drop altitude $ZH$ so $YH:HX = p^2:q^2$, then apply BC-02.
22. **Ex. A.22** (Right $\triangle$ given hypotenuse $a$ and ratio $p:q$ of leg squares) — Divide hypotenuse $BC = a$ internally in ratio $p:q$ at $D$, erect perpendicular at $D$ to meet Thales circle at $A$.
23. **Ex. A.23** ($x^2:a^2 = p:q$) — Construct fourth proportional $y = ap/q$ (BC-03), then mean proportional $x = \sqrt{ay}$ (BC-04).
24. **Ex. A.24** (Equilateral triangle equivalent to $\triangle ABC$) — Draw $60^\circ$ ray $BD$ from $B$ meeting parallel through $A$ to $BC$ at $E$ (so $BE = \frac{2}{\sqrt{3}}h_a$), construct mean proportional $s = \sqrt{BC \cdot BE}$, and erect equilateral $\triangle QST$ of side $s$.

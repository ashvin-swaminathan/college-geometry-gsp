# Chapter I — Batch 2: Constructions & Synthetic Proofs

## Ch. I, §2, Basic Construction 8 (p. 2) — Tangents from $P$ to $(O, A)$, Polar Chord & Inverse Point
- **Sketch:** [`sketches/ch01/secA_bc08_tangents_and_polar.gsp`](../../sketches/ch01/secA_bc08_tangents_and_polar.gsp)
- **Video:** [`videos/ch01_secA_bc08_tangents_and_polar.mp4`](../../videos/ch01_secA_bc08_tangents_and_polar.mp4)
- **Custom Tools used:** `Tangents (Pt to Circle)` and `Inverse Point`.
- **Geometry:** The Thales circle on diameter $OP$ meets $(O, A)$ at the tangent points $T_1, T_2$ ($\angle OT_1P = \angle OT_2P = 90^\circ$). The chord of contact $T_1T_2$ (the polar of $P$) is perpendicular to $OP$ and meets $OP$ at $P'$ with $OP \cdot OP' = OT_1^2 = R^2$ (since $\triangle OT_1P' \sim \triangle OPT_1$), so $P'$ is the inverse of $P$ in $(O, A)$.

## Ch. I, §10, Exercise 14 (p. 11) — Construct $\triangle ABC$ given $h_a, R_1, R_2$
- **Sketch:** [`sketches/ch01/secB_ex14_altitude_two_circumradii.gsp`](../../sketches/ch01/secB_ex14_altitude_two_circumradii.gsp)
- **Video:** [`videos/ch01_secB_ex14_altitude_two_circumradii.mp4`](../../videos/ch01_secB_ex14_altitude_two_circumradii.mp4)
- **Custom Tools used:** `Circumcircle` (applied to both right sub-triangles $\triangle ADB$ and $\triangle ADC$ for live visual verification).
- **Proof:** Let $AD = h_a \perp BC$. The right sub-triangles $\triangle ADB$ and $\triangle ADC$ have hypotenuses $c = AB = 2R_1$ and $b = AC = 2R_2$. Laying off $DA = h_a$ perpendicular to base line $\ell$ and intersecting $(A, 2R_1)$ and $(A, 2R_2)$ with $\ell$ produces $B$ and $C$ (valid iff $2R_1 \ge h_a$ and $2R_2 \ge h_a$).

## Ch. I, §14 (Geometric Loci), Exercise 3 (p. 20) — Construct $\triangle ABC$ given $a, h_a, m_a$
- **Sketch:** [`sketches/ch01/secC_ex03_triangle_a_ha_ma.gsp`](../../sketches/ch01/secC_ex03_triangle_a_ha_ma.gsp)
- **Video:** [`videos/ch01_secC_ex03_triangle_a_ha_ma.mp4`](../../videos/ch01_secC_ex03_triangle_a_ha_ma.mp4)
- **Method of Loci:**
  1. Lay off base $BC = a$ and find its midpoint $M_a$.
  2. **Locus 1:** The line parallel to $BC$ at distance $h_a$ contains vertex $A$.
  3. **Locus 2:** The circle $(M_a, m_a)$ contains vertex $A$.
  4. Vertex $A$ is an intersection of Locus 1 and Locus 2 (possible iff $m_a \ge h_a$).

## Ch. I, Supplementary Exercise 9(i) (p. 28) — Equal Chords Through Intersection $P$ of Two Circles
- **Sketch:** [`sketches/ch01/supp_ex09_equal_chords.gsp`](../../sketches/ch01/supp_ex09_equal_chords.gsp)
- **Video:** [`videos/ch01_supp_ex09_equal_chords.mp4`](../../videos/ch01_supp_ex09_equal_chords.mp4)
- **Problem:** Through a point of intersection $P$ of two circles $(O_1), (O_2)$, draw a line $\ell$ such that the chords $PX$ and $PY$ intercepted by the two circles are equal.
- **Construction & Proof:**
  1. Connect centers $O_1O_2$ and construct midpoint $M$ of $O_1O_2$.
  2. Draw $\ell \perp PM$ at $P$.
  3. Let $M_1, M_2$ be the projections of $O_1, O_2$ onto $\ell$. Since $O_1M_1 \parallel PM \parallel O_2M_2$ and $M$ is the midpoint of $O_1O_2$, $P$ is the midpoint of $M_1M_2$, so $PM_1 = PM_2$.
  4. Since $M_1, M_2$ are the midpoints of chords $PX, PY$, we have $PX = 2 PM_1 = 2 PM_2 = PY$. $\blacksquare$

## Ch. I, Review Exercise 29 (p. 30) — Van Schooten's Theorem
- **Sketch:** [`sketches/ch01/rev_ex29_van_schooten.gsp`](../../sketches/ch01/rev_ex29_van_schooten.gsp)
- **Video:** [`videos/ch01_rev_ex29_van_schooten.mp4`](../../videos/ch01_rev_ex29_van_schooten.mp4)
- **Custom Tools used:** `Circumcircle`.
- **Theorem:** If $P$ lies on minor arc $BC$ of the circumcircle of equilateral $\triangle ABC$, then $PA = PB + PC$.
- **Proof:** Mark $D$ on segment $PA$ with $PD = PB$ (intersection of $(P, B)$ with $PA$). Since $\angle BPA = \angle BCA = 60^\circ$, $\triangle PBD$ is equilateral, so $BD = PB$ and $\angle ABD = 60^\circ - \angle DBC = \angle CBP$. With $AB = CB$, we get $\triangle ABD \cong \triangle CBP$ (SAS), hence $AD = CP$, and therefore $PA = PD + DA = PB + PC$. $\blacksquare$

## Ch. I, Review Exercise 44 (p. 31) — Circle Touching $AB$ at $B$ Through Incenter $I$
- **Sketch:** [`sketches/ch01/rev_ex44_incenter_circle.gsp`](../../sketches/ch01/rev_ex44_incenter_circle.gsp)
- **Video:** [`videos/ch01_rev_ex44_incenter_circle.mp4`](../../videos/ch01_rev_ex44_incenter_circle.mp4)
- **Custom Tools used:** `Incircle` and `Perp Bisector`.
- **Theorem:** A circle $\omega$ touching $AB$ at $B$ and passing through the incenter $I$ of $\triangle ABC$ meets $AC$ in $H, K$. Then $IC$ bisects $\angle HIK$.
- **Proof:**
  1. Let $O'$ be the center of $\omega$, and let $M$ be the midpoint of arc $HK$ of $\omega$ (so $O'M \perp AC$).
  2. Since $O'B \perp AB$ and $O'M \perp AC$, the angle between radii $O'B$ and $O'M$ satisfies $\measuredangle (O'B, O'M) = \measuredangle (AB, AC) = A$ (giving $\angle BO'M = 180^\circ - A$).
  3. Since $\omega$ is tangent to $AB$ at $B$ and $BI$ bisects $\angle B$, the tangent-chord angle is $\angle ABI = \frac{B}{2}$, so the central angle is $\angle BO'I = 2 \cdot \frac{B}{2} = B$.
  4. Hence in isosceles $\triangle O'IM$ ($O'I = O'M$), the apex angle is $\angle IO'M = (180^\circ - A) - B = C$, so $\angle O'MI = 90^\circ - \frac{C}{2}$. Because $O'M \perp AC$, line $IM$ meets $AC$ at angle $90^\circ - \angle O'MI = \frac{C}{2} = \angle ICA$.
  5. Therefore line $IM$ coincides with $IC$. Since $M$ is the midpoint of arc $HK$ of $\omega$, $IC = IM$ bisects $\angle HIK$. $\blacksquare$

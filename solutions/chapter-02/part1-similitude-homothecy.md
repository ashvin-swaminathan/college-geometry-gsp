# Chapter II — Similitude and Homothecy (Part 1: Proofs & Constructions)

## Ch. II, §31, Exercise 6 (p. 37) — Construct $\triangle ABC$ given $a:b:c$ and Circumradius $R$
- **Sketch:** [`sketches/ch02/s31_ex06_triangle_ratio_R.gsp`](../../sketches/ch02/s31_ex06_triangle_ratio_R.gsp)
- **Video:** [`videos/ch02_s31_ex06_triangle_ratio_R.mp4`](../../videos/ch02_s31_ex06_triangle_ratio_R.mp4)
- **Custom Tools used:** `Circumcircle`.
- **Method of Similitude:**
  1. Construct an auxiliary triangle $\triangle A_0B_0C_0$ whose sides are the three given ratio segments $a_0, b_0, c_0$.
  2. Invoke our `Circumcircle` Custom Tool on $(A_0, B_0, C_0)$ to find its circumcenter $O$.
  3. Construct the target circle $(O, R)$ and extend rays $OA_0, OB_0, OC_0$ to meet $(O, R)$ at $A, B, C$.
  4. By homothecy centered at $O$ of ratio $R / R_0$, $\triangle ABC \sim \triangle A_0B_0C_0$ with circumradius $R$. $\blacksquare$

## Ch. II, §44, Exercise 5 (p. 43) — Line Through $P$ and Inaccessible Intersection of Two Lines
- **Sketch:** [`sketches/ch02/s44_ex05_inaccessible_intersection.gsp`](../../sketches/ch02/s44_ex05_inaccessible_intersection.gsp)
- **Video:** [`videos/ch02_s44_ex05_inaccessible_intersection.mp4`](../../videos/ch02_s44_ex05_inaccessible_intersection.mp4)
- **Construction & Proof:**
  1. Pick arbitrary $Q \in \ell_1$, $R \in \ell_2$ to form $\triangle PQR$.
  2. Pick another point $Q' \in \ell_1$, draw $Q'R' \parallel QR$ meeting $\ell_2$ at $R'$, and draw $Q'P' \parallel QP$ and $R'P' \parallel RP$ meeting at $P'$.
  3. Triangles $\triangle PQR$ and $\triangle P'Q'R'$ have corresponding sides parallel, so they are homothetic with homothetic center $S = (QQ', RR') = (\ell_1, \ell_2)$.
  4. Hence line $PP'$ passes directly through the inaccessible intersection $S = (\ell_1, \ell_2)$. $\blacksquare$

## Ch. II, §46, Exercise 3 (p. 45) — Inscribe a Square in a Given Triangle $\triangle ABC$
- **Sketch:** [`sketches/ch02/s46_ex03_inscribed_square_homothecy.gsp`](../../sketches/ch02/s46_ex03_inscribed_square_homothecy.gsp)
- **Video:** [`videos/ch02_s46_ex03_inscribed_square_homothecy.mp4`](../../videos/ch02_s46_ex03_inscribed_square_homothecy.mp4)
- **Construction & Proof (Homothecy from $B$):**
  1. Pick any point $G' \in AB$, drop $G'D' \perp BC$, and erect auxiliary square $D'E'F'G'$ with $D', E' \in BC$.
  2. Ray $BF'$ meets side $AC$ at $F$.
  3. Drop $FE \perp BC$, draw $FG \parallel BC$ meeting $AB$ at $G$, and drop $GD \perp BC$.
  4. Under the homothecy centered at $B$ sending $F' \mapsto F$, square $D'E'F'G'$ maps to square $DEFG$ inscribed in $\triangle ABC$. $\blacksquare$

## Ch. II, §50, Exercise 1 (p. 49) — Chord Through $P \in (O)$ Bisected by Given Chord $AB$
- **Sketch:** [`sketches/ch02/s50_ex01_chord_bisected_by_chord.gsp`](../../sketches/ch02/s50_ex01_chord_bisected_by_chord.gsp)
- **Video:** [`videos/ch02_s50_ex01_chord_bisected_by_chord.mp4`](../../videos/ch02_s50_ex01_chord_bisected_by_chord.mp4)
- **Construction & Proof:**
  1. The midpoint $M$ of any chord $PQ$ from $P$ is the image of $Q \in (O)$ under homothecy $H(P, \frac{1}{2})$.
  2. Therefore the locus of chord midpoints is the circle with diameter $OP$ (centered at $M_0 = \operatorname{mid}(O, P)$ through $P$).
  3. Intersecting this homothetic circle with chord $AB$ yields midpoint $M_1$; reflecting $P$ across $M_1$ yields $Q \in (O)$ with $PQ$ bisected by $AB$. $\blacksquare$

## Ch. II, Supplementary Exercise 2 (p. 52) — Circumcenters of a Rhombus
- **Sketch:** [`sketches/ch02/supp_ex02_rhombus_circumcenters.gsp`](../../sketches/ch02/supp_ex02_rhombus_circumcenters.gsp)
- **Video:** [`videos/ch02_supp_ex02_rhombus_circumcenters.mp4`](../../videos/ch02_supp_ex02_rhombus_circumcenters.mp4)
- **Custom Tools used:** `Circumcircle` (invoked 4 times on $\triangle BCD, \triangle CDA, \triangle DAB, \triangle ABC$).
- **Theorem:** If $ABCD$ is a rhombus and $P, Q, R, S$ are the circumcenters of $\triangle BCD, \triangle CDA, \triangle DAB, \triangle ABC$, then the midpoints $M_1, M_2, M_3, M_4$ of $AP, BQ, CR, DS$ form a rhombus similar to $ABCD$.
- **Proof:** Let $O$ be the center of rhombus $ABCD$ with diagonals $AC = 2u, BD = 2v$ along the $x$- and $y$-axes (so $A=(-u, 0), B=(0, v), C=(u, 0), D=(0, -v)$).
  1. By symmetry, $P, R$ lie on the $x$-axis and $Q, S$ on the $y$-axis.
  2. In $\triangle BCD$, $PB = PC \implies (u - x_P)^2 = x_P^2 + v^2 \implies x_P = \frac{u^2 - v^2}{2u}$ (and $x_R = -\frac{u^2 - v^2}{2u}$). In $\triangle CDA$, $QC = QD \implies u^2 + y_Q^2 = (y_Q + v)^2 \implies y_Q = \frac{u^2 - v^2}{2v}$ (and $y_S = -\frac{u^2 - v^2}{2v}$).
  3. Thus the midpoints of $AP, BQ, CR, DS$ have coordinates:
     $$M_1 = \left(-\frac{u^2 + v^2}{4u}, 0\right), \quad M_3 = \left(\frac{u^2 + v^2}{4u}, 0\right), \quad M_2 = \left(0, \frac{u^2 + v^2}{4v}\right), \quad M_4 = \left(0, -\frac{u^2 + v^2}{4v}\right).$$
  4. Comparing the half-diagonals of $M_1M_2M_3M_4$ to $ABCD$:
     $$\frac{OM_1}{OM_2} = \frac{(u^2 + v^2)/(4u)}{(u^2 + v^2)/(4v)} = \frac{v}{u} = \frac{OB}{OA}!$$
     Hence $M_1M_2M_3M_4$ is a rhombus whose diagonal ratio equals that of $ABCD$ (rotated by $90^\circ$), so $M_1M_2M_3M_4 \sim ABCD$! $\blacksquare$

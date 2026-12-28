# Chapter I, Section B — General Method of Solution (§10, pp. 10–11)

Complete constructions and synthetic proofs for all 14 exercises in Chapter I, Section B.

1. **Ex. B.1** ([sketch](../../sketches/ch01/secB_ex01_equal_angles_line.gsp) · [video](../../videos/ch01_secB_ex01_equal_angles_line.mp4)) — *Line through $P$ making equal angles with sides of $\angle AOB$.*
   - Construct the internal bisector of $\angle AOB$; the line through $P$ perpendicular to this bisector forms an isosceles triangle with the sides of $\angle AOB$, hence makes equal angles with both sides.
2. **Ex. B.2** ([sketch](../../sketches/ch01/secB_ex02_parallel_intercept.gsp) · [video](../../videos/ch01_secB_ex02_parallel_intercept.mp4)) — *Line through $P$ on which parallels $\ell_1, \ell_2$ intercept length $d$.*
   - Choose any $A \in \ell_1$, intersect $(A, d)$ with $\ell_2$ at $B_1, B_2$, and draw parallels through $P$ to $AB_1, AB_2$. By parallelogram opposite sides, both lines intercept length $d$.
3. **Ex. B.3** ([sketch](../../sketches/ch01/secB_ex03_equal_chords_angle.gsp) · [video](../../videos/ch01_secB_ex03_equal_chords_angle.mp4)) — *Equal chords $PX, PY$ through intersection $P$ of equal circles $(O_1), (O_2)$ forming angle $\alpha$.*
   - Rotate $(O_1)$ about $P$ through angle $\alpha$ to $(O_1', P)$; its second intersection $Y$ with $(O_2)$ gives chord $PY$, and rotating $Y$ back by $-\alpha$ (via $(P, Y) \cap (O_1)$) yields $X$ with $PX = PY$ and $\angle XPY = \alpha$.
4. **Ex. B.4** ([sketch](../../sketches/ch01/secB_ex04_chord_twice_dist.gsp) · [video](../../videos/ch01_secB_ex04_chord_twice_dist.mp4)) — *Chord through $P \in (O, P)$ twice as long as its distance from $O$.*
   - If chord $PK = 2 \cdot OM$, then $PM = OM$, so right $\triangle OMP$ is isosceles ($\angle OPM = 45^\circ$, $\angle POK = 90^\circ$). Erect the perpendicular to $OP$ at $O$ meeting $(O, P)$ at $K_1, K_2$; chords $PK_1, PK_2$ are the two solutions.
5. **Ex. B.5** ([sketch](../../sketches/ch01/secB_ex05_tangent_equals_radius.gsp) · [video](../../videos/ch01_secB_ex05_tangent_equals_radius.mp4)) — *Point $P$ on produced diameter of $(O, R)$ with tangents $PT = R$.*
   - In right $\triangle OTP$, $OT = PT = R \implies OP = R\sqrt{2}$. Erect $OK \perp OA$ ($K \in (O, A)$) so $AK = R\sqrt{2}$, lay off $OP = AK$ along line $OA$, and verify with our `Tangents (Pt to Circle)` Custom Tool.
6. **Ex. B.6** ([sketch](../../sketches/ch01/secB_ex06_bisecting_circle.gsp) · [video](../../videos/ch01_secB_ex06_bisecting_circle.mp4)) — *Circle centered at $P$ bisecting $(O, A)$.*
   - Draw diameter $D_1D_2 \perp OP$ in $(O, A)$; circle $(P, D_1)$ passes through both $D_1$ and $D_2$.
7. **Ex. B.7** ([sketch](../../sketches/ch01/secB_ex07_common_chord_parallel.gsp) · [video](../../videos/ch01_secB_ex07_common_chord_parallel.mp4)) — *Circle through $A, B$ whose common chord with $(O, R)$ is parallel to line $d$.*
   - The center $O'$ lies on the perpendicular bisector of $AB$ (via our `Perp Bisector` tool) AND on the perpendicular from $O$ to $d$ (since line of centers $\perp$ common chord).
8. **Ex. B.8** ([sketch](../../sketches/ch01/secB_ex08_parallelogram_three_midpoints.gsp) · [video](../../videos/ch01_secB_ex08_parallelogram_three_midpoints.mp4)) — *Parallelogram with three side midpoints $M_1, M_2, M_3$.*
   - Center $O = \operatorname{mid}(M_1M_3)$, fourth midpoint $M_4 = \operatorname{reflect}(M_2, O)$; sides lie on parallels to $M_1M_3$ through $M_2, M_4$ and parallels to $M_2M_4$ through $M_1, M_3$.
9. **Ex. B.9** ([sketch](../../sketches/ch01/secB_ex09_equidistant_hyp_vertex.gsp) · [video](../../videos/ch01_secB_ex09_equidistant_hyp_vertex.mp4)) — *Point $P$ on leg $AB$ of right $\triangle ABC$ ($\angle A = 90^\circ$) equidistant from hypotenuse $BC$ and vertex $A$.*
   - Since $PA \perp AC$, $P$ is equidistant from $AC$ and $BC$, so $P$ is the intersection of the internal bisector of $\angle C$ with leg $AB$.
10. **Ex. B.10(i)** ([sketch](../../sketches/ch01/secB_ex10_equal_circles_tangent_P.gsp) · [video](../../videos/ch01_secB_ex10_equal_circles_tangent_P.mp4)) — *Equal circles centered at $O_1, O_2$ with a common tangent through $P$.*
    - External common tangent through $P$ is parallel to $O_1O_2$; internal common tangent passes through $P$ and midpoint $M$ of $O_1O_2$. In each case the common radius is the distance from $O_1$ to that tangent line.
11. **Ex. B.11** ([sketch](../../sketches/ch01/secB_ex11_equal_chords_equal_circles.gsp) · [video](../../videos/ch01_secB_ex11_equal_chords_equal_circles.mp4)) — *Line through $P$ on which equal circles $(O_1), (O_2)$ intercept equal chords.*
    - Equal chords in equal circles are equidistant from the centers, giving both the line through $P$ parallel to $O_1O_2$ and the line $PM$ through midpoint $M$ of $O_1O_2$.
12. **Ex. B.12** ([sketch](../../sketches/ch01/secB_ex12_tangent_between_parallels.gsp) · [video](../../videos/ch01_secB_ex12_tangent_between_parallels.mp4)) — *Tangent to $(O)$ between parallels $\ell_1, \ell_2$ intercepting length $d$.*
    - Determine the required chord direction $AB$ using $A \in \ell_1$, $B \in (A, d) \cap \ell_2$, then draw tangents to $(O)$ parallel to $AB$.
13. **Ex. B.13** ([sketch](../../sketches/ch01/secB_ex13_right_tri_hyp_mid_dist.gsp) · [video](../../videos/ch01_secB_ex13_right_tri_hyp_mid_dist.mp4)) — *Right triangle given hypotenuse $a$ and distance $d$ from midpoint $M$ of hypotenuse to one leg.*
    - By the midsegment theorem, the opposite leg has length $c = 2d$; intersect the Thales circle on diameter $BC = a$ with $(B, 2d)$ to locate $A$.
14. **Ex. B.14** ([sketch](../../sketches/ch01/secB_ex14_altitude_two_circumradii.gsp) · [video](../../videos/ch01_secB_ex14_altitude_two_circumradii.mp4)) — *Triangle given altitude $h_a$ and sub-triangle circumradii $R_1, R_2$.*
    - The sub-triangles $\triangle ADB, \triangle ADC$ are right-angled at $D$, so $c = 2R_1$ and $b = 2R_2$; intersect $(A, 2R_1)$ and $(A, 2R_2)$ with the base line at distance $h_a$ from $A$.

# Chapter I, Section D — Indirect Elements (§§16–22, pp. 21–27)

Complete constructions and auxiliary-triangle analyses for all **30 exercises** in Chapter I, Section D (Method of Auxiliary Figures for perimeters, sums/differences of sides, and sums/differences of altitudes).

---

## §16 Perimeter $2p = a + b + c$ (p. 23) — Complete (2/2)

*Core auxiliary triangle $\triangle AB'C'$:* Lay off $B'C' = 2p$ with $B'B = c$ and $CC' = b$, so $\triangle ABB'$ and $\triangle ACC'$ are isosceles with $\angle B' = B/2$ and $\angle C' = C/2$; $B, C$ are recovered via our `Perp Bisector` Custom Tool on $AB'$ and $AC'$.

1. **§16 Ex. 1** ($2p, A, B$) ([sketch](../../sketches/ch01/secD_s16_ex01_tri_2p_A_B.gsp) · [video](../../videos/ch01_secD_s16_ex01_tri_2p_A_B.mp4)) — Compute $C = 180^\circ - A - B$, construct $\triangle AB'C'$ from base $B'C' = 2p$ and base angles $B/2, C/2$, then intersect $\operatorname{PB}(AB')$ and $\operatorname{PB}(AC')$ with $B'C'$ to get $B, C$.
2. **§16 Ex. 2** ($2p, h_a, B$) ([sketch](../../sketches/ch01/secD_s16_ex02_tri_2p_ha_B.gsp) · [video](../../videos/ch01_secD_s16_ex02_tri_2p_ha_B.mp4)) — Lay off $B'C' = 2p$, draw parallel at distance $h_a$, copy $B/2$ at $B'$ to meet the parallel at $A$, and locate $B, C \in B'C'$ using `Perp Bisector` on $AB'$ and $AC'$.

---

## §17 Sum of Two Sides $b + c$ (pp. 23–24) — Complete (9/9)

*Core auxiliary triangle $\triangle BDC$:* Produce $CA$ beyond $A$ to $D$ so $AD = c$, making $CD = b + c$, $\angle D = A/2$, and $\angle CBD = B + A/2 = 90^\circ + \frac{B - C}{2}$. Once $\triangle BDC$ is built, $A = \operatorname{PB}(BD) \cap CD$.

1. **§17 Ex. 1** ($b+c, a, B$) ([sketch](../../sketches/ch01/secD_s17_ex01_tri_sum_a_B.gsp) · [video](../../videos/ch01_secD_s17_ex01_tri_sum_a_B.mp4)) — Wait: lay off $CB = a$, copy $\angle B$ at $B$, drop $\angle B$-side ray; equivalently produce $BA$ to $D$ with $BD = b+c$ and $\angle CBD = B$, then $A = \operatorname{PB}(CD) \cap BD$.
2. **§17 Ex. 2** ($b+c, B, h_c$) ([sketch](../../sketches/ch01/secD_s17_ex02_tri_sum_B_hc.gsp) · [video](../../videos/ch01_secD_s17_ex02_tri_sum_B_hc.mp4)) — Draw $BD = b+c$ along ray $BA$, erect parallel at distance $h_c$ meeting ray at $\angle B$ from $B$ at $C$; then $A = \operatorname{PB}(CD) \cap BD$.
3. **§17 Ex. 3** ($b+c, C, a$) ([sketch](../../sketches/ch01/secD_s17_ex03_tri_sum_C_a.gsp) · [video](../../videos/ch01_secD_s17_ex03_tri_sum_C_a.mp4)) — Build $\triangle BCD$ directly by SAS ($BC = a, CD = b+c, \angle C$), then $A = \operatorname{PB}(BD) \cap CD$.
4. **§17 Ex. 4** ($b+c, A, B$) ([sketch](../../sketches/ch01/secD_s17_ex04_tri_sum_A_B.gsp) · [video](../../videos/ch01_secD_s17_ex04_tri_sum_A_B.mp4)) — Build $\triangle BCD$ from $CD = b+c$, $\angle D = A/2$, and $\angle C = 180^\circ - A - B$; then $A = \operatorname{PB}(BD) \cap CD$.
5. **§17 Ex. 5** ($b+c, a, h_c$) ([sketch](../../sketches/ch01/secD_s17_ex05_tri_sum_a_hc.gsp) · [video](../../videos/ch01_secD_s17_ex05_tri_sum_a_hc.mp4)) — Lay off $BD = b+c$, draw parallel at distance $h_c$ intersected with $(B, a)$ at $C$; then $A = \operatorname{PB}(CD) \cap BD$.
6. **§17 Ex. 6** ($b+c, a, B - C$) ([sketch](../../sketches/ch01/secD_s17_ex06_tri_sum_a_diffBC.gsp) · [video](../../videos/ch01_secD_s17_ex06_tri_sum_a_diffBC.mp4)) — Lay off $BC = a$, draw ray $BX$ at $\angle CBD = 90^\circ + (B-C)/2$, intersect with $(C, b+c)$ at $D$; then $A = \operatorname{PB}(BD) \cap CD$.
7. **§17 Ex. 7** ($b+c, h_c, B - C$) ([sketch](../../sketches/ch01/secD_s17_ex07_tri_sum_hc_diffBC.gsp) · [video](../../videos/ch01_secD_s17_ex07_tri_sum_hc_diffBC.mp4)) — Construct right $\triangle CH_cB'$ on $B'D = b+c$ using the known base angle $\angle DBC = 90^\circ + (B-C)/2$ and height $h_c$; recover $A$ by `Perp Bisector`.
8. **§17 Ex. 8** ($b+c, h_b, B - C$) ([sketch](../../sketches/ch01/secD_s17_ex08_tri_sum_hb_diffBC.gsp) · [video](../../videos/ch01_secD_s17_ex08_tri_sum_hb_diffBC.mp4)) — Lay off $CD = b+c$, draw parallel at distance $h_b$, and intersect with the Locus 7 circle on $CD$ subtending $90^\circ + (B-C)/2$ to find $B$; then $A = \operatorname{PB}(BD) \cap CD$.
9. **§17 Ex. 9** ($b, c, B - C$) ([sketch](../../sketches/ch01/secD_s17_ex09_tri_b_c_diffBC.gsp) · [video](../../videos/ch01_secD_s17_ex09_tri_b_c_diffBC.mp4)) — Lay off $CA = b$ and $AD = c$ along a line, construct right-angle direction $\angle ABD = 90^\circ - (B-C)/2$ via Locus 7 circle on $CD$ and $(A, c)$ to locate $B$.

---

## §18–§19 Difference of Two Sides $b - c$ (pp. 24–25) — Complete (9/9)

*Core auxiliary triangle $\triangle BDC$:* Lay off $AD = c$ on $AC$ (assuming $b > c$), making $CD = b - c$, $\angle ADB = 90^\circ - A/2$, $\angle CBD = (B - C)/2$, and $\angle BDC = 90^\circ + A/2$. Once $\triangle BDC$ is built, $A = \operatorname{PB}(BD) \cap CD$ (produced).

1. **§18 Ex. 1** ($b-c, a, C$) ([sketch](../../sketches/ch01/secD_s18_ex01_tri_diff_a_C.gsp) · [video](../../videos/ch01_secD_s18_ex01_tri_diff_a_C.mp4)) — Build $\triangle BCD$ by SAS ($BC = a, CD = b-c, \angle C$); $A = \operatorname{PB}(BD) \cap CD$.
2. **§18 Ex. 2** ($b-c, a, B - C$) ([sketch](../../sketches/ch01/secD_s18_ex02_tri_diff_a_diffBC.gsp) · [video](../../videos/ch01_secD_s18_ex02_tri_diff_a_diffBC.mp4)) — Lay off $BC = a$, ray $BX$ at $(B-C)/2$ meets $(C, b-c)$ at $D$; $A = \operatorname{PB}(BD) \cap CD$.
3. **§18 Ex. 3** ($b-c, h_b, C$) ([sketch](../../sketches/ch01/secD_s18_ex03_tri_diff_hb_C.gsp) · [video](../../videos/ch01_secD_s18_ex03_tri_diff_hb_C.mp4)) — Lay off $CD = b-c$ on base line $\ell$, draw parallel at distance $h_b$, copy $\angle C$ at $C$ to meet parallel at $B$; $A = \operatorname{PB}(BD) \cap \ell$.
4. **§18 Ex. 4** ($b-c, h_b, B - C$) ([sketch](../../sketches/ch01/secD_s18_ex04_tri_diff_hb_diffBC.gsp) · [video](../../videos/ch01_secD_s18_ex04_tri_diff_hb_diffBC.mp4)) — Lay off $CD = b-c$; intersect the parallel at distance $h_b$ with the Locus 7 circle on $CD$ subtending $(B-C)/2$ to find $B$; $A = \operatorname{PB}(BD) \cap CD$.
5. **§18 Ex. 5** ($b-c, A, B$) ([sketch](../../sketches/ch01/secD_s18_ex05_tri_diff_A_B.gsp) · [video](../../videos/ch01_secD_s18_ex05_tri_diff_A_B.mp4)) — Build $\triangle BCD$ from $CD = b-c$, $\angle C = 180^\circ - A - B$, and $\angle BDC = 90^\circ + A/2$; $A = \operatorname{PB}(BD) \cap CD$.
6. **§18 Ex. 6** ($b-c, h_b, A$) ([sketch](../../sketches/ch01/secD_s18_ex06_tri_diff_hb_A.gsp) · [video](../../videos/ch01_secD_s18_ex06_tri_diff_hb_A.mp4)) — Lay off $CD = b-c$, draw ray from $D$ at $\angle BDC = 90^\circ + A/2$ meeting the parallel at distance $h_b$ at $B$; $A = \operatorname{PB}(BD) \cap CD$.
7. **§19 Ex. 1** ($b-c, h_c, B - C$) ([sketch](../../sketches/ch01/secD_s19_ex01_tri_diff_hc_diffBC.gsp) · [video](../../videos/ch01_secD_s19_ex01_tri_diff_hc_diffBC.mp4)) — Using the alternate auxiliary triangle with $BD' = b-c$ along $AB$ produced, construct right $\triangle CH_cB$ and recover $A$ via `Perp Bisector`.
8. **§19 Ex. 2** ($b-c, h_c, A$) ([sketch](../../sketches/ch01/secD_s19_ex02_tri_diff_hc_A.gsp) · [video](../../videos/ch01_secD_s19_ex02_tri_diff_hc_A.mp4)) — Lay off $AD' = b-c$, construct ray at $A$ forming $\angle A$ and parallel at distance $h_c$ to locate $C$, then locate $B$ via isosceles condition $BD' = CD'$.
9. **§19 Ex. 3** ($b, c, B - C$, second method) ([sketch](../../sketches/ch01/secD_s19_ex03_tri_b_c_diffBC_v2.gsp) · [video](../../videos/ch01_secD_s19_ex03_tri_b_c_diffBC_v2.mp4)) — Lay off $AC = b$, mark $D \in AC$ with $AD = c$; intersect the Locus 7 circle on $CD = b-c$ subtending $(B-C)/2$ with $(A, c)$ to locate $B$.

---

## §21–§22 Sum and Difference of Altitudes $h_b \pm h_c$ (pp. 26–27) — Complete (10/10)

*Core altitude-drop identity:* Drop $BE \perp AC$ ($h_b$) and $CF \perp AB$ ($h_c$). Producing $BE$ to $G$ with $EG = h_c$ (or marking $EG = h_c$ inside $BE$) gives right triangles linking $h_b \pm h_c$ directly to $b \pm c$ and $\angle A$ (via $\sin B, \sin C$ and auxiliary parallels at distance $h_b \pm h_c$).

1. **§21 Ex. 1** ($h_b + h_c, B, C$) ([sketch](../../sketches/ch01/secD_s21_ex01_tri_hsum_B_C.gsp) · [video](../../videos/ch01_secD_s21_ex01_tri_hsum_B_C.mp4)) — Build an auxiliary triangle with angles $B, C$ and scale homothetically so its $h_b + h_c$ equals the given sum.
2. **§21 Ex. 2** ($h_b + h_c, b, c$) ([sketch](../../sketches/ch01/secD_s21_ex02_tri_hsum_b_c.gsp) · [video](../../videos/ch01_secD_s21_ex02_tri_hsum_b_c.mp4)) — Since $h_b + h_c = (b + c)\sin A$, build the right triangle with hypotenuse $b + c$ and leg $h_b + h_c$ to determine $\angle A$, then construct $\triangle ABC$ by SAS ($b, c, A$).
3. **§21 Ex. 3** ($h_b + h_c, b, A$) ([sketch](../../sketches/ch01/secD_s21_ex03_tri_hsum_b_A.gsp) · [video](../../videos/ch01_secD_s21_ex03_tri_hsum_b_A.mp4)) — From $b$ and $A$ find $h_c = b \sin A$, subtract from $h_b + h_c$ to get $h_b$, and intersect the parallel to $AC$ at distance $h_b$ with the ray at $\angle A$ to locate $B$.
4. **§21 Ex. 4** ($h_b + h_c, b + c, a$) ([sketch](../../sketches/ch01/secD_s21_ex04_tri_hsum_sum_a.gsp) · [video](../../videos/ch01_secD_s21_ex04_tri_hsum_sum_a.mp4)) — Right triangle with hypotenuse $b + c$ and leg $h_b + h_c$ determines $\angle A$; then reduce to §17 ($a, b+c, A$).
5. **§21 Ex. 5** ($h_b + h_c, b + c, B - C$) ([sketch](../../sketches/ch01/secD_s21_ex05_tri_hsum_sum_diffBC.gsp) · [video](../../videos/ch01_secD_s21_ex05_tri_hsum_sum_diffBC.mp4)) — Right triangle on $(b+c, h_b+h_c)$ yields $\angle A$, hence $B + C = 180^\circ - A$, which with $B - C$ yields $B$ and $C$; finish via §17 Ex. 4.
6. **§21 Ex. 6** ($h_b + h_c, b - c, A$) ([sketch](../../sketches/ch01/secD_s21_ex06_tri_hsum_diff_A.gsp) · [video](../../videos/ch01_secD_s21_ex06_tri_hsum_diff_A.mp4)) — Right triangle with leg $h_b + h_c$ and opposite angle $A$ gives hypotenuse $b + c$; combine $b + c$ and $b - c$ (BC-07) to obtain $b$ and $c$, then build $\triangle ABC$ by SAS.
7. **§22 Ex. 1** ($h_b - h_c, B, C$) ([sketch](../../sketches/ch01/secD_s22_ex01_tri_hdiff_B_C.gsp) · [video](../../videos/ch01_secD_s22_ex01_tri_hdiff_B_C.mp4)) — Build an auxiliary triangle with angles $B, C$ and scale homothetically so its $h_b - h_c$ matches the given difference.
8. **§22 Ex. 2** ($h_b - h_c, b, c$) ([sketch](../../sketches/ch01/secD_s22_ex02_tri_hdiff_b_c.gsp) · [video](../../videos/ch01_secD_s22_ex02_tri_hdiff_b_c.mp4)) — Since $h_b - h_c = (c - b)\sin A$ (taking $c > b$), build the right triangle with hypotenuse $c - b$ and leg $h_b - h_c$ to get $\angle A$, then build $\triangle ABC$ by SAS.
9. **§22 Ex. 3** ($h_b - h_c, c - b, B - C$) ([sketch](../../sketches/ch01/secD_s22_ex03_tri_hdiff_diff_diffBC.gsp) · [video](../../videos/ch01_secD_s22_ex03_tri_hdiff_diff_diffBC.mp4)) — Right triangle on $(c - b, h_b - h_c)$ gives $\angle A$, hence $B$ and $C$ from $B + C = 180^\circ - A$ and $B - C$; finish via §18 Ex. 5.
10. **§22 Ex. 4** ($h_b - h_c, A, b + c$) ([sketch](../../sketches/ch01/secD_s22_ex04_tri_hdiff_A_sum.gsp) · [video](../../videos/ch01_secD_s22_ex04_tri_hdiff_A_sum.mp4)) — Right triangle with leg $h_b - h_c$ and opposite angle $A$ yields hypotenuse $c - b$; combine $b + c$ and $c - b$ (BC-07) to recover $b$ and $c$, then build $\triangle ABC$ by SAS.

# Chapter I, Section C — Geometric Loci (§§11–14, pp. 17–21)

## §11 Locus Propositions (p. 17)

1. **§11 Ex. 1** (`secC_s11_ex01_locus_parallel_diagonals.gsp`): A variable parallel $DE \parallel BC$ meets $AB, AC$ in $D, E$. The locus of $M = (BE, CD)$ is the median $AM_a$.
   - *Proof:* Homothecy centered at $M$ sends segment $DE \mapsto CB$, and also homothecy centered at $A$ sends $DE \mapsto BC$. By the trapezoid midpoint theorem (or Ceva's theorem on $\triangle ABC$ with $AD/DB = AE/EC$), $AM$ passes through the midpoint $M_a$ of $BC$. $\blacksquare$
2. **§11 Ex. 2** (`secC_s11_ex02_locus_equal_perps.gsp`): Equal segments $AB' = AC'$ are laid off on $AB, AC$; perpendiculars at $B', C'$ meet in $D$. The locus of $D$ (and the projection of $D$ on $B'C'$) is the internal angle bisector of $\angle BAC$.
   - *Proof:* Right triangles $\triangle AB'D$ and $\triangle AC'D$ share hypotenuse $AD$ and have $AB' = AC'$, so $\triangle AB'D \cong \triangle AC'D$ (HL), giving $\angle B'AD = \angle C'AD$. By symmetry across $AD$, $AD \perp B'C'$ at its midpoint, so the projection of $D$ onto $B'C'$ also lies on $AD$. $\blacksquare$
3. **§11 Ex. 3** (`secC_s11_ex03_apollonian_locus.gsp`): Locus of $P$ at which consecutive collinear segments $AB, BC$ subtend equal angles ($\angle APB = \angle BPC$).
   - *Proof:* By the Angle Bisector Theorem in $\triangle APC$, $PB$ bisects $\angle APC \iff PA : PC = AB : BC = \text{const}$, whose locus is the **Apollonian circle** on diameter $BD$ where $D$ divides $AC$ externally in ratio $AB : BC$. $\blacksquare$

## §14 Selected Locus Constructions (pp. 20–21)

- **§14 Ex. 3** (`secC_ex03_triangle_a_ha_ma.gsp`): Construct $\triangle ABC$ given $a, h_a, m_a$ — intersect the parallel to $BC$ at distance $h_a$ with circle $(M_a, m_a)$.
- **§14 Ex. 19** (`secC_s14_ex19_right_tri_in_circle.gsp`): Inscribe a right triangle in $(O)$ whose legs pass through given points $P, Q$ — the right-angle vertex $A$ lies at the intersection of $(O)$ with the Thales circle on diameter $PQ$.

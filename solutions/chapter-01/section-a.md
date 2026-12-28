# Chapter I, Section A — Basic Constructions & Exercises (§2, pp. 1–2)

## Basic Constructions (§2)

### BC-1: Tangents from an External Point $P$ to a Given Circle $(O, A)$
- **Given:** Circle $(O, A)$ and external point $P$.
- **Construction:**
  1. Connect $OP$ and construct its midpoint $M$.
  2. Construct the Thales circle $(M, P)$ with diameter $OP$.
  3. Let $T_1, T_2$ be the two intersections of $(M, P)$ and $(O, A)$.
  4. Construct lines $PT_1$ and $PT_2$.
- **Proof:** Since $OP$ is a diameter of $(M, P)$, $\angle OT_1P = \angle OT_2P = 90^\circ$ by Thales' theorem, so $PT_1$ and $PT_2$ are tangent to $(O, A)$ at $T_1, T_2$.
- **Discussion:** Two tangents if $OP > OA$; one tangent (perpendicular to $OP$) if $OP = OA$; none if $OP < OA$.

### BC-2: Mean Proportional $\sqrt{ab}$ to Two Given Segments $a, b$
- **Given:** Two segments $a, b$.
- **Construction:**
  1. On a line, lay off $AB = a$ and $BC = b$ consecutively so $AC = a + b$.
  2. Construct midpoint $M$ of $AC$ and semicircle (circle) $(M, A)$ with diameter $AC$.
  3. Construct the perpendicular to $AC$ at $B$, meeting $(M, A)$ at $D$.
  4. Segment $BD$ is the mean proportional: $BD^2 = AB \cdot BC = ab$.
- **Proof:** In right $\triangle ADC$ ($\angle ADC = 90^\circ$), $DB \perp AC$ implies $\triangle ABD \sim \triangle DBC$, hence $AB : BD = BD : BC$.

### BC-3: Fourth Proportional $x = bc/a$ to Three Given Segments $a, b, c$
- **Given:** Three segments $a, b, c$.
- **Construction:**
  1. Draw two rays from $O$. On the first ray lay off $OA = a$ and $OB = b$ (or $AB = b$); on the second ray lay off $OC = c$.
  2. Draw $AC$, and through $B$ draw the parallel to $AC$ meeting the second ray at $D$.
  3. Then $OD = x$ satisfies $OA : OB = OC : OD$, i.e. $a : b = c : x$.

### BC-4: Common External & Internal Tangents to Two Circles $(O_1, R_1), (O_2, R_2)$
- **External Common Tangents ($R_1 > R_2$):**
  1. Construct auxiliary circle $(O_1, R_1 - R_2)$ (subtracting $R_2$ along a radius of $(O_1)$).
  2. Using the **Tangents from Point to Circle** custom tool, draw tangents $O_2U_1, O_2U_2$ from $O_2$ to $(O_1, R_1 - R_2)$.
  3. Extend rays $O_1U_1, O_1U_2$ to meet $(O_1, R_1)$ at $T_1, T_2$.
  4. Through $O_2$, construct parallels to $O_1T_1, O_1T_2$ meeting $(O_2, R_2)$ on the same side at $S_1, S_2$; lines $T_1S_1, T_2S_2$ are the common external tangents.
- **Internal Common Tangents ($O_1O_2 > R_1 + R_2$):**
  1. Same construction using auxiliary circle $(O_1, R_1 + R_2)$, taking $S_1, S_2$ on the opposite side of $O_1O_2$.

---

## Selected Section A & Review Exercises

### Exercise A.4: Construct $\triangle ABC$ given $a, h_a, B$
- **Given:** Segment $BC = a$, altitude length $h_a$, and angle $\angle B$.
- **Construction:**
  1. Lay off segment $BC = a$.
  2. At $B$, construct ray $BX$ making angle $\angle CBX = B$.
  3. At $B$, erect perpendicular $BP$ to $BC$ of length $BP = h_a$, and through $P$ draw the line $\ell \parallel BC$.
  4. Vertex $A = (\ell, BX)$. Connect $AC$.
- **Discussion:** Unique solution for $0^\circ < B < 180^\circ$ and $h_a > 0$.

### Exercise A.5: Construct $\triangle ABC$ given $a, b, m_a$
- **Given:** Side $BC = a$, side $AC = b$, and median $AM_a = m_a$.
- **Construction:**
  1. Lay off $BC = a$ and construct its midpoint $M_a$.
  2. Construct circles $(C, b)$ and $(M_a, m_a)$.
  3. Let $A$ be an intersection of $(C, b)$ and $(M_a, m_a)$. Connect $AB, AC$.
- **Discussion:** Possible iff $|b - a/2| < m_a < b + a/2$.

### Review Exercise I.47 (p. 31)
> The mediators (perpendicular bisectors) of the sides $AC, AB$ of $\triangle ABC$ meet the sides $AB, AC$ in $P, Q$. Prove that $B, C, P, Q$ lie on a circle passing through the circumcenter $O$ of $\triangle ABC$.

- **Proof:** Since $P$ lies on the perpendicular bisector of $AC$, $PA = PC$, so $\angle PCA = \angle A$. Wait — more cleanly via $O$:
  - $O$ is the intersection of the perpendicular bisectors $PO$ (of $AC$) and $QO$ (of $AB$).
  - Since $P$ is on the perpendicular bisector of $AC$, $\triangle PAC$ is isosceles with $PA = PC$, and $OP \perp AC$.
  - Notice $\angle QOB = \angle QOA$? Even simpler: $O$ is the circumcenter of $\triangle ABC$, so $\angle BOC = 2\angle A$ (for acute $A$).
  - Also $OP \perp AC$ and $OQ \perp AB$, so in quadrilateral $AQOP$ (or using directed angles modulo $180^\circ$):
    $$\measuredangle POQ = \measuredangle (OP, OQ) = \measuredangle (AC, AB) + 90^\circ - 90^\circ = \measuredangle (AC, AB) = -\measuredangle A.$$
    Wait — carefully: $\measuredangle (PO, QO) = \measuredangle (AC, AB)$ because $OP \perp AC$ and $OQ \perp AB$.
  - Meanwhile, since $PA = PC$ and $QA = QB$:
    - In $\triangle PBC$? No, look at $O, B, P, Q, C$:
    - $\measuredangle PBO = \measuredangle ABO = 90^\circ - \measuredangle C$, and $\measuredangle PQO$? Let's verify using directed angles directly:
    - $\measuredangle BPO = \measuredangle APO = 90^\circ - \measuredangle A$ (since $OP \perp AC$ and $P \in AB$).
    - $\measuredangle BCO = 90^\circ - \measuredangle A$ (since $OB = OC$ and $\angle BOC = 2A$).
    - Therefore $\measuredangle BPO = \measuredangle BCO \implies B, C, O, P$ are concyclic!
    - By complete symmetry (swapping $B \leftrightarrow C$ and $P \leftrightarrow Q$), $\measuredangle CQO = 90^\circ - \measuredangle A = \measuredangle CBO \implies B, C, O, Q$ are concyclic!
    - Since the circle through $B, C, O$ is unique, **all five points $B, C, O, P, Q$ lie on the circle $(BCO)$**! $\blacksquare$
- **GSP Visualization:** Build $\triangle ABC$, invoke our **Circumcircle** and **Perpendicular Bisector** Custom Tools, mark $P, Q$, construct circle $(BCO)$ via **Circumcircle**, and drag $A, B, C$ dynamically to watch $P$ and $Q$ glide right along circle $(BCO)$!

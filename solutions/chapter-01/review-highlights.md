# Chapter I — Selected Section B & Review Exercises

## Section B, Exercise 6 (p. 10)
> With a given point $P$ as center, describe a circle which shall bisect a given circle $(O, A)$ (i.e., the common chord shall be a diameter of $(O, A)$).

- **Construction:**
  1. Construct line $OP$.
  2. Construct the perpendicular to $OP$ at $O$, meeting circle $(O, A)$ at $D_1$ and $D_2$ (a diameter of $(O, A)$).
  3. Construct circle $(P, D_1)$.
- **Proof:** Since $OP \perp D_1D_2$ at the midpoint $O$ of $D_1D_2$, $OP$ is the perpendicular bisector of $D_1D_2$, so $PD_1 = PD_2$. Hence circle $(P, D_1)$ passes through both $D_1$ and $D_2$, and its common chord with $(O, A)$ is the diameter $D_1D_2$. $\blacksquare$

## Section B, Exercise 14 (p. 11)
> Construct a triangle given an altitude $h_a$ and the circumradii $R_1, R_2$ of the two right triangles into which this altitude divides the required triangle.

- **Analysis:** Let $AD = h_a$ be the altitude from $A$ to $BC$. The two sub-triangles $\triangle ADB$ and $\triangle ADC$ are right-angled at $D$. The circumradius of a right triangle equals half its hypotenuse, so
  $$c = AB = 2R_1, \qquad b = AC = 2R_2.$$
- **Construction:**
  1. Draw a base line $\ell$ and pick $D \in \ell$.
  2. Erect the perpendicular to $\ell$ at $D$ and lay off $DA = h_a$ (using `Circle by Center+Radius`).
  3. Double the given segments $R_1, R_2$ to obtain segments of lengths $2R_1, 2R_2$.
  4. Construct circles $(A, 2R_1)$ and $(A, 2R_2)$; their intersections with $\ell$ yield vertices $B$ and $C$ (choosing opposite sides of $D$ for an acute-angled base, or the same side for an obtuse angle).
- **Verification in GSP:** Apply our `Circumcircle` Custom Tool to $\triangle ADB$ and $\triangle ADC$ to verify visually that their circumcircles pass through $A, D, B$ and $A, D, C$ with radii $R_1, R_2$ as $h_a$ is dragged dynamically.

## Review Exercise I.47 (p. 31)
> The mediators (perpendicular bisectors) of the sides $AC, AB$ of $\triangle ABC$ meet the sides $AB, AC$ in $P, Q$. Prove that $B, C, P, Q$ lie on a circle which passes through the circumcenter $O$ of $\triangle ABC$.

- **Proof (Directed Angles mod $180^\circ$):**
  1. Since $OP \perp AC$ and $P \in AB$, $\measuredangle BPO = \measuredangle APO = 90^\circ - \measuredangle A$.
  2. Since $O$ is the circumcenter of $\triangle ABC$, $\triangle OBC$ is isosceles with $\measuredangle BOC = 2\measuredangle A$, hence $\measuredangle BCO = 90^\circ - \measuredangle A$.
  3. Therefore $\measuredangle BPO = \measuredangle BCO$, so $B, C, O, P$ are concyclic.
  4. Symmetrically, $\measuredangle CQO = 90^\circ - \measuredangle A = \measuredangle CBO$, so $B, C, O, Q$ are concyclic.
  5. Since the circle $(BCO)$ is unique, all five points $B, C, O, P, Q$ are concyclic. $\blacksquare$

## Review Exercise I.59 (p. 32 — Locus)
> $A, B, C, D$ are fixed points on a circle $(O)$. The lines joining $C, D$ to a variable point $P$ meet $(O)$ again in $Q, R$. Find the locus of the second point of intersection $S$ of the two circles $(PQB)$ and $(PRA)$.

- **Proof (Directed Angles mod $180^\circ$):**
  1. Because $P, S, B, Q$ are concyclic and $C, P, Q$ are collinear:
     $$\measuredangle PSB = \measuredangle PQB = \measuredangle CQB.$$
     Since $A, B, C, Q$ lie on the fixed circle $(O)$, $\measuredangle CQB = \measuredangle CAB$.
  2. Because $P, S, A, R$ are concyclic and $D, P, R$ are collinear:
     $$\measuredangle ASP = \measuredangle ARP = \measuredangle ARD.$$
     Since $A, B, D, R$ lie on $(O)$, $\measuredangle ARD = \measuredangle ABD$.
  3. Summing:
     $$\measuredangle ASB = \measuredangle ASP + \measuredangle PSB = \measuredangle ABD + \measuredangle CAB,$$
     which is a **constant angle** completely independent of $P$ (even as $P$ moves freely anywhere in the plane!).
  4. Therefore, the locus of $S$ is a **fixed circle passing through $A$ and $B$** (specifically, the unique circle through $A, B$ subtending directed angle $\measuredangle ABD + \measuredangle CAB$; when $AC \parallel BD$, $\measuredangle ABD + \measuredangle CAB = 0$, and the locus degenerates to line $AB$). $\blacksquare$
- **GSP Construction Note (Zero Branch-Swapping):** In dynamic geometry software, intersecting a line with a circle (or two circles) via raw `Construct → Intersection` can swap branches when $P$ crosses tangents to $(O)$ at $C, D$ or when $(PQB)$ and $(PRA)$ become tangent at $P$. Constructing $Q = \operatorname{reflect}(C, \perp(O, PC))$, $R = \operatorname{reflect}(D, \perp(O, PD))$, and $S = \operatorname{reflect}(P, O_1O_2)$ (where $O_1, O_2$ are the circumcenters from our `Circumcircle` Custom Tool) makes $Q, R, S$ algebraically continuous across the entire plane so dragging $P$ anywhere traces an unbroken circle through $A$ and $B$.

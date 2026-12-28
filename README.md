# College Geometry in Geometer's Sketchpad

Dynamic Euclidean constructions, reusable **Custom Tools**, synthetic proofs, and recorded footage for Nathan Altshiller-Court's classic textbook ***College Geometry: An Introduction to the Modern Geometry of the Triangle and the Circle*** (2nd ed., Dover), constructed live inside **The Geometer's Sketchpad 5.11**.

## Highlights

- **Genuine GSP 5.11 Constructions:** Every figure is built natively inside The Geometer's Sketchpad 5.11 (Apple Silicon build 3060) — drag any free vertex or given segment in any `.gsp` file and all geometric invariants update dynamically.
- **Reusable Custom Tools Library ([`tools/CollegeGeometryTools.gsp`](tools/CollegeGeometryTools.gsp)):** Classic triangle & circle tools built live inside GSP and embedded into our sketches so complex olympiad-style constructions stay fast and uncluttered.
- **Recorded Footage (`videos/`):** Crisp 1440×1080 H.264 `.mp4` recordings showing the live constructions, Custom Tool invocations, and dynamic drag verifications.
- **Background macOS VM Harness (`scripts/`):** Runs GSP 5.11 completely off-screen inside a headless Apple Virtualization (`tart`) macOS VM driven via a custom RFB 3.8 VNC client + live `ffmpeg` encoder.

## Reusable Custom Tools Library ([`tools/CollegeGeometryTools.gsp`](tools/CollegeGeometryTools.gsp))

Recorded build: [`videos/00_custom_tools_library.mp4`](videos/00_custom_tools_library.mp4)

| Custom Tool | Givens | Constructed Outputs |
|---|---|---|
| **Perp Bisector** | Points $A, B$ | Midpoint $M$ and perpendicular bisector |
| **Circumcircle** | Points $A, B, C$ | Circumcenter $O$ and circumcircle $(O, OA)$ |
| **Incircle** | Points $A, B, C$ | Incenter $I$ and incircle |
| **Orthocenter** | Points $A, B, C$ | Orthocenter $H$ and altitude feet $H_a, H_b, H_c$ |
| **Nine-Point Circle** | Points $A, B, C$ | Nine-point center $N$ and nine-point circle |
| **Tangents (Pt to Circle)** | Points $O, A, P$ | Tangent points $T_1, T_2$ and tangent lines $PT_1, PT_2$ to $(O, A)$ |
| **Inverse Point** | Points $O, A, P$ | Inverse point $P'$ of $P$ with respect to $(O, A)$ |

## Chapter I — Geometric Constructions (11 Dynamic Constructions & Videos)

Full notes, problem catalog, and synthetic proofs:
- [`solutions/chapter-01/README.md`](solutions/chapter-01/README.md)
- [`solutions/chapter-01/section-a.md`](solutions/chapter-01/section-a.md)
- [`solutions/chapter-01/review-highlights.md`](solutions/chapter-01/review-highlights.md)
- [`solutions/chapter-01/batch2-constructions-and-proofs.md`](solutions/chapter-01/batch2-constructions-and-proofs.md)

| Problem | Description | GSP Sketch | Recorded Video |
|---|---|---|---|
| **Toolkit Showcase** | Euler Line ($O, N, H$), Circumcircle, Incircle, Orthocenter & Nine-Point Circle via Custom Tools | [`00_euler_line_custom_tools.gsp`](sketches/ch01/00_euler_line_custom_tools.gsp) | [`ch01_00_euler_line_custom_tools.mp4`](videos/ch01_00_euler_line_custom_tools.mp4) |
| **Ch. I, §2, BC 8** (p. 2) | Tangents from external point $P$ to $(O, A)$, polar chord $T_1T_2$, and inverse point $P'$ | [`secA_bc08_tangents_and_polar.gsp`](sketches/ch01/secA_bc08_tangents_and_polar.gsp) | [`ch01_secA_bc08_tangents_and_polar.mp4`](videos/ch01_secA_bc08_tangents_and_polar.mp4) |
| **Ch. I, §2, Ex. 5** (p. 2) | Construct $\triangle ABC$ given $a, b, m_a$ (with live draggable given segments) | [`secA_ex05_triangle_a_b_ma.gsp`](sketches/ch01/secA_ex05_triangle_a_b_ma.gsp) | [`ch01_secA_ex05_triangle_a_b_ma.mp4`](videos/ch01_secA_ex05_triangle_a_b_ma.mp4) |
| **Ch. I, §10, Ex. 6** (p. 10) | Circle centered at $P$ bisecting a given circle $(O, A)$ | [`secB_ex06_bisecting_circle.gsp`](sketches/ch01/secB_ex06_bisecting_circle.gsp) | [`ch01_secB_ex06_bisecting_circle.mp4`](videos/ch01_secB_ex06_bisecting_circle.mp4) |
| **Ch. I, §10, Ex. 14** (p. 11) | Construct $\triangle ABC$ given altitude $h_a$ and sub-triangle circumradii $R_1, R_2$ | [`secB_ex14_altitude_two_circumradii.gsp`](sketches/ch01/secB_ex14_altitude_two_circumradii.gsp) | [`ch01_secB_ex14_altitude_two_circumradii.mp4`](videos/ch01_secB_ex14_altitude_two_circumradii.mp4) |
| **Ch. I, §14, Ex. 3** (p. 20) | Construct $\triangle ABC$ given $a, h_a, m_a$ via Method of Loci | [`secC_ex03_triangle_a_ha_ma.gsp`](sketches/ch01/secC_ex03_triangle_a_ha_ma.gsp) | [`ch01_secC_ex03_triangle_a_ha_ma.mp4`](videos/ch01_secC_ex03_triangle_a_ha_ma.mp4) |
| **Ch. I, Supp. Ex. 9(i)** (p. 28) | Line through intersection $P$ of two circles intercepting equal chords $PX = PY$ | [`supp_ex09_equal_chords.gsp`](sketches/ch01/supp_ex09_equal_chords.gsp) | [`ch01_supp_ex09_equal_chords.mp4`](videos/ch01_supp_ex09_equal_chords.mp4) |
| **Ch. I, Review Ex. 29** (p. 30) | Van Schooten's Theorem ($PA = PB + PC$ for equilateral $\triangle ABC$) | [`rev_ex29_van_schooten.gsp`](sketches/ch01/rev_ex29_van_schooten.gsp) | [`ch01_rev_ex29_van_schooten.mp4`](videos/ch01_rev_ex29_van_schooten.mp4) |
| **Ch. I, Review Ex. 44** (p. 31) | Circle touching $AB$ at $B$ through incenter $I$ meets $AC$ in $H, K$; $IC$ bisects $\angle HIK$ | [`rev_ex44_incenter_circle.gsp`](sketches/ch01/rev_ex44_incenter_circle.gsp) | [`ch01_rev_ex44_incenter_circle.mp4`](videos/ch01_rev_ex44_incenter_circle.mp4) |
| **Ch. I, Review Ex. 47** (p. 31) | Perpendicular bisectors of $AC, AB$ meet $AB, AC$ in $P, Q$; $B, C, P, Q, O$ are concyclic | [`rev_ex47_concyclic_BCPQO.gsp`](sketches/ch01/rev_ex47_concyclic_BCPQO.gsp) | [`ch01_rev_ex47_concyclic_BCPQO.mp4`](videos/ch01_rev_ex47_concyclic_BCPQO.mp4) |
| **Ch. I, Review Ex. 59** (p. 32) | Locus of second intersection $S$ of $(PQB)$ & $(PRA)$ for fixed $A, B, C, D \in (O)$ and variable $P$ | [`rev_ex59_olympiad_locus.gsp`](sketches/ch01/rev_ex59_olympiad_locus.gsp) | [`ch01_rev_ex59_olympiad_locus.mp4`](videos/ch01_rev_ex59_olympiad_locus.mp4) |

## Repository Structure

```text
college-geometry-gsp/
├── tools/        # Master GSP 5.11 Custom Tools library (.gsp)
├── sketches/     # Individual dynamic GSP problem sketches by chapter (.gsp)
├── videos/       # Recorded GSP construction & dynamic verification clips (.mp4)
├── solutions/    # Synthetic construction steps, proofs, and chapter indices
└── scripts/      # Headless Tart VM + RFB VNC automation & live ffmpeg recorder
```

## Roadmap Across *College Geometry*

- [x] **Toolkit:** Master 7-tool GSP Custom Tools Library (`tools/CollegeGeometryTools.gsp`)
- [ ] **Chapter I:** Geometric Constructions *(in progress — 11 constructions, proofs & videos complete)*
- [ ] **Chapter II:** Similitude and Homothecy
- [ ] **Chapter III:** Properties of the Triangle
- [ ] **Chapter IV:** The Quadrilateral
- [ ] **Chapter V:** The Simson Line
- [ ] **Chapter VI:** Transversals
- [ ] **Chapter VII:** Harmonic Division
- [ ] **Chapter VIII:** Circles
- [ ] **Chapter IX:** Inversion
- [ ] **Chapter X:** Recent Geometry of the Triangle

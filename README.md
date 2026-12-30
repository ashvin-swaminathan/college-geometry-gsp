# College Geometry in Geometer's Sketchpad

Dynamic Euclidean constructions, reusable **Custom Tools**, synthetic proofs, and recorded footage for Nathan Altshiller-Court's classic textbook ***College Geometry: An Introduction to the Modern Geometry of the Triangle and the Circle*** (2nd ed., Dover), constructed live inside **The Geometer's Sketchpad 5.11**.

**Chapters I through IV are 100% complete** — **573 dynamic `.gsp` sketches** (plus the 16-tool [`tools/CollegeGeometryTools.gsp`](tools/CollegeGeometryTools.gsp)), **577 recorded `.mp4` videos** (every construction + live-drag verification, custom tools library builds, and two 1080p YouTube highlight reels), and complete synthetic proof guides covering **all 572 exercises** (plus the Euler Line Custom Tools demo) across pp. 1–139!

## YouTube Highlight Reels

### Chapters III & IV — Properties of the Triangle & The Quadrilateral

[![College Geometry Chapters III & IV — 1080p Highlight Reel](videos/youtube_thumbnail_ch03_ch04.png)](videos/youtube_highlight_ch03_ch04.mp4)

- **Watch / Download 1080p Master (`02:56`, H.264 + original ambient felt-piano soundtrack):** [`videos/youtube_highlight_ch03_ch04.mp4`](videos/youtube_highlight_ch03_ch04.mp4)
- **Thumbnail (`1280×720`):** [`videos/youtube_thumbnail_ch03_ch04.png`](videos/youtube_thumbnail_ch03_ch04.png)
- **Renderer Script:** [`scripts/render_youtube_highlight_ch03_ch04.py`](scripts/render_youtube_highlight_ch03_ch04.py)

### Chapters I & II — Geometric Constructions, Similitude & Homothecy

[![College Geometry Chapters I & II — 1080p Highlight Reel](videos/youtube_thumbnail_ch01_ch02.png)](videos/youtube_highlight_ch01_ch02.mp4)

- **Watch / Download 1080p Master (`02:56`, H.264 + original ambient felt-piano soundtrack):** [`videos/youtube_highlight_ch01_ch02.mp4`](videos/youtube_highlight_ch01_ch02.mp4)
- **Thumbnail (`1280×720`):** [`videos/youtube_thumbnail_ch01_ch02.png`](videos/youtube_thumbnail_ch01_ch02.png)
- **Renderer & Soundtrack Scripts:** [`scripts/render_youtube_highlight.py`](scripts/render_youtube_highlight.py) · [`scripts/make_soundtrack.py`](scripts/make_soundtrack.py)

## Highlights

- **Genuine GSP 5.11 Constructions:** Every figure is built natively inside The Geometer's Sketchpad 5.11 (Apple Silicon build 3060) — drag any free vertex or given segment in any `.gsp` file and all geometric invariants update dynamically.
- **Reusable Custom Tools Library ([`tools/CollegeGeometryTools.gsp`](tools/CollegeGeometryTools.gsp)):** **16 classic Euclidean, triangle, circle & quadrilateral Custom Tools** built live inside GSP — the original 7 core tools plus 9 additional Chapters I–IV powerhouse tools (*Centroid, Excircle, Point Reflection, Geometric Mean, Fourth Proportional, Copy Angle to Ray, Circle Subtending Angle, Apollonius Circle,* and *Cyclic Quad Anticenter*).
- **Recorded Footage (`videos/`):** Crisp H.264 `.mp4` recordings showing every live construction, Custom Tool invocation, and dynamic drag verification.
- **Background macOS VM Harness (`scripts/`):** Runs GSP 5.11 completely off-screen inside a headless Apple Virtualization (`tart`) macOS VM driven via a custom RFB 3.8 VNC client + live `ffmpeg` encoder — zero desktop takeover.

## Reusable Custom Tools Library ([`tools/CollegeGeometryTools.gsp`](tools/CollegeGeometryTools.gsp))

Recorded builds: [`videos/00_custom_tools_library.mp4`](videos/00_custom_tools_library.mp4) (Tools 1–7) · [`videos/00_custom_tools_library_ch01_ch04.mp4`](videos/00_custom_tools_library_ch01_ch04.mp4) (Tools 8–16) · Showcase: [`sketches/ch01/00_euler_line_custom_tools.gsp`](sketches/ch01/00_euler_line_custom_tools.gsp) ([video](videos/ch01_00_euler_line_custom_tools.mp4))

| # | Custom Tool | Givens | Constructed Outputs |
| :-: | :--- | :--- | :--- |
| 1 | **Perp Bisector** | Points $A, B$ | Midpoint $M$ and perpendicular bisector |
| 2 | **Circumcircle** | Points $A, B, C$ | Circumcenter $O$ and circumcircle $(O, OA)$ |
| 3 | **Incircle** | Points $A, B, C$ | Incenter $I$ and incircle |
| 4 | **Orthocenter** | Points $A, B, C$ | Orthocenter $H$ and altitude feet $H_a, H_b, H_c$ |
| 5 | **Nine-Point Circle** | Points $A, B, C$ | Nine-point center $N$ and nine-point circle |
| 6 | **Tangents (Pt to Circle)** | Points $O, A, P$ | Tangent points $T_1, T_2$ and tangent lines $PT_1, PT_2$ to $(O, A)$ |
| 7 | **Inverse Point** | Points $O, A, P$ | Inverse point $P'$ of $P$ with respect to $(O, A)$ |
| 8 | **Centroid** | Points $A, B, C$ | Side midpoints $M_a, M_b, M_c$, medians, and centroid $G$ |
| 9 | **Excircle** | Points $A, B, C$ | $A$-excenter $I_a$ and $A$-excircle tangent to $BC$ and rays $AB, AC$ |
| 10 | **Point Reflection** | Points $P, O$ | Reflected point $P' = 2O - P$ across center $O$ |
| 11 | **Geometric Mean** | Points $O, A, B$ | Segment $OG = \sqrt{OA \cdot OB}$ perpendicular to $OA$ |
| 12 | **Fourth Proportional** | Points $O, A, B, C$ | Point $X$ and segment $OX = \frac{OB \cdot OC}{OA}$ along ray $OC$ |
| 13 | **Copy Angle to Ray** | Points $V, P, Q, O, R$ | Ray $O \to W$ such that $\angle ROW = \angle PVQ$ |
| 14 | **Circle Subtending Angle** | Points $P, Q, V, A, B$ | Center $U$ and circle on chord $PQ$ subtending $\angle AVB$ |
| 15 | **Apollonius Circle** | Points $A, B, O, P, Q$ | Harmonic conjugates $U, U'$, center $K$, and circle $\{X : XA/XB = OP/OQ\}$ |
| 16 | **Cyclic Quad Anticenter** | Points $A, B, C, D$ | Circumcenter $O$, centroid $J$, and anticenter $M = 2J - O$ |

> **How to use `CollegeGeometryTools.gsp`:** In Geometer's Sketchpad, Custom Tools live inside the document's **Custom Tools palette** rather than on the canvas, so `CollegeGeometryTools.gsp` opens to a clean blank workspace by design. **Click and hold** the bottom-most **Custom Tools** icon on the left vertical Toolbox to access all 16 tools (or pick **Show Script View** to inspect any tool's step-by-step recipe). To use them inside any other sketch, either keep `CollegeGeometryTools.gsp` open in the background (they appear under **Other Open Documents**) or copy it into GSP's **Tool Folder** (**Custom Tools icon → Choose Tool Folder**).

## Chapter I — Geometric Constructions (100% Complete: 187 / 187 Exercises + Demo)

Chapter index: [`solutions/chapter-01/README.md`](solutions/chapter-01/README.md)

| Section | Pages | Exercises | Proof Guide & Links | Status |
| :--- | :--- | :---: | :--- | :---: |
| **Custom Tools Demo** | — | 1 | [00_euler_line_custom_tools.gsp](sketches/ch01/00_euler_line_custom_tools.gsp) · [video](videos/ch01_00_euler_line_custom_tools.mp4) | Done |
| **Section A (§2)** — Basic Constructions & Exercises | pp. 1–2 | 33 / 33 | [`solutions/chapter-01/section-a.md`](solutions/chapter-01/section-a.md) | 100% |
| **Section B (§10)** — Pattern & Auxiliary Elements | pp. 10–11 | 14 / 14 | [`solutions/chapter-01/section-b.md`](solutions/chapter-01/section-b.md) | 100% |
| **Section C (§11, §14)** — Geometric Loci | pp. 13–21 | 27 / 27 | [`solutions/chapter-01/section-c-loci.md`](solutions/chapter-01/section-c-loci.md) | 100% |
| **Section D (§16–§22)** — Indirect Elements | pp. 21–27 | 30 / 30 | [`solutions/chapter-01/section-d-indirect-elements.md`](solutions/chapter-01/section-d-indirect-elements.md) | 100% |
| **Supplementary Exercises** | pp. 27–29 | 16 / 16 | [`solutions/chapter-01/supplementary.md`](solutions/chapter-01/supplementary.md) | 100% |
| **Review Exercises** — Constructions, Propositions & Loci | pp. 29–33 | 67 / 67 | [`solutions/chapter-01/review-exercises.md`](solutions/chapter-01/review-exercises.md) | 100% |

## Chapter II — Similitude and Homothecy (100% Complete: 64 / 64 Exercises)

Chapter index: [`solutions/chapter-02/README.md`](solutions/chapter-02/README.md)

| Section | Pages | Exercises | Proof Guide & Links | Status |
| :--- | :--- | :---: | :--- | :---: |
| **Section A (§31)** — Method of Similitude | pp. 37–38 | 18 / 18 | [`solutions/chapter-02/section-a-similitude.md`](solutions/chapter-02/section-a-similitude.md) | 100% |
| **Section B (§44)** — Homothetic Figures & Constructions | pp. 43–44 | 12 / 12 | [`solutions/chapter-02/section-b-homothecy.md`](solutions/chapter-02/section-b-homothecy.md) | 100% |
| **Section B (§46)** — Inscribed Polygons via Homothecy | pp. 45–46 | 11 / 11 | [`solutions/chapter-02/section-b-homothecy.md`](solutions/chapter-02/section-b-homothecy.md) | 100% |
| **Section B (§50)** — Homothetic Circles & Loci | p. 49 | 11 / 11 | [`solutions/chapter-02/section-b-homothecy.md`](solutions/chapter-02/section-b-homothecy.md) | 100% |
| **Section B (§53)** — Similar Triangles on Lines & Circles | pp. 51–52 | 8 / 8 | [`solutions/chapter-02/section-b-homothecy.md`](solutions/chapter-02/section-b-homothecy.md) | 100% |
| **Supplementary Exercises** | p. 52 | 4 / 4 | [`solutions/chapter-02/section-b-homothecy.md`](solutions/chapter-02/section-b-homothecy.md) | 100% |

## Chapter III — Properties of the Triangle (100% Complete: 297 / 297 Exercises)

Chapter index: [`solutions/chapter-03/README.md`](solutions/chapter-03/README.md)

| Section | Pages | Exercises | Proof Guide & Links | Status |
| :--- | :--- | :---: | :--- | :---: |
| **Section A (§67)** — Preliminaries | p. 57 | 3 / 3 | [`solutions/chapter-03/section-a-b-circumcircle.md`](solutions/chapter-03/section-a-b-circumcircle.md) | 100% |
| **Section B (§72, §78, §84, §86)** — The Circumcircle | pp. 59–65 | 35 / 35 | [`solutions/chapter-03/section-a-b-circumcircle.md`](solutions/chapter-03/section-a-b-circumcircle.md) | 100% |
| **Section C (§95, §105, §110)** — Medians & Centroid | pp. 67–71 | 35 / 35 | [`solutions/chapter-03/section-c-medians.md`](solutions/chapter-03/section-c-medians.md) | 100% |
| **Section D (§115, §130, §151, §155, §174)** — Tritangent Circles | pp. 73–93 | 49 / 49 | [`solutions/chapter-03/section-d-tritangent-circles.md`](solutions/chapter-03/section-d-tritangent-circles.md) | 100% |
| **Section E (§182, §194, §200, §205)** — Altitudes & Euler Line | pp. 96–103 | 30 / 30 | [`solutions/chapter-03/section-e-altitudes.md`](solutions/chapter-03/section-e-altitudes.md) | 100% |
| **Section F (§219)** — The Nine-Point Circle | pp. 108–109 | 18 / 18 | [`solutions/chapter-03/section-f-g-ninepoint-orthocentric.md`](solutions/chapter-03/section-f-g-ninepoint-orthocentric.md) | 100% |
| **Section G (§228, §239)** — Orthocentric Quadrilateral | pp. 111–115 | 13 / 13 | [`solutions/chapter-03/section-f-g-ninepoint-orthocentric.md`](solutions/chapter-03/section-f-g-ninepoint-orthocentric.md) | 100% |
| **Review & Miscellaneous Exercises** (Ex. 1–114) | pp. 115–123 | 114 / 114 | [`solutions/chapter-03/review-exercises.md`](solutions/chapter-03/review-exercises.md) | 100% |

## Chapter IV — The Quadrilateral (100% Complete: 24 / 24 Exercises)

Chapter index: [`solutions/chapter-04/README.md`](solutions/chapter-04/README.md)

| Section | Pages | Exercises | Proof Guide & Links | Status |
| :--- | :--- | :---: | :--- | :---: |
| **Section A (§251)** — General Quadrilateral | p. 127 | 4 / 4 | [`solutions/chapter-04/quadrilaterals.md`](solutions/chapter-04/quadrilaterals.md#section-a--general-quadrilateral-251-p-127--4-exercises) | 100% |
| **Section B (§267)** — The Cyclic Quadrilateral | pp. 134–135 | 12 / 12 | [`solutions/chapter-04/quadrilaterals.md`](solutions/chapter-04/quadrilaterals.md#section-b--the-cyclic-quadrilateral-267-pp-134135--12-exercises) | 100% |
| **Section C (§281)** — Orthodiagonal Cyclic Quadrilaterals | p. 138 | 2 / 2 | [`solutions/chapter-04/quadrilaterals.md`](solutions/chapter-04/quadrilaterals.md#section-c--orthodiagonal-cyclic-quadrilaterals-281-p-138--2-exercises) | 100% |
| **Supplementary Exercises** | pp. 138–139 | 6 / 6 | [`solutions/chapter-04/quadrilaterals.md`](solutions/chapter-04/quadrilaterals.md#supplementary-exercises-pp-138139--6-exercises) | 100% |

## Repository Structure

```text
college-geometry-gsp/
├── tools/        # Master GSP 5.11 Custom Tools library (.gsp)
├── sketches/     # 573 individual dynamic GSP problem sketches by chapter (.gsp)
│   ├── ch01/     # 188 sketches (Euler Line demo + all 187 Chapter I exercises)
│   ├── ch02/     # 64 sketches (all 64 Chapter II exercises)
│   ├── ch03/     # 297 sketches (all 297 Chapter III exercises)
│   └── ch04/     # 24 sketches (all 24 Chapter IV exercises)
├── videos/       # 577 recorded GSP construction & dynamic verification clips (.mp4)
├── solutions/    # Synthetic construction steps, proofs, and chapter indices
└── scripts/      # Headless Tart VM + RFB VNC automation & live ffmpeg recorder
```

## Roadmap Across *College Geometry*

- [x] **Toolkit:** Master 16-tool GSP Custom Tools Library (`tools/CollegeGeometryTools.gsp`)
- [x] **Chapter I:** Geometric Constructions *(100% complete — all 187 exercises + demo, sketches, videos & proofs)*
- [x] **Chapter II:** Similitude and Homothecy *(100% complete — all 64 exercises, sketches, videos & proofs)*
- [x] **Chapter III:** Properties of the Triangle *(100% complete — all 297 exercises, sketches, videos & proofs)*
- [x] **Chapter IV:** The Quadrilateral *(100% complete — all 24 exercises, sketches, videos & proofs)*
- [ ] **Chapter V:** The Simson Line
- [ ] **Chapter VI:** Transversals
- [ ] **Chapter VII:** Harmonic Division
- [ ] **Chapter VIII:** Circles
- [ ] **Chapter IX:** Inversion
- [ ] **Chapter X:** Recent Geometry of the Triangle

# College Geometry in Geometer's Sketchpad

Dynamic Euclidean constructions, reusable **Custom Tools**, synthetic proofs, and recorded footage for Nathan Altshiller-Court's classic textbook ***College Geometry: An Introduction to the Modern Geometry of the Triangle and the Circle*** (2nd ed., Dover), constructed live inside **The Geometer's Sketchpad 5.11**.

**Chapters I and II are 100% complete** — **252 dynamic `.gsp` sketches**, **253 recorded `.mp4` videos** (plus a 1080p YouTube highlight reel), and complete synthetic proof guides covering every single exercise across pp. 1–52!

## YouTube Highlight Reel (Chapters I & II)

[![College Geometry Chapters I & II — 1080p Highlight Reel](videos/youtube_thumbnail_ch01_ch02.png)](videos/youtube_highlight_ch01_ch02.mp4)

- **Watch / Download 1080p Master (`02:56`, H.264 + original ambient felt-piano soundtrack):** [`videos/youtube_highlight_ch01_ch02.mp4`](videos/youtube_highlight_ch01_ch02.mp4)
- **Thumbnail (`1280×720`):** [`videos/youtube_thumbnail_ch01_ch02.png`](videos/youtube_thumbnail_ch01_ch02.png)
- **Renderer & Soundtrack Scripts:** [`scripts/render_youtube_highlight.py`](scripts/render_youtube_highlight.py) · [`scripts/make_soundtrack.py`](scripts/make_soundtrack.py)

## Highlights

- **Genuine GSP 5.11 Constructions:** Every figure is built natively inside The Geometer's Sketchpad 5.11 (Apple Silicon build 3060) — drag any free vertex or given segment in any `.gsp` file and all geometric invariants update dynamically.
- **Reusable Custom Tools Library ([`tools/CollegeGeometryTools.gsp`](tools/CollegeGeometryTools.gsp)):** Seven classic triangle & circle Custom Tools built live inside GSP and invoked directly across exercises so complex constructions stay fast and uncluttered.
- **Recorded Footage (`videos/`):** Crisp H.264 `.mp4` recordings showing every live construction, Custom Tool invocation, and dynamic drag verification.
- **Background macOS VM Harness (`scripts/`):** Runs GSP 5.11 completely off-screen inside a headless Apple Virtualization (`tart`) macOS VM driven via a custom RFB 3.8 VNC client + live `ffmpeg` encoder — zero desktop takeover.

## Reusable Custom Tools Library ([`tools/CollegeGeometryTools.gsp`](tools/CollegeGeometryTools.gsp))

Recorded build: [`videos/00_custom_tools_library.mp4`](videos/00_custom_tools_library.mp4) · Showcase: [`sketches/ch01/00_euler_line_custom_tools.gsp`](sketches/ch01/00_euler_line_custom_tools.gsp) ([video](videos/ch01_00_euler_line_custom_tools.mp4))

| Custom Tool | Givens | Constructed Outputs |
| :--- | :--- | :--- |
| **Perp Bisector** | Points $A, B$ | Midpoint $M$ and perpendicular bisector |
| **Circumcircle** | Points $A, B, C$ | Circumcenter $O$ and circumcircle $(O, OA)$ |
| **Incircle** | Points $A, B, C$ | Incenter $I$ and incircle |
| **Orthocenter** | Points $A, B, C$ | Orthocenter $H$ and altitude feet $H_a, H_b, H_c$ |
| **Nine-Point Circle** | Points $A, B, C$ | Nine-point center $N$ and nine-point circle |
| **Tangents (Pt to Circle)** | Points $O, A, P$ | Tangent points $T_1, T_2$ and tangent lines $PT_1, PT_2$ to $(O, A)$ |
| **Inverse Point** | Points $O, A, P$ | Inverse point $P'$ of $P$ with respect to $(O, A)$ |

> **How to use `CollegeGeometryTools.gsp`:** In Geometer's Sketchpad, Custom Tools live inside the document's **Custom Tools palette** rather than on the canvas, so `CollegeGeometryTools.gsp` opens to a clean blank workspace by design. **Click and hold** the bottom-most **Custom Tools** icon on the left vertical Toolbox to access all 7 tools (or pick **Show Script View** to inspect any tool's step-by-step recipe). To use them inside any other sketch, either keep `CollegeGeometryTools.gsp` open in the background (they appear under **Other Open Documents**) or copy it into GSP's **Tool Folder** (**Custom Tools icon → Choose Tool Folder**).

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

## Repository Structure

```text
college-geometry-gsp/
├── tools/        # Master GSP 5.11 Custom Tools library (.gsp)
├── sketches/     # Individual dynamic GSP problem sketches by chapter (.gsp)
│   ├── ch01/     # 188 sketches (Euler Line demo + all 187 Chapter I exercises)
│   └── ch02/     # 64 sketches (all 64 Chapter II exercises)
├── videos/       # 253 recorded GSP construction & dynamic verification clips (.mp4)
├── solutions/    # Synthetic construction steps, proofs, and chapter indices
└── scripts/      # Headless Tart VM + RFB VNC automation & live ffmpeg recorder
```

## Roadmap Across *College Geometry*

- [x] **Toolkit:** Master 7-tool GSP Custom Tools Library (`tools/CollegeGeometryTools.gsp`)
- [x] **Chapter I:** Geometric Constructions *(100% complete — all 187 exercises + demo, sketches, videos & proofs)*
- [x] **Chapter II:** Similitude and Homothecy *(100% complete — all 64 exercises, sketches, videos & proofs)*
- [ ] **Chapter III:** Properties of the Triangle
- [ ] **Chapter IV:** The Quadrilateral
- [ ] **Chapter V:** The Simson Line
- [ ] **Chapter VI:** Transversals
- [ ] **Chapter VII:** Harmonic Division
- [ ] **Chapter VIII:** Circles
- [ ] **Chapter IX:** Inversion
- [ ] **Chapter X:** Recent Geometry of the Triangle

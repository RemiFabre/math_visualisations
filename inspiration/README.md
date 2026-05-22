# Must-Watch / Must-Read Inspiration URLs

Top-10 resources from the reference-channels research, organized by what we want to learn from each for the darts explainer project.

---

## 1. What to learn: How to visualize probability distributions and transforms with Manim

**3Blue1Brown — Essence of Linear Algebra (playlist)**
https://www.youtube.com/playlist?list=PLZHQObOWTQDPD3MizzM2xVFitgF8hE_ab

Every concept gets a geometric home. The "matrix as transformation of space" move is directly applicable: show how the von Mises / bivariate normal throw distribution warps as parameters change. Watch chapters 3 (Linear Transformations) and 4 (Matrix Multiplication) specifically.

---

## 2. What to learn: How to build a scroll-driven interactive physics simulation in raw JavaScript/WebGL

**Bartosz Ciechanowski — Mechanical Watch**
https://ciechanow.ski/mechanical-watch/

The gold standard for interactive technical writing. Study how he gates information behind scroll position, how he uses a single clean canvas per diagram rather than a full web app, and how his pastel palette keeps 100+ interactive diagrams from becoming visually overwhelming. The bicycle and GPS articles are also essential reads.

---

## 3. What to learn: How to turn an algorithm into a compelling video narrative

**Reducible — The Fast Fourier Transform: Most Ingenious Algorithm Ever?**
https://www.youtube.com/watch?v=h7apO7q16V0

Excellent model for the "setup → core insight → worked example → generalization" narrative arc. Watch how every array operation is shown as a colored-block animation before the code appears. The source code is also public (https://github.com/nipunramk/Reducible) — worth reading the Manim scenes.

---

## 4. What to learn: How to make abstract math feel physically real

**Veritasium — Math Has a Fatal Flaw (Gödel's Incompleteness)**
https://www.youtube.com/watch?v=HeQX2HjkcNo

Benchmark for the "concrete metaphor first, abstraction second" approach. The card-trick proof structure is a transferable template: give the viewer a tangible object to manipulate before introducing the formal machinery.

---

## 5. What to learn: How to build an interactive "playable" explainer with minimal code

**Nicky Case — The Evolution of Trust**
https://ncase.me/trust/

The definitive example of "game theory as interactive comic." For the darts project: study how each interactive moment teaches exactly one concept, how the UI is stripped to a single parameter, and how the public-domain code (https://github.com/ncase) can be adapted. The Parable of the Polygons (https://ncase.me/polygons/) is equally worth reading.

---

## 6. What to learn: How a solo creator can produce simulation-based videos affordably

**Primer — Simulating Natural Selection**
https://www.youtube.com/watch?v=0ZGbIKd0XrM

Shows that caption-driven (no voiceover) simulation videos can be deeply engaging. The Godot-based tooling (https://github.com/Primer-Learning/PrimerTools) is open-source and adaptable for a darts Monte Carlo simulator. Note how the distribution of creature traits emerges visually before any statistics are stated.

---

## 7. What to learn: How to present dense statistical content without losing a general audience

**StatQuest — Neural Networks playlist (start with part 1)**
https://www.youtube.com/playlist?list=PLblh5JKOoLUIxGDQs4LFFD--41Vzf-ME1

Josh Starmer's Keynote-only workflow proves that production quality matters less than pedagogical clarity. Watch for: color-coded variable introduction, "pause-and-confirm" summary slides, and the BAM! reinforcement pattern. The "How to Make Your Own StatQuest" video (https://www.youtube.com/watch?v=crLXJG-EAhk) explains his full process.

---

## 8. What to learn: How to use a game engine as a live visualization medium

**Sebastian Lague — Coding Adventure: Ray Tracing**
https://www.youtube.com/watch?v=Qz0KTGYJtUk

The clearest demonstration that Unity's Scene view, recorded with a screen capture, IS a valid explainer medium. Every parameter is exposed as a Unity handle or slider. For darts: replace the ray tracer with a throw simulator and use the same "build it incrementally, show results at each step" structure. All code is at https://github.com/SebLague.

---

## 9. What to learn: How to blend physical footage with motion graphics for maximum impact

**Welch Labs — Imaginary Numbers Are Real (full series)**
https://www.youtube.com/playlist?list=PLiaHhY2iBX9g6KIvZ_703G3KJXapKkNaF

The history-first, multi-part structure is directly applicable to a darts explainer: "Why did gamblers in 1700s need probability? → Bernoulli's work → modern distribution theory." The overhead camera rig + Cinema 4D compositing technique is documented in the Welch Labs blog. Companion code: https://github.com/stephencwelch/Imaginary-Numbers-Are-Real.

---

## 10. What to learn: How to build reusable mathematical visualization components for the web

**Distill.pub — The Building Blocks of Interpretability**
https://distill.pub/2018/building-blocks/

The technical approach (D3.js + custom CSS web components + interactive SVG) is well-documented in the Distill authoring guide (https://distill.pub/guide/) and the GitHub organization (https://github.com/distillpub). The interactive "feature visualization" diagrams are the closest existing work to what a darts throw-distribution explorer would look like.

---

*See `/docs/reference-channels.md` for full creator profiles, tooling details, and style taxonomy.*

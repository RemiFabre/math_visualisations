# Darts Visualization — Research & Ideas

> Research file for the Monte Carlo darts explainer video.
> Working directory: `projects/darts/`

---

## 1. Prior Work

### 1.1 The Foundational Paper

**"A Statistician Plays Darts"**
Ryan J. Tibshirani, Andrew Price, Jonathan Taylor
*Journal of the Royal Statistical Society, Series A (Statistics in Society)*, Vol. 174, No. 1, pp. 213–226, January 2011.
- Paper PDF: https://www.stat.cmu.edu/~ryantibs/papers/darts.pdf
- Project page (applet, R package, animated movies): https://www.stat.cmu.edu/~ryantibs/darts/
- Wiley: https://rss.onlinelibrary.wiley.com/doi/abs/10.1111/j.1467-985X.2010.00651.x

**Mathematical model:**

Each throw is modelled as a 2D Gaussian centred at the aim point μ ∈ ℝ²:

```
X ~ N(μ, Σ)
```

where Σ is the 2×2 throw covariance (can be anisotropic). The expected score for aiming at μ is:

```
E[s(μ)] = ∫∫ s(x) · φ(x; μ, Σ) dx
```

where s(x) is the (discontinuous, piecewise-constant) scoring function of the board and φ is the bivariate Gaussian density. Because s is piecewise constant, the integral reduces to:

```
E[s(μ)] = Σ_k  score_k · P(X ∈ region_k)
```

where region_k is one of the ~62 scoring zones (20 singles, 20 doubles, 20 triples, outer bull 25, inner bull 50, miss 0).

Each probability is computed by integrating the Gaussian over that polygon — done efficiently via 2D FFT convolution on a rasterised board, or analytically for simple shapes.

**Optimal aim:**

```
μ*(Σ) = argmax_{μ}  E[s(μ)]
```

**EM algorithm for personalisation:** The paper's main applied contribution is an EM algorithm that estimates a player's personal Σ from their past throw locations, then outputs a custom heatmap and optimal aim point.

**Key results:**
- For small σ: aim at triple 20 (highest single-dart value = 60).
- At σ ≈ 17 mm: optimal aim jumps discontinuously from triple 20 to triple 19 (triple 19 has neighbors 3 and 7, vs. triple 20's neighbors 1 and 5 — net +4 on misses).
- As σ grows further: optimal aim drifts inward toward the bull, following a curved path through the lower-left quadrant of the board, to minimize the probability of a complete miss (score 0).
- For very large σ: aim near the bullseye (maximize expected score given near-uniform landing distribution, weighted toward center).

**Supplement:** Includes an analysis of alternative dartboard number arrangements (rearranging sectors to make the game harder for experts).

---

### 1.2 Follow-up Academic Work

**"Maximum Expected Reward Lines If Non Specialist (for darts)"**
Merlin Füllgraf & Jochen Gemmer
*arXiv:2403.20060*, submitted 29 March 2024, revised 28 April 2024.
https://arxiv.org/abs/2403.20060

Extends Tibshirani et al. to anisotropic covariance (σ_x ≠ σ_y). Introduces "Maximum Expected Reward Lines" (MERL) — contours of board regions that maximise E[s] for a given anisotropic accuracy profile. Compares MERL strategy against always-aim-T20 and always-aim-bull baselines. More realistic for most players (vertical spread tends to exceed horizontal spread).

---

### 1.3 Blog Posts & Interactive Demos

**DataGenetics — "A Geek Plays Darts"** (January 2012)
http://www.datagenetics.com/blog/january12012/index.html
*(Note: certificate may be expired; also mirrored via Google cache)*

Independently arrives at the same result as Tibshirani et al. Shows:
- For σ = 17 mm, best expected single-dart score ≈ 19.76, achieved aiming at triple 19.
- At σ = 0: E[s] = 60 aiming anywhere inside triple 20 ring.
- As σ increases: optimal aim traces a path from T20 → T19 → lower-left arc → bull.
- "Sharp elbow" in the E[s] vs. σ curve near σ ≈ 20 mm — skill cliff where marginal precision matters most.
- Rich color heatmaps for many σ values, well-suited as reference visuals.

**Michael Cole — "How do I throw high scoring darts?"**
https://mjc239.github.io/maximising-single-dart/
Implements Tibshirani's method with Python/FFT. Includes heatmaps for different σ values and a Quadro-board extension. Shows the T20→T19 transition clearly. Good code-level reference.

**T-Tested — "A Statistician's Guide to Playing Darts"**
https://www.ttested.com/guide-to-darts/
Summary of Tibshirani et al. with discussion of the "skill elbow" and practical implications.

**The Physics Virtuosi — "Darts"**
https://thephysicsvirtuosi.com/posts/old/darts/
Physics-first approach, identical Gaussian model. Key quote on the optimal-aim trajectory: it follows "a curvy sort of root along the bottom left quadrant" rather than a direct line to center.

**FlowingData — "Optimized dart throwing and other games"** (January 2012)
https://flowingdata.com/2012/01/17/optimized-dart-throwing-and-other-games/
Coverage linking to DataGenetics; places it in context of similar optimization-over-game-boards problems.

**Hacker News thread** on the Python heatmap analysis:
https://news.ycombinator.com/item?id=2105669
Notable: a practicing dart player confirms vertical spread > horizontal spread in practice; others question Gaussian assumptions.

---

### 1.4 YouTube / Video

**"Darts in Higher Dimensions" — Numberphile ft. 3Blue1Brown**
https://www.youtube.com/watch?v=6_yU9eJ0NxA
*Different problem* (shrinking bullseye game → higher-dimensional sphere volumes), but same aesthetic target audience. No Monte Carlo heatmap content. Relevant as evidence that darts + math is a proven YouTube formula.

No Manim-based dartboard optimal-aim video was found in the search. **This is a gap we can fill.**

---

### 1.5 GitHub Repositories

| Repo | Language | Approach | Notes |
|------|----------|----------|-------|
| [tjboller/Optimal_Darts](https://github.com/tjboller/Optimal_Darts) | Jupyter/Python | Probabilistic expected score | Has dartboard.png, single notebook |
| [zoelgriffiths/Darts](https://github.com/zoelgriffiths/Darts) | Python | MC simulation, 10k throws/aim | Produces MP4 animation; has `draw_dartboard.py` |
| [janoleko/DartsOptimizeR](https://github.com/janoleko/DartsOptimizeR) | R | EM-based, follows Tibshirani | R Shiny interface |
| [LinneaFranssen/DartsMonteCarloSimulation](https://github.com/LinneaFranssen/DartsMonteCarloSimulation) | Python | Full 501 game MC, intelligent strategy | 2-player game, not just 1-dart optimization |
| [cran/darts](https://github.com/cran/darts) | R | Official Tibshirani R package | Archived from CRAN 2022-03-06; has `drawHeatmap`, `drawAimSpot`, EM functions |

Our repo is unique in using a **full 2×2 covariance matrix** (anisotropic) and targeting a **video explainer with Manim**.

---

## 2. Standard Dartboard Geometry

### 2.1 Authoritative Source

World Darts Federation (WDF) Playing and Tournament Rules, 20th revised edition (2018):
https://dartswdf.com/storage/uploads/fb05b306-c92c-4f08-b512-affb092a1b3d/2018-02-28_WDF_Playing_and_Tournament_Rules_rev20.pdf

Additional verified source: https://www.dimensions.com/element/dartboard

### 2.2 Ring Radii (from center of bull, mm)

All measurements are to the **outside edge** of the wire unless noted.

| Zone | Radius to outer edge (mm) | Derived inner edge (mm) | Notes |
|------|--------------------------|-------------------------|-------|
| Inner bull (double bull, 50 pts) | 6.35 | 0 | diameter = 12.7 mm |
| Outer bull (single bull, 25 pts) | 15.9 | 6.35 | diameter = 31.8 mm |
| Inner single area | — | 15.9 | large scoring singles |
| Inner edge of treble ring | 99.0 | 15.9 | = 107 − 8 mm |
| Outer edge of treble ring | 107.0 | 99.0 | width = 8 mm ± 0.2 mm |
| Outer single area | — | 107.0 | large scoring singles (outer) |
| Inner edge of double ring | 162.0 | 107.0 | = 170 − 8 mm |
| Outer edge of double ring | 170.0 | 162.0 | width = 8 mm ± 0.2 mm; this is the scoring boundary |
| Playing surface radius | 170.0 | — | = 340 mm diameter |
| Board total diameter | 225.5 | — | = 451 mm (includes surround) |

WDF tolerances: double/treble ring width 8.0 ± 0.2 mm; bull inner diameter 12.7 ± 0.2 mm; outer bull 31.8 ± 0.3 mm; double ring outer-to-center 170.0 ± 0.2 mm; treble ring outer-to-center 107.0 ± 0.2 mm.

Darts landing outside 170 mm radius score 0.

### 2.3 Sector Angular Layout

20 sectors, each spanning **18°** (= 360°/20). Starting from top (12 o'clock = 0°), going **clockwise**:

```
Position:  1   2   3   4   5   6   7   8   9  10  11  12  13  14  15  16  17  18  19  20
Sector:   20   1  18   4  13   6  10  15   2  17   3  19   7  16   8  11  14   9  12   5
```

Sector center angles (clockwise from top, degrees):

| Sector # | Value | Center angle (°) |
|----------|-------|-----------------|
| 1 | 20 | 0 |
| 2 | 1 | 18 |
| 3 | 18 | 36 |
| 4 | 4 | 54 |
| 5 | 13 | 72 |
| 6 | 6 | 90 |
| 7 | 10 | 108 |
| 8 | 15 | 126 |
| 9 | 2 | 144 |
| 10 | 17 | 162 |
| 11 | 3 | 180 |
| 12 | 19 | 198 |
| 13 | 7 | 216 |
| 14 | 16 | 234 |
| 15 | 8 | 252 |
| 16 | 11 | 270 |
| 17 | 14 | 288 |
| 18 | 9 | 306 |
| 19 | 12 | 324 |
| 20 | 5 | 342 |

**Design rationale:** High-value sectors (18, 19, 20) are flanked by low-value sectors (1, 3, 4, 5, 7) to punish imprecision. This is the arrangement attributed to Brian Gamlin (c. 1896, Bury, England) — though the historical attribution is contested.

Notable adjacencies:
- 20 is flanked by **1** and **5** (average miss penalty = 3 pts below 20)
- 19 is flanked by **3** and **7** (average miss penalty = 9 pts below 19, but only −4 below 20)
- This is why T19 beats T20 for imprecise players: 19's neighborhood is less punishing.

### 2.4 Coordinate Convention for Code

Use a right-handed coordinate system with origin at board center:
- +x = right
- +y = up (toward sector 20)
- Angle 0 = top = sector 20 center → measured clockwise (or use standard math angles with rotation)

In polar form: a point at radius r and clockwise angle θ from top falls in sector number `floor(θ/18°) mod 20 + 1` (using the table above).

---

## 3. Visual Ideas Catalogue

### 3.1 The Dartboard Itself

**What:** Vector-art dartboard. 20 radial sectors × 5 ring zones = 100 scoring polygons + 2 bull zones + miss area. Each zone color-coded by score (or by traditional black/white/red/green coloring).

**Traditional coloring:**
- Single areas alternate black and white (or cream/black)
- Treble ring: red (odd sectors) / green (even sectors) alternating
- Double ring: same alternating red/green
- Outer bull: green
- Inner bull: red

**Best tool:** Manim `Sector`, `Arc`, `AnnularSector` or manual polygon construction. Alternatively, render in matplotlib with `PatchCollection` for the static board, then import into Manim as SVG. Build once as a `VGroup` so the whole board is one reusable object.

**ASCII sketch:**
```
        20
    5      1
  12          18
9                4
  14          13
    11      6
  8          10
    16      15
  7            2
    19      17
        3
```
(Rough — actual angles from table above)

---

### 3.2 Single Throw Animation

**What:** Aim point (crosshair or dot) + covariance ellipse → dart flies in → lands at sampled point → zone lights up with score pop-up.

**Animation steps:**
1. Show board. Place aim-point crosshair at T20 center.
2. Draw 2σ covariance ellipse (possibly anisotropic) around aim point.
3. Sample one point from N(μ, Σ). Animate dart traveling to that point (straight line or slight arc).
4. Landing zone flashes; score number (+60, +19, etc.) floats up and fades.

**Best tool:** Manim. The ellipse is `Ellipse` scaled and rotated by Σ's eigenvectors. Dart travel is `MoveAlongPath` or simple `animate.move_to`.

---

### 3.3 Swarm of N Samples (~1000 dots)

**What:** 1000 darts thrown from the same aim point, accumulating one-by-one (or in batches of 50). Watch the cloud of dots build up and reveal the shape of the Gaussian.

**Animation steps:**
1. First 10 darts arrive one by one (clearly showing scatter).
2. Then batches of 50, then 100, until 1000 dots are on board.
3. Optionally fade early dots slightly so the density distribution is visible.
4. Overlay a 2σ ellipse: ≈95% of dots should land inside.
5. Show running mean expected score updating in a counter.

**Best tool:** Manim with `Dot` objects or a `numpy` scatter rendered as `ImageMobject` for performance at N=1000+. The counter is a `DecimalNumber` with `become()`.

---

### 3.4 Covariance Ellipse Overlaid on Board

**What:** The 2σ confidence ellipse of the throw distribution, drawn on top of the board, showing which zones the player realistically threatens.

**Details:**
- Ellipse axes = 2× eigenvalues of Σ, rotated by eigenvectors.
- For isotropic Σ = σ²I: circle of radius 2σ.
- Show isotropic case first, then morph to anisotropic (wider vertically).
- Annotate: "throws land inside this ellipse 95% of the time."

**Best tool:** Manim `Ellipse` + `Transform`/`ReplacementTransform` for morphing.

---

### 3.5 Heatmap of Expected Score

**What:** For a fixed Σ, color every pixel (x, y) on the board disk by E[s(μ=(x,y))]. This is the "score landscape" the player is navigating.

**Details:**
- X-Y grid over the 170 mm board disc.
- Color scale: low score = dark blue/purple, high score = yellow/white (viridis or inferno).
- Circular mask: pixels outside 170 mm radius are grey or transparent.
- Hot spots: T20 zone (and/or T19 depending on σ) glow brightest.
- Argmax point marked with a white pin/star.

**Best tool:** Render as `numpy` array → `PIL` image → `ImageMobject` in Manim. The masking is a simple `r > 170` threshold.

---

### 3.6 Argmax Pin Moving as σ Scales

**What:** The heatmap background smoothly changes as σ sweeps from small to large. The argmax pin moves in real time.

**Animation steps:**
1. σ = 5 mm: heatmap is nearly a flat indicator map; pin sits on T20 center.
2. σ slowly increases. Heatmap smooths out. Pin stays at T20.
3. At σ ≈ 17 mm: **sharp jump** — pin leaps to T19. This is the reveal moment.
4. σ continues to grow: pin drifts along the lower-left quadrant arc toward the bull.
5. At σ ≈ 80–100 mm: pin is nearly at center.

**Best tool:** Manim `ValueTracker` for σ. Each frame: recompute heatmap numpy array, update `ImageMobject`, update pin position. Pre-compute the argmax trajectory and interpolate. Add a σ readout label updating live.

---

### 3.7 The Trajectory Curve of Optimal Aim (the Money Shot)

**What:** A single static or animated image showing the **path** traced by μ*(σ) as σ sweeps from near-0 to ~150 mm.

**Shape of the trajectory (from DataGenetics, Physics Virtuosi, and mjc239):**
- Starts at T20 center (top of board, ~170 mm from center, to the left since 20 is at top).
- At σ ≈ 17 mm: discontinuous jump leftward and slightly downward to T19 center.
- From T19: smooth arc curving inward and toward the board center, passing through the bottom-left quadrant.
- The path is NOT a straight line to center. It meanders through high-value lower regions.
- Ends at/near bull (0,0) for very large σ.

**Visually:** A curved arrow or colored path (color = σ value on a gradient scale) drawn on the board face. The discontinuous jump at σ = 17 mm can be shown as a dashed gap or a jump animation.

**Best tool:** Manim `ParametricFunction` or `VMobject.set_points_smoothly` for the path. Color the path by σ using a gradient stroke. Show the jump as a dashed segment or `Flash` effect.

---

### 3.8 Side-by-Side Comparison: Optimal vs. Naive (Bullseye) Aim

**What:** Two dartboards side-by-side. Left: player always aims at bullseye. Right: player aims at μ*(σ). A bar or running counter shows cumulative expected score per dart over many throws. The right side wins — by how much depends on σ.

**Details:**
- At σ = 5 mm: naive bull gives ~50 pts/dart; optimal T20 aim gives ~59 pts/dart (huge gap).
- At σ = 100 mm: both converge near ~12–15 pts/dart (smaller gap).
- Show this as an animated graph: E[s] vs. σ for both strategies plotted side by side.

**Best tool:** Manim `Axes` + `ParametricFunction` for two curves; animate drawing them simultaneously.

---

### 3.9 3D Surface Plot: Expected Score over (aim_x, aim_y)

**What:** A 3D surface z = E[s(x, y)] for a fixed Σ. The surface has sharp cliffs at zone boundaries (because the scoring function is piecewise constant), producing a jagged plateau landscape.

**Details:**
- Peaks: spikes at triple rings (60 for T20, 57 for T19, etc.).
- The argmax is the highest peak on the surface.
- As σ grows, the surface smooths out: cliffs blur, peaks merge, the landscape flattens.
- Animate: σ slider smoothly morphs the surface from jagged to smooth.
- Moving cursor = argmax position.

**Best tool:** matplotlib `plot_surface` with a moving highlight, exported as MP4 and composited in Manim; or Manim's `ThreeDScene` with a `Surface` mobject (more work but consistent style).

---

### 3.10 Additional Visual Ideas

**Scoring function visualization:**
A polar-coordinate bar chart around the board showing score(θ, r) — a kind of "score topography" in 2D polar coords. Shows why the board is "adversarially designed."

**Running expected-score counter:**
A large number that updates as darts accumulate in the swarm scene. Converges to the theoretical E[s(μ, Σ)]. Builds intuition for Monte Carlo convergence.

**Anisotropic covariance demo:**
Show how a player with more vertical spread (σ_y > σ_x) should shift their aim slightly compared to the isotropic case.

**Score-weighted density map:**
Instead of plotting dart landing positions, multiply each landing position's probability by the score earned there. The integral of this map = E[s]. Watching it build up shows which parts of the board "matter."

**Sector-neighbor graph:**
A diagram showing each sector and its two neighbors, with the neighbor-penalty annotated. Instantly explains T19 > T20 for imprecise players.

---

## 4. Color Palette Suggestions

### Palette A — "Neon Dartboard" (Dark + Vivid)

Inspired by a real dartboard in a dimly-lit pub, with neon heatmap overlay.

```
Background (void/miss area):  #0D0D0D  (near-black)
Board surround:                #1A1A2E  (deep navy)
Single areas (dark):           #2D2D2D  (dark charcoal)
Single areas (light):          #E8DCC8  (cream)
Treble ring red:               #C0392B  (deep red)
Treble ring green:             #1E8449  (forest green)
Double ring red:               #E74C3C  (bright red)
Double ring green:             #27AE60  (bright green)
Outer bull:                    #27AE60
Inner bull:                    #E74C3C

Heatmap (low → high):
  Low:   #0D0D0D  →  #1A1A6B  →  #6B1A6B  →  #C0392B  →  #F39C12  →  #FFEB3B  :High
  (Essentially: inferno colormap — black → purple → red → orange → yellow)

Argmax pin / cursor:           #FFFFFF  (white star)
Covariance ellipse:            #00FFFF  (cyan, high contrast on dark board)
σ value readout text:          #ECEFF1  (near-white)
```

**Mood:** Cinematic, high-contrast, works in dark-mode YouTube thumbnails.

---

### Palette B — "3Blue1Brown Paper" (Light + Academic)

Inspired by 3b1b's early videos and mathematical writing.

```
Background:                    #FAFAFA  (paper white)
Board face (singles dark):     #2C2C2C  (near-black)
Board face (singles light):    #F5F5DC  (beige/cream)
Treble red:                    #B03A2E
Treble green:                  #1A5276
Double red:                    #B03A2E
Double green:                  #1A5276
Outer bull:                    #1A5276
Inner bull:                    #B03A2E

Heatmap:     viridis or plasma (matplotlib defaults — familiar to technical audience)
  Low:       #440154  →  #31688E  →  #35B779  →  #FDE725  :High

Aim point:                     #E74C3C  (red dot — classic 3b1b)
Covariance ellipse:            #3498DB  (blue)
Text / LaTeX:                  #2C3E50  (dark slate)
```

**Mood:** Clean, mathematical, accessible, matches the repo's stated 3b1b aesthetic goal.

---

### Palette C — "Heatmap First" (White Board + Vivid Score Overlay)

The dartboard itself is rendered mostly grey/white (wire-frame style), so the **heatmap overlay is the hero**.

```
Board structure (wire/lines):  #AAAAAA  (light grey)
Sector text labels:            #333333
Background:                    #1C1C1C  (dark grey, not black)

Heatmap (score landscape):
  0  pts:  #2C3E50  (dark blue-grey, "cold")
  10 pts:  #1A5276
  20 pts:  #117A65
  30 pts:  #1E8449
  40 pts:  #D4AC0D  (golden)
  50 pts:  #E67E22  (orange)
  60 pts:  #E74C3C  (red peak — triple rings)

Optimal aim pin:               #FFFFFF  with glow  #FFD700
Trajectory line:               #FFD700  → #E74C3C  (gold-to-red gradient by σ)
Ellipse:                       #00E5FF  (electric cyan)
σ readout:                     #ECEFF1
```

**Mood:** Data-journalism style, emphasizes the score landscape as the main subject. The board geometry is scaffolding; the heat is the story.

---

## 5. Narrative Arc Suggestions

### Arc A — "The Wrong Question"

**Cold open:** Phil Taylor (or a generic expert) hits triple 20. "Everyone knows: aim for the triple 20. It's worth 60 points — the highest on the board."

**Setup:** But you're not Phil Taylor. Show a Gaussian spread overlaid on the board. Your dart doesn't land where you aim; it lands *near* where you aim.

**Puzzle:** Where *should* you aim, given your specific level of imprecision? This is an optimization problem. We need to maximize expected score, not max score.

**Build:** Show the Monte Carlo simulation accumulating. Show the heatmap forming. Show E[s] as a function of aim point. The argmax is... triple 20. Makes sense.

**Twist:** Now increase σ a little. Heatmap shifts. The argmax jumps — suddenly — from triple 20 to triple 19. Why? Because triple 20's neighbors are 1 and 5, but triple 19's neighbors are 3 and 7. The board is adversarially designed. [Show neighbor diagram.]

**Result:** The optimal aim trajectory as σ sweeps — a curved path from T20 → T19 → lower-left arc → bull. Show the σ value where *you* should switch strategies (T20 only beats T19 if you're within ~17 mm of your aim).

**Kicker:** Most recreational players have σ > 30 mm. If you're not competing professionally, you probably shouldn't be aiming at triple 20.

---

### Arc B — "The Monte Carlo Argument"

**Cold open:** "I'm going to throw a million darts." [Dots start accumulating on screen]

**Setup:** Explain the setup mathematically: aim point, Gaussian noise, score function. Each dart earns an expected value.

**Puzzle:** The expected score function E[s(μ)] is a landscape. We want its maximum. Let's visualize it.

**Build:** Sweep the aim point over the board. Watch the heatmap build up as a 2D expected-score map. Find the peak.

**Twist:** Now animate the heatmap as σ changes. The landscape morphs. The peak *moves*. At σ ≈ 17 mm it jumps. The trajectory of that peak — the "optimal aim path" — is the surprising result. It does not go straight to center. It curves through the lower-left of the board.

**Result:** Show the comparison curve: optimal aim vs. "always aim at bull" vs. "always aim at T20." The optimal strategy is clearly better, but by how much?

**Kicker:** The math also implies you should *estimate your own covariance* before choosing your aim. (Tibshirani's EM algorithm does this.)

---

### Arc C — "Math vs. Intuition"

**Cold open:** "What's the best dart strategy?" Poll the audience: (a) always aim at the bull, (b) always aim at triple 20, (c) it depends on your skill level.

**Setup:** The intuitive answer is (b). The wrong answer is (a). The correct answer is (c) — but the surprise is *how* it depends on skill.

**Puzzle:** Set up the math. Expected score. Optimization. Sweep heatmap.

**Build:** The key insight: the dartboard is adversarially arranged. High numbers have low-number neighbors. The board punishes imprecision. This is by design (Gamlin, ~1896). [Show the neighbor-penalty diagram.]

**Twist:** The optimal aim point for a σ = 20 mm player is *not* the bullseye (25 or 50 pts). It's triple 19. And for a σ = 10 mm player, it's still not the bullseye — it's triple 20. Aiming at the bull is almost never optimal for any σ.

**Result:** The only reason to aim at the bull is if you're so imprecise that you'd miss the board entirely if you aimed at a triple. That happens around σ ≈ 80–100 mm (basically throwing blind).

**Kicker:** Professional dart players have σ ≈ 5–10 mm. Beginners typically σ ≈ 30–50 mm. Where should *you* aim? [Interactive call-out.]

---

## 6. Math to Render on Screen

All equations should be rendered in LaTeX (Manim's `MathTex` or `Tex`).

```latex
% 1. Throw model
\mathbf{X} \sim \mathcal{N}(\boldsymbol{\mu}, \boldsymbol{\Sigma})

% 2. Covariance matrix (isotropic)
\boldsymbol{\Sigma} = \sigma^2 \mathbf{I} = \begin{pmatrix} \sigma^2 & 0 \\ 0 & \sigma^2 \end{pmatrix}

% 3. Covariance matrix (anisotropic / general)
\boldsymbol{\Sigma} = \begin{pmatrix} \sigma_x^2 & \rho\,\sigma_x\sigma_y \\ \rho\,\sigma_x\sigma_y & \sigma_y^2 \end{pmatrix}

% 4. Expected score (integral form)
\mathbb{E}[s(\boldsymbol{\mu})] = \int_{\mathbb{R}^2} s(\mathbf{x})\, \varphi(\mathbf{x};\,\boldsymbol{\mu}, \boldsymbol{\Sigma})\, d\mathbf{x}

% 5. Discrete decomposition
\mathbb{E}[s(\boldsymbol{\mu})] = \sum_{k} v_k \cdot \Pr(\mathbf{X} \in R_k)

% 6. Bivariate Gaussian density
\varphi(\mathbf{x};\,\boldsymbol{\mu}, \boldsymbol{\Sigma}) = \frac{1}{2\pi\sqrt{\det\boldsymbol{\Sigma}}} \exp\!\left(-\frac{1}{2}(\mathbf{x}-\boldsymbol{\mu})^\top \boldsymbol{\Sigma}^{-1}(\mathbf{x}-\boldsymbol{\mu})\right)

% 7. Optimal aim point
\boldsymbol{\mu}^*(\boldsymbol{\Sigma}) = \operatorname{argmax}_{\boldsymbol{\mu}}\; \mathbb{E}[s(\boldsymbol{\mu})]

% 8. Optimal aim as function of sigma (isotropic case)
\boldsymbol{\mu}^*(\sigma) = \operatorname{argmax}_{\boldsymbol{\mu}} \sum_{k} v_k \cdot \Phi\!\left(\boldsymbol{\mu},\,\sigma;\,R_k\right)

% 9. Monte Carlo estimator
\mathbb{E}[s(\boldsymbol{\mu})] \approx \frac{1}{N} \sum_{i=1}^{N} s(\mathbf{x}_i), \quad \mathbf{x}_i \sim \mathcal{N}(\boldsymbol{\mu}, \boldsymbol{\Sigma})

% 10. Covariance ellipse boundary (2-sigma)
(\mathbf{x} - \boldsymbol{\mu})^\top \boldsymbol{\Sigma}^{-1} (\mathbf{x} - \boldsymbol{\mu}) = 4
```

**Rendering notes:**
- Equation (4) is the most important and should get a dedicated slow-reveal moment.
- Equation (9) is the MC version — show it alongside the accumulating dot swarm.
- Equation (10) defines the ellipse shown on the board — can be displayed as a caption.
- Use `\boldsymbol` for vectors/matrices throughout for visual consistency.
- Keep font large enough to read at 1080p with a ~20% board overlay.

---

## 7. Open Questions for the User

1. **Length and format:** Target video length? (5 min "short explainer" vs. 15 min "full derivation" vs. 3 min TikTok/Shorts format?) This determines how much math to show vs. intuition to build.

2. **Isotropic vs. anisotropic covariance first?** Starting with σ²I is cleaner pedagogically; the 2×2 matrix is the natural generalization but adds visual complexity (the ellipse must be oriented). Does the video start with a circle and generalize, or go straight to the ellipse?

3. **Monte Carlo vs. analytical approach?** The code already uses Monte Carlo. The analytical FFT-convolution approach (Tibshirani) is more elegant for the video but harder to explain. Recommendation: *show* Monte Carlo visually, then reveal the analytical formula as the "exact same computation, faster."

4. **Single-dart or full game?** This analysis is for a single dart expected score. Does the video stay in the single-dart world (cleaner) or extend to full 501 strategy (much more complex — requires dynamic programming)?

5. **Interaction vs. linear video:** Is there appetite for an interactive web demo (Observable/D3.js or Streamlit) alongside the video? The sliders (σ_x, σ_y, ρ) are very natural here and would make a great companion piece.

6. **Which programming language to show on screen?** Python (numpy/scipy) for the simulation; Manim for animation? Or keep code entirely off-screen and let the math + visuals speak?

7. **Narrative focus:** Of the three arcs above (A: "The Wrong Question", B: "Monte Carlo Argument", C: "Math vs. Intuition"), which resonates most? Arc A is most story-driven; Arc B is most code/simulation-forward; Arc C is best for a general non-technical audience.

8. **Branding/style:** Match the existing repo's 3b1b aesthetic, or something more data-journalism (Economist/FiveThirtyEight) style? This drives palette choice.

---

*Last updated: 2026-05-22*

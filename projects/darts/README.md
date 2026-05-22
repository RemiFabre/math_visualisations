# Darts Monte Carlo — Project Entry Point

> First explainer video project in the `math_visualisations` repo.
> Research notes: [`docs/research-darts-viz.md`](../../docs/research-darts-viz.md)

---

## The Question

You aim a dart at a point **μ** on the board. Your throw isn't perfect — it lands at a random point **X** near where you aimed. Where should you aim to maximize your expected score?

The naive answer ("aim at triple 20, worth 60 points") is **wrong** for most players.

---

## The Math

### Throw Model

Each throw is a 2D Gaussian random variable:

```
X ~ N(μ, Σ)
```

- **μ ∈ ℝ²** — aim point (where you intend to throw)
- **Σ ∈ ℝ²ˣ²** — throw covariance (characterises your precision and any directional bias)

For an isotropic player: `Σ = σ²I` (single scalar σ, same spread in all directions).
For a more realistic player: `Σ` is a full 2×2 PSD matrix with potentially different horizontal/vertical spread and a correlation term.

### Expected Score

The expected score when aiming at **μ** is:

```
E[s(μ)] = ∫∫ s(x) · φ(x; μ, Σ) dx
```

where `s(x)` is the dartboard scoring function (piecewise constant, defined by zone geometry) and `φ` is the bivariate Gaussian density:

```
φ(x; μ, Σ) = (1 / 2π√det(Σ)) · exp(−½ (x−μ)ᵀ Σ⁻¹ (x−μ))
```

Because `s` is piecewise constant over ~62 scoring zones, the integral decomposes as:

```
E[s(μ)] = Σ_k  score_k · P(X ∈ zone_k)
```

**Monte Carlo estimate** (what the code does):

```
E[s(μ)] ≈ (1/N) Σᵢ s(xᵢ),   xᵢ ~ N(μ, Σ)
```

### Optimal Aim

```
μ*(Σ) = argmax_μ  E[s(μ)]
```

Computed by: sweep aim point over a grid covering the board → compute E[s] at each grid point → take argmax.

**Result as σ sweeps from 0 → ∞:**

| σ range | Optimal aim | Reason |
|---------|-------------|--------|
| σ < ~17 mm | Triple 20 centre | Hit T20 often enough that 60 pts/throw is best |
| σ ≈ 17 mm | **Jumps to Triple 19** | T19 neighbours (3, 7) are less punishing than T20 neighbours (1, 5) |
| 17 mm < σ < ~80 mm | Curved arc in lower-left quadrant | Drifts toward board centre to reduce P(miss=0) |
| σ > ~80 mm | Near bullseye | At near-random accuracy, centre of board minimises complete misses |

The transition at σ ≈ 17 mm is a **discontinuous jump** — the first and most surprising result.

The **trajectory of μ*(σ)** is the "money shot" of the video: a curved path from T20 → T19 → lower-left arc → bull, coloured by σ value.

---

## Standard Dartboard Specification

**Source:** WDF Playing and Tournament Rules (20th ed., 2018) + dimensions.com

### Ring Radii (from board centre, mm)

| Zone | Inner radius (mm) | Outer radius (mm) | Score |
|------|-------------------|-------------------|-------|
| Inner bull (double bull) | 0 | 6.35 | 50 |
| Outer bull | 6.35 | 15.9 | 25 |
| Inner single area | 15.9 | 99.0 | sector × 1 |
| Treble ring | 99.0 | 107.0 | sector × 3 |
| Outer single area | 107.0 | 162.0 | sector × 1 |
| Double ring | 162.0 | 170.0 | sector × 2 |
| Miss | > 170.0 | — | 0 |

Ring width (double and treble): **8.0 ± 0.2 mm**
Board playing surface diameter: **340 mm** (= 2 × 170 mm)
Board total diameter: **451 mm**

### Sector Layout (clockwise from top)

20 sectors × 18° each:

```
20 | 1 | 18 | 4 | 13 | 6 | 10 | 15 | 2 | 17 | 3 | 19 | 7 | 16 | 8 | 11 | 14 | 9 | 12 | 5
```

Top (12 o'clock) = centre of sector 20.

**Key adjacencies (high-value sectors):**
- 20 is flanked by **1** and **5** (low neighbours — punishes misses)
- 19 is flanked by **3** and **7** (better neighbours — that's why T19 beats T20 for σ ≥ 17 mm)
- 18 is flanked by **4** and **1**

### Coordinate Convention

Origin at board centre, +y = up (toward sector 20), +x = right.
A point at board coordinates (x, y) maps to polar (r = √(x²+y²), θ = atan2(x, y)) where θ is measured clockwise from +y.

---

## Storyboard Ideas

### Arc A — "The Wrong Question" (Recommended for first video)

1. **Cold open:** Expert player, "always aim at triple 20."
2. **Setup:** But you're not an expert. Your throw has Gaussian noise. Show scatter cloud.
3. **Puzzle:** Where *should* you aim? Formulate E[s(μ)] = ∫ s(x) φ(x; μ, Σ) dx.
4. **Build:** Monte Carlo dots accumulate. Heatmap forms. Pin at T20. Makes sense.
5. **Twist:** Increase σ. At σ ≈ 17 mm — PIN JUMPS to T19. Why? Neighbor penalty.
6. **Trajectory reveal:** Full path μ*(σ) drawn on board — curved arc, not straight to bull.
7. **Kicker:** Most rec players have σ > 30 mm. You probably shouldn't aim at T20.

### Arc B — "Monte Carlo Argument"

Lead with the simulation. Show N=1,000,000 darts, ask "what was the average score?" Then reframe as an optimization over aim point.

### Arc C — "Math vs. Intuition"

Lead with a poll: aim at (a) bull, (b) T20, (c) depends on skill. Walk through why (c) is right, and why "depends" means something specific and surprising.

---

## Key Visual Catalogue (Summary)

1. **Dartboard** — vector art, faithful geometry, traditional coloring
2. **Single throw animation** — aim crosshair → covariance ellipse → dart flies → zone lights up
3. **Swarm accumulation** — 1000 dots building up, ellipse overlay, running score counter
4. **Heatmap** — numpy array → `ImageMobject`, circular mask, inferno colormap
5. **Argmax pin moving** — `ValueTracker` for σ, pre-computed trajectory
6. **Trajectory curve** — the money shot; colour-graded by σ; discontinuous jump shown
7. **Side-by-side comparison** — optimal vs. naive curves on same axes
8. **3D surface** — E[s] as height over board; morphs from jagged to smooth as σ grows
9. **Neighbor-penalty diagram** — sector adjacency showing why T19 > T20 for imprecise players

---

## Open Questions

1. **Video length?** 5 min clean / 10–12 min full-depth / 3 min Short?
2. **Isotropic first, then anisotropic?** Or go straight to the 2×2 matrix?
3. **Show code on screen?** Python/numpy-facing or purely math+visuals?
4. **Single dart or full 501 game?** (Single dart = tractable; full game = dynamic programming)
5. **Interactive companion?** Streamlit/Observable slider demo for σ_x, σ_y, ρ?
6. **Which palette?** Dark neon (#0D0D0D bg + inferno heatmap) vs. 3b1b paper-white vs. data-journalism grey?
7. **Which arc?** A (story-driven), B (simulation-forward), or C (general audience)?

---

## References

- Tibshirani, Price, Taylor. "A Statistician Plays Darts." *JRSS-A*, 174(1):213–226, 2011.
  https://www.stat.cmu.edu/~ryantibs/papers/darts.pdf
- Tibshirani project page (applet, R code, movies): https://www.stat.cmu.edu/~ryantibs/darts/
- Füllgraf & Gemmer. "Maximum Expected Reward Lines If Non Specialist (for darts)." arXiv:2403.20060, 2024.
  https://arxiv.org/abs/2403.20060
- DataGenetics. "A Geek Plays Darts." 2012.
  http://www.datagenetics.com/blog/january12012/index.html
- Michael Cole. "How do I throw high scoring darts?" https://mjc239.github.io/maximising-single-dart/
- WDF Rules (2018): https://dartswdf.com/storage/uploads/fb05b306-c92c-4f08-b512-affb092a1b3d/2018-02-28_WDF_Playing_and_Tournament_Rules_rev20.pdf
- Dimensions.com dartboard: https://www.dimensions.com/element/dartboard
- GitHub: zoelgriffiths/Darts (Python MC): https://github.com/zoelgriffiths/Darts
- GitHub: tjboller/Optimal_Darts: https://github.com/tjboller/Optimal_Darts
- GitHub: cran/darts (Tibshirani R package): https://github.com/cran/darts

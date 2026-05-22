# Reference Channels — Technical Explainer Creators

A curated catalogue of the best technical-explainer creators and their tooling stacks, assembled as a reference for building animation/visualization tools for technical-video explainers (e.g., a darts explainer). Entries include confirmed or likely tooling with citations, representative URLs, and specific visual moves worth stealing.

---

## 1. 3Blue1Brown (Grant Sanderson)

**What they make:** High-quality animated mathematics explainers covering calculus, linear algebra, neural networks, topology, and more.

**Style signature:** Smooth vector animations on a near-black background (#1C1C2E or similar); every abstract concept gets a concrete geometric representation. Text and objects move as if they have mass — easing curves feel deliberate, never jittery. The pi-creature mascot provides emotional continuity.

**Confirmed tooling:**
- **Manim** — Grant's own Python library (https://github.com/3b1b/manim), confirmed in a dedicated Substack post and Lex Fridman podcast (#118). He uses Sublime Text with custom plugins for scene development. Source: https://3blue1brown.substack.com/p/how-i-animate-3blue1brown
- The community maintains **Manim Community Edition** (https://www.manim.community/) — better-documented fork, recommended for newcomers.
- All video source code is public: https://github.com/3b1b/videos

**Representative URLs:**
1. Essence of Linear Algebra (playlist): https://www.youtube.com/playlist?list=PLZHQObOWTQDPD3MizzM2xVFitgF8hE_ab — the canonical reference for matrix-as-transformation visualization
2. But what is a Neural Network? https://www.youtube.com/watch?v=aircAruvnKk — layered network diagram brought to life
3. Attention in transformers, visually explained (2024): https://www.youtube.com/watch?v=eMlx5fFNoYc

**What to steal for a darts explainer:**
- The "transform the space" move: show a coordinate plane warping to illustrate a mapping (e.g., trajectory → probability distribution).
- Color-coding objects throughout and having them persist across scenes — viewers track quantities without re-reading labels.
- Animating equations: individual terms highlight, scale, or move into position rather than appearing all at once.
- The background color (#1C1C2E near-black) makes bright colors pop without harsh contrast.

---

## 2. Reducible (Nipun Ramakrishnan)

**What they make:** In-depth computer science algorithm explainers — sorting, graph algorithms, FFT, PageRank — animated with exceptional clarity.

**Style signature:** Manim-clean with a heavy algorithmic-diagram flavor: arrays rendered as colored blocks, graphs as node-edge diagrams, pseudocode highlighted in sync with animation. Slower and more thorough than 3b1b; each operation is shown step by step.

**Confirmed tooling:**
- **Manim** (originally 3b1b's fork, later switched to **Manim Community Edition** for videos from October 2021 onward).
- All source code is public: https://github.com/nipunramk/Reducible — README explicitly documents the version transition.
- Some videos use the **Python Shapely** library for geometric operations (e.g., the GJK collision video).

**Representative URLs:**
1. The Fast Fourier Transform — Most Ingenious Algorithm Ever?: https://www.youtube.com/watch?v=h7apO7q16V0
2. How Computers Compress Text: Huffman Coding and Information Theory: https://www.youtube.com/watch?v=B3y0RsVCyrw
3. The Fascinating Programming of a Chess Engine: https://www.youtube.com/watch?v=U4ogK0MIzqk

**What to steal for a darts explainer:**
- Array/block diagrams with per-element color: adapt for "bins on a dartboard" or "throw distribution" histograms.
- Synchronized pseudocode highlight — show a formula while the corresponding geometric object lights up.
- Slow, deliberate step-through: teach one sub-concept per scene, never rush.

---

## 3. Acerola (Garrett Gunnell)

**What they make:** Deep-dive GPU/graphics programming videos — ambient occlusion, bloom, physically-based rendering, fog, hair simulation — aimed at game developers.

**Style signature:** Screen-recorded Unity/HLSL code editor alongside real-time shader output; informal, conversational tone with heavy use of side-by-side "before/after" comparisons. Overlaid text annotations appear mid-sentence. No heavy motion graphics — the GPU output IS the visualization.

**Confirmed tooling:**
- **Unity** + **HLSL / ShaderLab** — confirmed by GitHub (https://github.com/GarrettGunnell). Primary repos: `Post-Processing` (Unity post-processing pipeline), `CS2-Smoke-Grenades` (Unity C#), `Disney-PBR` (C#).
- Also uses **Godot** + **GDScript/GDShader** for some projects (e.g., `Acerola-Compute`).
- **AcerolaFX** (HLSL) — a suite of GShade shaders for Final Fantasy XIV, used as a personal testing ground.
- Video editing tool not publicly confirmed; likely standard screen-capture + editor (OBS + Premiere/DaVinci, inferred from production style).

**Representative URLs:**
1. I Tried Recreating CS2's Smoke Grenades: https://www.youtube.com/@Acerola_t (find on channel uploads)
2. How Game Engines Make Shaders Easy: https://www.youtube.com/watch?v=5y1Oin7CcI4
3. Everything You Need to Know About Post-Processing: https://www.youtube.com/@Acerola_t (see channel uploads playlist)

**What to steal for a darts explainer:**
- Side-by-side parameter sweep: show same scene with AO off vs. on — adapt to show dart trajectory with/without spin model.
- Real-time slider overlays that update the rendered output live — high engagement for interactive demos.
- The informal screen-recording aesthetic reads as "authentic" and reduces perceived production barrier.

---

## 4. Sebastian Lague

**What they make:** "Coding adventure" devlogs where a complete system (ray tracer, chess engine, fluid sim, terrain generator) is built from scratch inside Unity and C#, with beautiful rendered output.

**Style signature:** Unity's Scene view is itself the explainer medium — code panels side-by-side with 3D viewport, procedurally generated visuals. Clean, meditative pacing; Lague narrates his own confusion and discovery, making it feel like pair programming. Cinematic final renders of planets, fluid, and ray-traced scenes serve as the "wow" payoff.

**Confirmed tooling:**
- **Unity** + **C#** — all repos public at https://github.com/SebLague. Confirmed repos: `Marching-Cubes`, `Fluid-Sim`, `Chess-Coding-Adventure`, `Ray-Tracing`.
- Likely **Adobe Premiere** or **DaVinci Resolve** for editing (inferred from production quality; not publicly confirmed).
- No external animation libraries — Unity's own rendering IS the animation.

**Representative URLs:**
1. Coding Adventure: Ray Tracing: https://www.youtube.com/watch?v=Qz0KTGYJtUk
2. Coding Adventure: Simulating Fluids: https://www.youtube.com/watch?v=rSKMYc1CQHE
3. Coding Adventure: Optimizing a Ray Tracer (BVH): https://www.youtube.com/watch?v=C1H4zIiCOaI

**What to steal for a darts explainer:**
- The "build it to understand it" narrative arc — show the model being assembled, not just the finished result.
- Unity viewport as diagram: use gizmos, colored lines, and real-time parameter handles instead of a separate animation layer.
- The "before the optimization" vs. "after" reveal — powerful for showing complexity reduction.

---

## 5. Veritasium (Derek Muller)

**What they make:** High-budget science and engineering videos blending real-world footage, interviews, and motion-graphics explainer segments, aimed at broad audiences.

**Style signature:** Cinematic real-world footage anchors abstract explanations; motion graphics are polished but subordinate to narrative. 3D renders are photorealistic. Muller's on-screen presence grounds the content emotionally. Budget is the highest among independent science YouTubers.

**Confirmed tooling (from production credits and portfolio sites):**
- **After Effects** — primary motion graphics tool for animator Jonny Hyman (https://jonnyhyman.com/visuals), confirmed by his portfolio describing "hundreds of interlinked tracks."
- **Unreal Engine** — for 3D scene rendering (confirmed by Jonny Hyman portfolio).
- **DaVinci Resolve / Fusion** — compositing and color (Hyman portfolio).
- **Python** — data generation and simulation scripting (Hyman portfolio).
- **WebGL / GLSL** — some custom web renders.
- **Google Earth Studio** — geographic visualizations.
- **Space Engine** — star-field backgrounds.
- Jonny Hyman also built a proprietary tool **VerseView** for accurate astronomical ephemeris.
- Head of Animation: **Fabio Albertelli**. Additional animator: **Ivy Tello** (30+ episodes 2019–2026).
- Source: https://jonnyhyman.com/visuals, IMDB credits https://www.imdb.com/title/tt4424690/fullcredits/

**Representative URLs:**
1. Math Has a Fatal Flaw (Gödel): https://www.youtube.com/watch?v=HeQX2HjkcNo — exemplary motion-graphics-driven math explainer
2. Why Are 96,000,000 Black Balls on This Reservoir?: https://www.youtube.com/watch?v=uxPdPpi5W4o — live footage + animated overlay
3. The Logistic Map (chaos): https://www.youtube.com/watch?v=ovJcsL7vyrk

**What to steal for a darts explainer:**
- Anchor abstraction in physical reality: open with actual darts being thrown before going into the probability model.
- The "card trick" proof structure (from the Gödel video) — use a concrete physical metaphor to carry formal logic.
- Cinematic slow-motion footage as a "wow" interlude that resets viewer attention.

---

## 6. MinutePhysics (Henry Reich)

**What they make:** Short (2–5 min) animated physics explainers using hand-drawn whiteboard-style art.

**Style signature:** Continuous pencil-drawing aesthetic — lines appear as if being drawn in real time; colored pencil fill on white paper with crayola marker outlines. Very fast-paced with dense narration. Intentionally lo-fi; the roughness is the brand.

**Confirmed tooling:**
- **Crayola markers and colored pencils** on real paper, filmed with a **Canon T3i + 50mm lens on a copy stand** inside a light tent.
- **Adobe After Effects** — visual effects, compositing, and animation.
- **Adobe Premiere** — video/audio editing.
- **Adobe Photoshop** — digital drawing and still images.
- **iPad Pro + Pencil + Astropad** — used as a tablet for digital drawing.
- Source: MinutePhysics FAQ / "Tips to Creating Great Content" interview on YouTube (https://www.youtube.com/watch?v=zqfZs3Z7vy8).

**Representative URLs:**
1. Why is the Solar System Flat?: https://www.youtube.com/watch?v=tmNXKqeUtJM
2. How to Understand the Image of a Black Hole: https://www.youtube.com/watch?v=zUyH3XhpLTo
3. Special Relativity playlist: https://www.youtube.com/playlist?list=PLoaVOjvkzQtyjhV55wZcdicAz5KexgKvm

**What to steal for a darts explainer:**
- Sequential reveal: each line of a diagram appears as if drawn while speaking — cheap to produce, high comprehension.
- The "erase and redraw" correction: show the wrong model, scratch it out, replace — makes the correction memorable.
- Physical paper texture adds warmth; easy to replicate digitally with a paper texture overlay in After Effects.

---

## 7. Numberphile (Brady Haran)

**What they make:** Conversational mathematics videos featuring academic mathematicians discussing interesting problems, almost always on brown kraft paper.

**Style signature:** Brown kraft paper with marker drawings — intentionally gritty and tactile. Brady Haran chose brown paper to feel "more real" than a sterile whiteboard and to serve as a recognizable brand signature. Animations (when present) are by **Pete McPartlan** and are subordinate to the talking-head footage. Very informal; the math expert is the star, not the production.

**Confirmed tooling:**
- Brown kraft paper + colored markers — physical, confirmed by Brady Haran's blog (https://www.bradyharanblog.com).
- **Pete McPartlan** — staff animator (confirmed at https://www.numberphile.com/about).
- Video editing by Brady Haran; specific NLE not publicly confirmed (likely Premiere/Final Cut).
- Source: Numberphile About page, Brady Haran blog.

**Representative URLs:**
1. The Epic Circles video (featuring Norman Wildberger): https://www.youtube.com/watch?v=vJi3_znm7ZE — the most famous "brown paper masterpiece"
2. The Uncracked Problem with 33: https://www.youtube.com/watch?v=wymmCqLcfXU
3. Gödel's Incompleteness Theorem: https://www.youtube.com/watch?v=O4ndIDcDSGc

**What to steal for a darts explainer:**
- Rough paper as legitimacy signal: hand-drawn diagrams on real paper read as "professor explaining it to you" — less intimidating than polished CGI.
- The expert interview format — even a short clip of a real darts professional talking through shot selection adds credibility.
- Colored marker annotation on static diagrams: fast to produce, very readable on camera.

---

## 8. PBS Space Time

**What they make:** Graduate-level physics and cosmology explainers hosted by astrophysicist Matt O'Dowd, produced by PBS Digital Studios.

**Style signature:** Sophisticated motion graphics with a "textbook diagram come to life" aesthetic — Feynman diagrams, spacetime curvature illustrations, CMB maps. Dark backgrounds with glowing lines. More formal in tone than solo creators; the production has a studio polish.

**Confirmed tooling:**
- **Art direction and 3D animation: Aaron Halevy** — confirmed by his portfolio at https://www.aaronhalevy.com/project/space-time-show. Halevy handles art direction, research, design, animation, and color for each episode.
- Likely **Cinema 4D** and/or **Blender** for 3D (standard for PBS Digital Studios production workflow; not formally confirmed for this specific show).
- Likely **After Effects** for motion graphics compositing (standard for this production tier; not formally confirmed).

**Representative URLs:**
1. Does Time Really Flow?: https://www.youtube.com/watch?v=vGi1qnjM44Y
2. The Geometry of Causality: https://www.youtube.com/watch?v=1YFrISfN7jo
3. Are Space, Time, and Gravity All Just Illusions?: https://www.youtube.com/watch?v=XRr1kaXKBsU

**What to steal for a darts explainer:**
- Glowing diagram lines on dark background: high-contrast, cinematic, and easy to produce in After Effects or Manim.
- The "zoom into a region" camera move on a 2D diagram — focus viewer attention without cutting.
- Formal annotation style (SI units, subscripts): appropriate for a statistics/probability explainer that aims to feel rigorous.

---

## 9. Quanta Magazine (video channel)

**What they make:** Award-winning short animated explainer videos and documentaries on cutting-edge mathematics, physics, and biology, produced by the Simons Foundation.

**Style signature:** High-end studio motion graphics with a modern editorial design language — clean sans-serif type, bold color fields, 3D topology illustrations, and bespoke iconography. Closer to a major science museum's AV department than a solo YouTuber. Photorealistic renders appear occasionally.

**Confirmed tooling:**
- **Art Director: Samuel Velasco** (confirmed on About page, https://www.quantamagazine.org/about/).
- Production contact: video@quantamagazine.org.
- Specific NLE and 3D tool not publicly disclosed; likely **Cinema 4D + After Effects** based on the visual output (standard for editorial-quality science animation studios).
- The interactive article side of Quanta uses custom web development (D3.js-influenced, but not confirmed as a specific framework).

**Representative URLs:**
1. What Is a Particle?: https://www.youtube.com/watch?v=rZOcE9K7lWo (Quanta Science Channel)
2. How Infinite Series Reveal the Unity of Mathematics: https://www.quantamagazine.org/how-infinite-series-reveal-the-unity-of-mathematics-20220124/
3. The Map of Mathematics: https://www.youtube.com/watch?v=OmJ-4B-mS-Y (Quanta animated)

**What to steal for a darts explainer:**
- Bold typographic title cards with a single accent color — instant sense of editorial authority.
- Icon-driven infographics: each concept gets a simple icon that persists across the video.
- The Quanta color palette (midnight blue + coral + gold) is distinctive and readable on both dark and light backgrounds.

---

## 10. Bartosz Ciechanowski (ciechanow.ski)

**What they make:** Long-form interactive web articles explaining mechanical and physical systems — mechanical watches, GPS, bicycles, airfoils, cameras — at extraordinary depth and visual fidelity.

**Style signature:** Every scroll position reveals a new interactive 3D or 2D diagram controlled by the reader. Pastel color palette (soft blues, light greys, gentle yellows). The diagrams are not illustrations — they are runnable simulations. No video format at all: the article IS the interactive experience.

**Confirmed tooling:**
- **Custom JavaScript + WebGL** — hand-written, no external 3D library; confirmed by CSS-Tricks coverage (https://css-tricks.com/bartosz-ciechanowskis-interactive-blog-posts/) and Grokipedia entry noting "custom-coded interactive elements without relying on external frameworks."
- Each article takes many months; he describes each as a complete programming project.
- Patreon: https://www.patreon.com/ciechanowski

**Representative URLs:**
1. Mechanical Watch: https://ciechanow.ski/mechanical-watch/ — 100+ interactive diagrams of escapement, gear train, etc.
2. GPS: https://ciechanow.ski/gps/ — satellite geometry and signal timing visualized in 3D
3. Bicycle: https://ciechanow.ski/bicycle/ — gyroscopic effects, weight distribution, steering geometry

**What to steal for a darts explainer:**
- Scroll-driven reveal: each concept appears only when the reader reaches it, preventing cognitive overload.
- Persistent interactive parameters: let the reader change throw angle or release velocity and see the trajectory update in real time.
- The pastel palette on white backgrounds is readable and calm — no eye strain for long reads.
- "Dead reckoning" diagram style: show the object's state at t=0, t=1, t=2 as a sequence of ghost images on a single canvas.

---

## 11. Nicky Case

**What they make:** Interactive web "playable posts" and games that explain social dynamics, game theory, and systems thinking (e.g., Parable of the Polygons, The Evolution of Trust, Adventures with Anxiety).

**Style signature:** Cartoon-minimal characters and grid-world simulations the reader can poke and modify. Deliberately childlike art style (crayon-like fills, wobbly borders) to lower the intimidation threshold. The interaction IS the argument — the reader discovers the conclusion by playing.

**Confirmed tooling:**
- **Custom JavaScript / HTML5 Canvas** — confirmed by open-source code at https://github.com/ncase. The `ncase/polygons` repository is 49% JavaScript, 46% HTML, 5% CSS with no major framework dependency — raw canvas.
- All work is public domain (CC0), confirmed at https://ncase.me/.
- "Nutshell" — her own tool for expandable hyperlinks in web text (https://ncase.me/nutshell/).

**Representative URLs:**
1. Parable of the Polygons (with Vi Hart): https://ncase.me/polygons/
2. The Evolution of Trust: https://ncase.me/trust/
3. Adventures with Anxiety: https://ncase.me/anxiety/

**What to steal for a darts explainer:**
- "Try it yourself" interactivity embedded in the explanatory text: reader throws a simulated dart before seeing the statistics.
- The "what if you changed this parameter?" interface — expose one slider per concept, not a full dashboard.
- Deliberate lo-fi art as accessibility signal: makes the content feel approachable rather than academic.

---

## 12. StatQuest (Josh Starmer)

**What they make:** Statistics and machine learning tutorial videos (PCA, logistic regression, random forests, neural networks, transformers) for life scientists and ML beginners.

**Style signature:** Slide-based animation in **Apple Keynote** — colorful, bold-outlined shapes, hand-drawn-feeling arrows, and Josh's on-screen presence with his signature "BAM!" exclamations. Deliberately repetitive ("and again…"): each step restated in multiple ways. Very high information density per slide.

**Confirmed tooling:**
- **Apple Keynote** — confirmed: Josh does "everything in Keynote, using the default settings," including writing a 300+ page book in Keynote. Source: SuperDataScience podcast SDS-553 and StatQuest "How to Make Your Own StatQuest" video (https://www.youtube.com/watch?v=crLXJG-EAhk).
- Screen recording + audio narration; likely **QuickTime** or **Camtasia** for capture (not formally confirmed).

**Representative URLs:**
1. StatQuest: Neural Networks (playlist): https://www.youtube.com/playlist?list=PLblh5JKOoLUIxGDQs4LFFD--41Vzf-ME1
2. StatQuest: Principal Component Analysis (PCA): https://www.youtube.com/watch?v=FgakZw6K1QQ
3. StatQuest: Linear Regression: https://www.youtube.com/watch?v=7ArmBVF2dCs

**What to steal for a darts explainer:**
- Color-coded "legend build" — introduce each variable with a specific color, then reference that color throughout.
- The "pause and confirm" pattern: after each concept, a plain-English summary slide reinforces what just happened.
- Keynote is genuinely fast to iterate: for a darts explainer that needs many small diagrams, slide-based animation may beat Manim in time-to-publish.

---

## 13. Steve Brunton (Eigensteve)

**What they make:** University-quality lecture series on data-driven science and engineering — SVD, Fourier analysis, control theory, neural networks, sparse representations — aimed at engineering graduate students.

**Style signature:** **Lightboard** — transparent illuminated board filmed from behind, so Brunton appears in front of glowing equations and diagrams on a black background. Feels like a live lecture, not a produced video. MATLAB and Python code examples appear as screen inserts.

**Confirmed tooling:**
- **Lightboard** (confirmed by UW ME department feature: https://www.me.washington.edu/news/article/2020-10-27/eigensteve-brunton — "Brunton draws figures and equations on a colorful lightboard set against a black backdrop").
- **MATLAB** and **Python (matplotlib)** for code demonstrations — confirmed in course descriptions.
- Likely standard screen-capture for code segments; NLE not confirmed.

**Representative URLs:**
1. Data-Driven Science and Engineering (full playlist): https://www.youtube.com/playlist?list=PLMrJAkhIeNNQV7wi9r7Kut8liLFMWQOXn
2. SVD Intro: https://www.youtube.com/watch?v=gXbThCXjZFM
3. Fourier Analysis: https://www.youtube.com/watch?v=MB_dRNhJYs4 (from the same playlist)

**What to steal for a darts explainer:**
- The lightboard look: glowing chalk-style equations on black is achievable with a tablet + OBS compositing, or even with After Effects "glow" on drawn paths.
- "Build the equation term by term" — write each symbol separately while explaining it; stops viewers from reading ahead.
- Confidence from mathematical rigor: citing the actual formula (e.g., von Mises distribution) rather than hand-waving gives the explainer credibility with technical audiences.

---

## 14. Distill.pub (archive, 2016–2021)

**What they make:** Peer-reviewed interactive ML research articles — attention mechanisms, feature visualization, differentiable programming — published as web documents rather than PDFs.

**Style signature:** Clean academic web layout (monospace code + serif body text) punctuated by bespoke interactive diagrams. D3.js-driven charts that respond to hover and click. Animations illustrate backpropagation, attention patterns, and neural network activations in ways static figures cannot.

**Confirmed tooling:**
- **D3.js** — explicitly recommended in the Distill authoring guide (https://distill.pub/guide/). The R-based `distill` package supports D3 via `r2d3`.
- **Custom CSS framework + web components** — the Distill template ships its own component library (https://github.com/distillpub).
- Created by **Shan Carter, Ludwig Schubert, and Christopher Olah** with significant contributions from researchers at Google Brain and OpenAI.
- Source: https://distill.pub/guide/, https://github.com/distillpub

**Representative URLs:**
1. Attention and Augmented Recurrent Neural Networks: https://distill.pub/2016/augmented-rnns/
2. Feature Visualization: https://distill.pub/2017/feature-visualization/
3. The Building Blocks of Interpretability: https://distill.pub/2018/building-blocks/

**What to steal for a darts explainer:**
- The "alongside the text" diagram: a fixed sidebar figure updates as you scroll — D3 or plain canvas with IntersectionObserver.
- Hover-to-highlight: mouseover a term in the equation and the corresponding diagram element highlights.
- The academic citation style applied to a lay-explainer makes the content feel authoritative.

---

## 15. CodeParade

**What they make:** Mathematical and algorithmic experiments as interactive games — non-Euclidean worlds, marble-on-fractals games, Marble Marcher, Hyperbolica — with devlog videos explaining the math.

**Style signature:** The game IS the explainer: real-time rendering of non-Euclidean geometry or fractal landscapes. Ray-marching and shader-heavy. The "wow" visual experience precedes the explanation. Custom C++ / OpenGL with open-source code.

**Confirmed tooling:**
- **C++ / OpenGL** — confirmed by GitHub (https://github.com/HackerPoet). Repository `NonEuclidean` is a non-Euclidean rendering engine in C++ OpenGL; `Marble-Marcher` source is also there.
- Real-time ray-marching written from scratch (confirmed in Q&A interview with Game Developer Magazine: https://www.gamedeveloper.com/design/q-a-the-mind-bending-geometry-of-non-euclidean-experiment-hyperbolica-)
- No external 3D engine confirmed for the core math demos (DIY rendering engine).

**Representative URLs:**
1. Non-Euclidean Worlds Engine: https://www.youtube.com/watch?v=kEB11PQ9Eo8
2. Marble Marcher — A Fractal Physics Game: https://www.youtube.com/watch?v=9U0XVdvQwAI (see also: https://codeparade.itch.io/marblemarcher)
3. Non-Euclidean Geometry Explained — Hyperbolica Devlog #1: https://www.youtube.com/watch?v=zQo_S3yNa2w

**What to steal for a darts explainer:**
- Show the mathematical space as something you can move through, not just look at — if you have a 3D probability density, let the viewer orbit it.
- Ray-marching-style smooth implicit surface rendering is possible in WebGL or Unity shaders without a full game engine.
- The "surprise first, explanation second" structure: show the impossible-looking result, then reveal the mechanism.

---

## 16. The Coding Train (Daniel Shiffman)

**What they make:** Live-coding tutorial videos in p5.js and Processing covering creative coding, generative art, algorithms, and machine learning — aimed at beginners and artists.

**Style signature:** Enthusiastic live screen-recording with Shiffman visible in a webcam inset; bright primary colors; the code-as-art aesthetic. Errors are left in and fixed on camera — the process, not just the result, is the content.

**Confirmed tooling:**
- **p5.js** — Shiffman is a core contributor to the Processing Foundation and p5.js. Confirmed by the official website https://thecodingtrain.com/ and his NYU appointment. All code is at https://editor.p5js.org/codingtrain.
- **Processing** (Java) — also used for some older videos.
- Screen recording + webcam overlay; NLE not specified.

**Representative URLs:**
1. Coding Challenge: Perlin Noise Flow Field: https://www.youtube.com/watch?v=BjoM9oKOAKY
2. Neural Network series (Nature of Code): https://www.youtube.com/playlist?list=PLRqwX-V7Uu6aCibgK1PTWWu9by6XFdCfh
3. Coding Challenge: Simulating Boids: https://www.youtube.com/watch?v=mhjuuHl6qHM

**What to steal for a darts explainer:**
- p5.js is ideal for rapid interactive prototypes embedded in a webpage — throw simulation, score distribution live histogram.
- The "incremental build" approach: start with 10 lines of code that show a dot, then add physics, then add statistics.
- Webcam-in-corner with enthusiastic narration lowers production cost while keeping a human presence.

---

## 17. Mathologer (Burkard Polster)

**What they make:** Deep mathematical proofs and "aha!" visual explanations of classical theorems — golden ratio, Fibonacci, Pythagorean theorem, infinite series — presented by a math professor at Monash University.

**Style signature:** Animated slide-based presentations with clean geometric diagrams; layered animation reveals proofs step by step. Text-heavy compared to 3b1b, but the diagrams are the payoff. Often uses tiling, coloring, and cutting-and-rearranging proofs (tangram-style).

**Likely tooling:**
- Likely **Apple Keynote** — the Keynote + LaTeX combination is standard for math professor video production (Keynote's equation editor accepts LaTeX input; used widely in Australian academia). Not officially confirmed via interview, but strongly inferred from the slide-animation aesthetic. GitHub search for Mathologer reveals no code repository.
- Possibly **After Effects** for more complex animations, but most content appears to be Keynote-native.
- Collaborator: **Marty Ross** (co-author, mathematical advisor).

**Representative URLs:**
1. The Golden Ratio Spiral: Visual Infinite Descent: https://www.youtube.com/watch?v=ubHVK71F01M
2. Way Beyond the Golden Ratio — The Power of AB=A+B: https://www.youtube.com/watch?v=cCXRUHUgvLI
3. Euler's and Fermat's last theorems, the Simpsons and CDC: https://www.youtube.com/watch?v=ReOQ300AcSU

**What to steal for a darts explainer:**
- The "cut and rearrange" proof style — show how one geometric shape can be cut into pieces that reassemble into another. Adaptable to showing how a 2D probability distribution can be "reorganized" into a simpler form.
- Layered color revelation: color-code different parts of a diagram and reveal them one at a time to build the proof.
- The "slow zoom + highlight" camera move on a static diagram to direct attention without animation.

---

## 18. Stand-up Maths (Matt Parker)

**What they make:** Recreational mathematics videos — Parker squares, voting systems, spreadsheet curiosities, physical demos of abstract math — blending stand-up comedy with genuine rigor.

**Style signature:** Mix of talking-head with whiteboard, physical prop demonstrations, and screen-recorded spreadsheet/code walkthroughs. Lo-fi charm; production quality deliberately lower than Veritasium. The jokes and mistakes are the brand — "Parker square" is now a meme for an almost-correct solution.

**Likely tooling:**
- Likely **Adobe Premiere** or **DaVinci Resolve** for editing (standard indie YouTube; not confirmed).
- **Microsoft Excel / Google Sheets** — explicitly used on screen in multiple videos.
- Physical props (custom dice, card tricks, Rubik's cubes).
- Whiteboard + markers.
- No Manim or code-animation library evident; visualizations are simple enough for slide or whiteboard treatment.

**Representative URLs:**
1. Why do Biden's votes not follow Benford's Law?: https://www.youtube.com/watch?v=etx0k1nLn78
2. The Problem with the "10,000 Hours" Claim: https://www.youtube.com/watch?v=5eW6Eagr9XA
3. Putting Algebraic Curves in Order: https://www.youtube.com/watch?v=xhj5er1k6GQ

**What to steal for a darts explainer:**
- Physical demonstration + numerical verification: throw real darts on camera, then match the distribution to the model.
- The spreadsheet walkthrough: show raw data, then show the formula applied — readable for non-programmers.
- Self-deprecating "wrong first attempt" structure builds trust and makes corrections memorable.

---

## 19. Welch Labs (Stephen Welch)

**What they make:** Carefully crafted series on complex/imaginary numbers, neural networks, and AI — typically 5–15 min episodes building a single deep conceptual thread across many parts.

**Style signature:** Hybrid of overhead physical drawing (hand + paper) with digital 3D animation and compositing. Cinematic pacing; heavy narrative structure. The "Imaginary Numbers Are Real" series is the reference for history-driven math explainers.

**Confirmed tooling:**
- **Cinema 4D** — confirmed in the "Imaginary Numbers Are Real" production notes; Welch "learned 3D animation in Cinema 4D" for the series.
- **Adobe After Effects** — compositing, confirmed alongside Cinema 4D.
- **Python (Jupyter Notebook / Anaconda)** — code companion at https://github.com/stephencwelch/Imaginary-Numbers-Are-Real.
- **Custom 4-axis camera rig** — physical overhead camera rig, custom-built and Python-controlled.
- More recent videos also use **Manim** for some animation sequences (noted in community reviews).
- Source: Welch Labs blog at http://www.welchlabs.com/blog/2015/8/28/imaginary-numbers-are-real-part-1-introduction, The Aperiodical review (https://aperiodical.com/2025/06/eipi-to-watch-welch-labs/).

**Representative URLs:**
1. Imaginary Numbers Are Real (Part 1): https://www.youtube.com/watch?v=T647CGsuOVU
2. Full playlist: https://www.youtube.com/playlist?list=PLiaHhY2iBX9g6KIvZ_703G3KJXapKkNaF
3. Neural Networks Demystified (Part 1): https://www.youtube.com/watch?v=bxe2T-V8XRs

**What to steal for a darts explainer:**
- History-first opening: start with why people in the 1500s needed imaginary numbers. Adapt: start with why 18th-century gamblers needed probability distributions.
- Overhead "writing" footage intercut with 3D diagrams — the physical writing gives texture; the 3D gives precision.
- Long-arc multi-part structure: don't rush to the answer; each episode ends on a compelling open question.

---

## 20. Primer (Justin Helps)

**What they make:** Agent-based simulation videos of evolution, game theory, and social dynamics — blobs evolve in custom-built simulated environments.

**Style signature:** Minimal 3D rendered blobs with big eyes moving across simple terrain. No voiceover narration (unusual): captions drive the explanation while the simulation runs. Very clean, geometric aesthetic. The simulation output IS the visualization.

**Confirmed tooling:**
- **Godot Engine** + **C# / GDShader** — confirmed by public repository https://github.com/Primer-Learning/PrimerTools: 91.4% C#, 6.6% GDShader, consistent with Godot.
- Custom `PrimerTools` animation/camera/graph library built on top of Godot, with LaTeX rendering support.
- Private 3D model repository (blobs, terrain) not included in the public repo.

**Representative URLs:**
1. Simulating Natural Selection: https://www.youtube.com/watch?v=0ZGbIKd0XrM
2. Simulating the Evolution of Aggression: https://www.youtube.com/watch?v=YNMkADpvO4w
3. Evolution & Natural Selection playlist: https://www.youtube.com/playlist?list=PL9w1invvrEIQLSUNtDE3kJYmmhvoxR-Hh

**What to steal for a darts explainer:**
- Caption-only narration: no voiceover means the video is easier to update and re-export; accessible without audio.
- Agent simulation for dart throws: each "agent" is a simulated throw; watch the distribution emerge over thousands of trials.
- Godot as an alternative to Unity for real-time simulation + video output, with a Python-friendly scripting interface.

---

## 21. Freya Holmer

**What they make:** Mathematical visualization talks and Unity tools — Bézier curves, interpolation, the "Shapes" vector graphics library, and live-coded game development on Twitch.

**Style signature:** Extremely polished custom Unity scenes used as live visualization: curves draw themselves, points drag interactively, color-coded tangent vectors update in real time. Typography is precise and spacious; the color scheme is warm amber/cream on dark. The "math as design tool" framing appeals to both programmers and artists.

**Confirmed tooling:**
- **Unity** + **C#** — confirmed by GitHub (https://github.com/FreyaHolmer). Creator of Unity plugins **Shapes** (vector graphics, on Unity Asset Store) and **Shader Forge** (visual node editor).
- **Mathfs** — her open-source expanded math library for Unity (https://github.com/FreyaHolmer/Mathfs).
- Likely **OBS** + **Adobe Premiere** for recording/editing (Twitch streamer; inferred).
- Source: Hanselminutes podcast ep. 720 (https://hanselminutes.com/720/visualizing-math-with-freya-holmr), DevJourney interview #141.

**Representative URLs:**
1. The Simple Yet Powerful Math We Don't Talk About (GDC-style talk): https://www.youtube.com/watch?v=NzjF1pdlK7Y
2. Math for Game Devs (full course): https://www.youtube.com/watch?v=MOYiVLEnhrw
3. Freya's YouTube channel: https://www.youtube.com/@Acegikmo

**What to steal for a darts explainer:**
- Unity Shapes library for clean vector graphics in real-time: draw dartboard zones as crisp arcs that animate cleanly.
- The "parameter scrub" visualization: drag a t value and watch the curve or distribution morph continuously.
- Warm amber-on-dark palette as a variation on the 3b1b style — less cold than pure blue/teal.

---

## 22. Distill-adjacent: Observable / D3.js community

**What they make:** Interactive data visualization notebooks and articles using Observable (the successor to D3's original hosting environment), often for statistical and mathematical topics.

**Style signature:** SVG/Canvas-based interactive charts embedded in prose; smooth D3 transitions; bespoke color scales. The aesthetic is data-journalism (NYT / FiveThirtyEight) applied to technical topics.

**Confirmed tooling:**
- **D3.js** — the foundational library; created by Mike Bostock (also co-founded Observable).
- **Observable notebooks** — https://observablehq.com/ — live-reloadable JavaScript notebooks that compile to shareable URLs.
- Frequently paired with **Arquero** (data frame library) and **Vega-Lite** for declarative charts.

**Representative URLs:**
1. Observable's D3 gallery: https://observablehq.com/@d3/gallery
2. How to learn D3 (Mike Bostock's guide): https://observablehq.com/@d3/learn-d3
3. The Hitchhiker's Guide to D3: https://medium.com/@enjalot/the-hitchhikers-guide-to-d3-js-a8552174733a

**What to steal for a darts explainer:**
- Observable notebooks allow the reader to fork and change parameters — publishable interactive explainers in hours, not days.
- D3's `arc` generator is perfect for dartboard sector visualizations.
- Force-directed layouts for showing clustering of throw patterns.

---

# Style Taxonomy

## Family 1: Manim-Clean-Vector

**Members:** 3Blue1Brown, Reducible, (elements of Welch Labs)

**Description:** Programmatic vector animations on near-black backgrounds. Objects have a consistent visual weight; everything eases smoothly. The mathematical object IS the visual — no photorealistic texture, no live footage. Color is used semantically, not decoratively.

**Trade-offs:**
- Strengths: highest clarity for abstract mathematics; scalable to any resolution; reproducible from source code; every frame is "correct."
- Weaknesses: requires learning Manim/Python; iteration is slower than slide-based tools; 3D is possible but painful; needs significant compute for complex scenes.
- **Best for:** probability distributions, geometric proofs, step-by-step algorithm traces.

---

## Family 2: Slide-Keynote-Friendly

**Members:** StatQuest, Mathologer, (elements of Stand-up Maths)

**Description:** Presentation software (Keynote or equivalent) as the primary animation medium. Diagrams are built up frame by frame using slide transitions and object animations. The creator is often visible in a talking-head insert.

**Trade-offs:**
- Strengths: extremely low barrier to entry; fast iteration; accessible to non-programmers; no render time.
- Weaknesses: limited animation precision; hard to do continuous motion or physics; aesthetics are obviously "slide-based" which some viewers find less impressive.
- **Best for:** statistical concept intros, step-by-step formula derivations, lecture-style content for mixed audiences.

---

## Family 3: Unity/Godot Simulation-as-Visualization

**Members:** Sebastian Lague, Primer, Acerola, Freya Holmer, CodeParade

**Description:** A real-time 3D or 2D engine (Unity, Godot, custom C++/OpenGL) provides both the computational model and the rendering. The engine's viewport is recorded directly as the video. Physics, shaders, and agent behavior are the "animation."

**Trade-offs:**
- Strengths: can handle genuine simulations with thousands of agents; physics is free; interactive demos are trivially exportable to web (Godot WASM); shaders provide GPU-accelerated visual effects.
- Weaknesses: steep learning curve; not ideal for typeset equations; tight coupling between the model and the viz makes scripting the narrative harder.
- **Best for:** throw simulations, Monte Carlo visualizations, real-time parameter exploration.

---

## Family 4: Bartosz-Interactive-Web

**Members:** Bartosz Ciechanowski, Nicky Case, Distill.pub, Observable/D3

**Description:** Custom JavaScript/WebGL running in the browser. The reader controls the simulation via sliders, drags, or scrolling. No video export — the web page IS the medium.

**Trade-offs:**
- Strengths: reader agency is the highest of any format; no video compression artifacts; can be embedded in articles; works on mobile; persistent (no buffering).
- Weaknesses: requires web development skills; significantly higher production time per diagram than Manim; JavaScript debugging is painful; no easy YouTube distribution.
- **Best for:** interactive darts simulator ("try different throwing styles"), explorable probability models, tutorial blog posts.

---

## Family 5: Hybrid-Cinematic (High-Budget)

**Members:** Veritasium, PBS Space Time, Quanta Magazine

**Description:** Professional studio production combining real-world footage, After Effects motion graphics, 3D renders (Unreal/Cinema 4D/Blender), and a full production team. Budget in the tens of thousands per video.

**Trade-offs:**
- Strengths: highest production quality; widest audience appeal; credible and shareable.
- Weaknesses: inaccessible to solo creators without significant resources; longer production cycle; harder to update when content needs correction.
- **Best for:** viral science communication, brand-building, documentaries.

---

## Family 6: Physical-Analog

**Members:** MinutePhysics, Numberphile, Stand-up Maths (props), Steve Brunton (lightboard)

**Description:** Actual physical media — paper, marker, whiteboard, lightboard — filmed and edited. The human hand and voice are central.

**Trade-offs:**
- Strengths: lowest production cost; warmest tone; no software rendering time; errors and corrections feel authentic; tactile credibility.
- Weaknesses: limited to what can be drawn/written; hard to animate continuous change; corrections require reshooting.
- **Best for:** introductory darts explainer footage, interview segments, field demos with a real dartboard.

---

# Color Palettes and Typography Commonly Used

## 3Blue1Brown / Manim default

- Background: `#1C1C2E` (near-black navy)
- Primary blue: `#58C4DD` (BLUE in Manim)
- Teal accent: `#5CD0B3` (TEAL)
- Yellow highlight: `#F7D96F` (YELLOW)
- Red: `#FC6255`
- Green: `#83C167`
- The palette reads as "cold precision" — scientific, trustworthy, uncluttered.
- Typography: no custom typeface specified in Manim by default; Manim uses **LaTeX** (Computer Modern) for math and **Cairo** for text, giving the characteristic serif-math / sans-title look.

## Bartosz Ciechanowski

- Background: white (`#FFFFFF`) or very light grey
- Accent palette: soft blues (`#5B9BD5`-family), light orange, pale yellow — pastel across the board
- Diagram lines: thin, precise, dark grey `#333333`
- Typography: clean system sans-serif (likely system-ui / -apple-system); body text in a comfortable readable serif.
- Feels like a high-quality science textbook translated to the web.

## Quanta Magazine

- Signature palette: deep midnight blue + coral/salmon + gold accent
- Background: white for articles, dark blue for video title cards
- Typography: Quanta uses **Druk** (condensed display) for headlines and a custom serif for body — gives an authoritative editorial tone.
- The color choices are bold and distinctive; they distinguish Quanta from both academic grey and YouTube-bright.

## StatQuest

- Bright, high-saturation fills: red, green, blue, yellow — Keynote default palette
- Black outlines on all shapes ("cartoon" style) — improves legibility at small sizes
- Typography: Keynote defaults (often Helvetica Neue or SF Pro)
- Deliberately cheerful and approachable; signals "this will not be boring."

## Veritasium / PBS Space Time

- Varies by animator; Jonny Hyman tends toward dark backgrounds + glowing accent colors
- PBS Space Time: dark teal/navy background + glowing amber lines + white text
- After Effects glow effects on diagram lines — "luminous" aesthetic
- Typography: modern geometric sans-serifs (likely Futura or similar) for title cards.

## Freya Holmer

- Warm amber (#F5A623) + cream white + dark grey (#1A1A1A) background
- High contrast; warm instead of cold
- Typography: clean monospace for code, sans-serif for labels — developer-tool aesthetic

## Primer (Godot)

- Pastel blob colors (cyan, pink, yellow, green) on a neutral grey/brown terrain
- Minimalist UI text in clean sans-serif
- The soft colors make many simultaneous agents readable without visual chaos.

---

*Last updated: 2026-05-22. URLs verified against live sources as of research date. "Likely" designations indicate reasoned inference without primary-source confirmation.*

# Three.js

**Version:** r184 / 0.184.0 (April 2026)
**License:** MIT
**Homepage:** [threejs.org](https://threejs.org/)
**npm:** `npm install three`

---

## What it is

Three.js is the standard JavaScript library for hardware-accelerated 3D graphics in the browser. It wraps WebGL (and now WebGPU via `WebGPURenderer`, production-ready since r171 / September 2025) with a scene graph: cameras, lights, meshes, geometries, materials, and a post-processing pipeline.

Since Apple shipped WebGPU in Safari 26 (September 2025), Three.js's WebGPU renderer is available across all major browsers.

---

## Setup on macOS 15 arm64 / Node 24

```bash
npm install three@0.184.0
# TypeScript types are bundled
pnpm add three
```

Vite project:
```bash
pnpm create vite my-3d-viz -- --template vanilla
cd my-3d-viz && pnpm add three && pnpm dev
```

Import only what you need (tree-shakeable since r150+):
```javascript
import { WebGLRenderer, Scene, PerspectiveCamera } from "three";
import { OrbitControls } from "three/addons/controls/OrbitControls.js";
```

---

## Darts project fit

**Moderate / bonus view only.** For the primary 2D heatmap + σ slider, Three.js is overkill. Where it adds value:

- **3D dart flight path** visualization (dart trajectory through air).
- **3D covariance ellipsoid** visualization.
- **Immersive dartboard** viewed from an angle with lighting.

For the core 2D explainer, use D3 or Svelte+D3 instead.

---

## Minimal example — dartboard point cloud

```javascript
import * as THREE from "three";
import { OrbitControls } from "three/addons/controls/OrbitControls.js";

const renderer = new THREE.WebGLRenderer({ antialias: true });
renderer.setSize(window.innerWidth, window.innerHeight);
renderer.setPixelRatio(devicePixelRatio);
document.body.appendChild(renderer.domElement);

const scene = new THREE.Scene();
scene.background = new THREE.Color(0x111111);
const camera = new THREE.PerspectiveCamera(45, innerWidth / innerHeight, 0.1, 100);
camera.position.set(0, 0, 4);

const controls = new OrbitControls(camera, renderer.domElement);

// Dartboard disc
scene.add(new THREE.Mesh(
  new THREE.CircleGeometry(1, 128),
  new THREE.MeshBasicMaterial({ color: 0x1a1a1a, side: THREE.DoubleSide })
));

// Gaussian point cloud of dart impacts
const N = 2000, sigma = 0.25;
const positions = new Float32Array(N * 3);
for (let i = 0; i < N; i++) {
  // Box-Muller transform
  const u = Math.random(), v = Math.random();
  const r = Math.sqrt(-2 * Math.log(u)) * sigma;
  positions[3*i]   = r * Math.cos(2 * Math.PI * v);
  positions[3*i+1] = r * Math.sin(2 * Math.PI * v);
  positions[3*i+2] = 0.01;
}
const geo = new THREE.BufferGeometry();
geo.setAttribute("position", new THREE.BufferAttribute(positions, 3));
scene.add(new THREE.Points(geo,
  new THREE.PointsMaterial({ color: 0xff4444, size: 0.015, sizeAttenuation: true })
));

// Resize handler
window.addEventListener("resize", () => {
  camera.aspect = innerWidth / innerHeight;
  camera.updateProjectionMatrix();
  renderer.setSize(innerWidth, innerHeight);
});

(function animate() {
  requestAnimationFrame(animate);
  controls.update();
  renderer.render(scene, camera);
})();
```

---

## Recording to MP4

Three.js renders to a `<canvas>`. Options:

**Quick (macOS):** OBS Studio (hardware encoding via VideoToolbox on Apple Silicon) or Playwright `recordVideo`.

**Canvas capture (in-browser):** CCapture.js hooks `requestAnimationFrame`; works but CCapture is unmaintained (last commit 2020) — prefer puppeteer-screen-recorder.

**Deterministic (Linux/CI):**
```bash
npm install puppeteer puppeteer-screen-recorder
```
```javascript
import puppeteer from "puppeteer";
import { PuppeteerScreenRecorder } from "puppeteer-screen-recorder";
const browser = await puppeteer.launch({ headless: "new" });
const page = await browser.newPage();
await page.setViewport({ width: 1920, height: 1080 });
await page.goto("http://localhost:5173");
const recorder = new PuppeteerScreenRecorder(page, { fps: 60 });
await recorder.start("three-darts.mp4");
await page.waitForTimeout(10000);
await recorder.stop();
await browser.close();
```

---

## Strengths / Weaknesses

**Strengths:** Full 3D scene graph; WebGPU renderer production-ready; React Three Fiber (R3F) for declarative 3D; massive example gallery.

**Weaknesses:** Overkill for 2D charts; ~600 KB bundle; no built-in data-binding or charting semantics.

---

## Notable users / showcases

- [threejs.org/examples](https://threejs.org/examples/) — official gallery (hundreds of demos)
- Bruno Simon portfolio — [bruno-simon.com](https://bruno-simon.com)
- NASA Eyes on the Solar System — [eyes.nasa.gov](https://eyes.nasa.gov)
- React Three Fiber — [docs.pmnd.rs/react-three-fiber](https://docs.pmnd.rs/react-three-fiber)
- [What's New in Three.js 2026](https://www.utsubo.com/blog/threejs-2026-what-changed)

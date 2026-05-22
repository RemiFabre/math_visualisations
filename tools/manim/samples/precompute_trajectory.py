"""precompute_trajectory.py — compute the optimal-aim trajectory and cache.

For a swept set of σ values, find argmax over the board disc of E[score].
The classic Tibshirani 2011 result: for small σ the answer is T20, then a
discontinuous jump to T19 at σ ≈ 0.10 board units, then a smooth curve through
the lower-left quadrant toward the bull as σ grows.

Output: tools/manim/samples/_cache/trajectory.npz
    sigmas:  (K,)  float32, scene units (R_DOUBLE_OUTER = 1)
    aim_xy:  (K, 2) float32, scene units
    score:   (K,)  float32, expected score at argmax
    field:   (K, M, M) float16 (optional, only with --with-fields)
"""

from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np

from dartboard import R_DOUBLE_OUTER, expected_score_field


def find_trajectory(sigmas: np.ndarray, n: int = 400, extent: float = 1.05,
                    *, with_fields: bool = False):
    xs = np.linspace(-extent, extent, n)
    ys = np.linspace(-extent, extent, n)
    X, Y = np.meshgrid(xs, ys)
    disc_mask = np.hypot(X, Y) <= R_DOUBLE_OUTER

    aim_xy = np.zeros((len(sigmas), 2), dtype=np.float32)
    best = np.zeros(len(sigmas), dtype=np.float32)
    fields = np.zeros((len(sigmas), n, n), dtype=np.float16) if with_fields else None

    for k, sigma in enumerate(sigmas):
        f = expected_score_field(sigma=float(sigma), n=n, extent=extent)
        f_masked = np.where(disc_mask, f, -np.inf)
        j, i = np.unravel_index(np.argmax(f_masked), f.shape)
        aim_xy[k] = (xs[i], ys[j])
        best[k] = f_masked[j, i]
        if with_fields:
            fields[k] = f.astype(np.float16)

    return aim_xy, best, fields


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--n-sigmas", type=int, default=60)
    parser.add_argument("--n-grid", type=int, default=400)
    parser.add_argument("--sigma-min", type=float, default=0.012)
    parser.add_argument("--sigma-max", type=float, default=0.35)
    parser.add_argument("--with-fields", action="store_true",
                        help="Also save per-σ heatmap fields (heavy, ~MB).")
    args = parser.parse_args()

    sigmas = np.geomspace(args.sigma_min, args.sigma_max, args.n_sigmas,
                          dtype=np.float32)

    print(f"Computing argmax at {len(sigmas)} σ values "
          f"({args.sigma_min:.3f}..{args.sigma_max:.3f}) on a {args.n_grid}² grid...")
    aim_xy, best, fields = find_trajectory(
        sigmas, n=args.n_grid, extent=1.05, with_fields=args.with_fields
    )

    out_dir = Path(__file__).resolve().parent / "_cache"
    out_dir.mkdir(exist_ok=True)
    out_path = out_dir / "trajectory.npz"
    save_kwargs = dict(sigmas=sigmas, aim_xy=aim_xy, score=best)
    if fields is not None:
        save_kwargs["field"] = fields
    np.savez_compressed(out_path, **save_kwargs)

    print(f"Wrote {out_path}")
    print(f"  σ range:    {sigmas.min():.3f} .. {sigmas.max():.3f}")
    print(f"  aim x:      {aim_xy[:, 0].min():+.3f} .. {aim_xy[:, 0].max():+.3f}")
    print(f"  aim y:      {aim_xy[:, 1].min():+.3f} .. {aim_xy[:, 1].max():+.3f}")
    print(f"  best score: {best.min():.2f} .. {best.max():.2f}")
    # Brief printout of a few rows for inspection.
    for k in (0, len(sigmas) // 4, len(sigmas) // 2,
              3 * len(sigmas) // 4, len(sigmas) - 1):
        print(f"  σ={sigmas[k]:.3f}  →  aim=({aim_xy[k, 0]:+.3f}, "
              f"{aim_xy[k, 1]:+.3f})   E[score]={best[k]:.2f}")


if __name__ == "__main__":
    main()

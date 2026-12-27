#!/usr/bin/env python3
"""Облака для /novaya/: гладкие сетки из слитых шаров, с затенением в складках.

ride это облако-диван под Кубышем, far1 и far2 для неба. Результат: landing/novaya/clouds.js.
Запуск: python3 scripts/build_novaya_clouds.py (numpy, scikit-image, fast-simplification).
"""
from __future__ import annotations

import base64
import json
from pathlib import Path

import fast_simplification
import numpy as np
from skimage.measure import marching_cubes

OUT = Path(__file__).resolve().parents[1] / "landing" / "novaya" / "clouds.js"
# x, y, z, радиус, сплющивание по высоте
RIDE = [(0, -0.62, 0.05, 1.05, 0.62), (-0.95, -0.58, 0.05, 0.95, 0.62), (0.95, -0.60, 0.05, 0.98, 0.62), (1.75, -0.52, 0.0, 0.72, 0.8), (-1.75, -0.50, 0.0, 0.70, 0.8),
        (-1.25, -0.30, 0.78, 0.40, 0.9), (-0.45, -0.38, 0.95, 0.44, 0.9), (0.42, -0.40, 0.98, 0.42, 0.9), (1.22, -0.32, 0.80, 0.42, 0.9),
        (-1.95, -0.10, -0.35, 0.60, 1), (-1.20, 0.10, -0.95, 0.72, 1), (-0.30, 0.20, -1.10, 0.74, 1), (0.62, 0.14, -1.08, 0.78, 1), (1.45, 0.16, -0.90, 0.74, 1), (2.10, -0.12, -0.35, 0.60, 1),
        (0.1, -0.98, -0.3, 0.70, 0.7), (-1.0, -0.92, -0.3, 0.55, 0.7), (1.15, -0.94, -0.3, 0.60, 0.7)]
FAR1 = [(0, 0, 0, 1.0, 0.85), (0.95, -0.12, 0.1, 0.78, 0.85), (-0.98, -0.14, 0.05, 0.80, 0.85), (0.42, 0.42, -0.1, 0.70, 0.95), (-0.42, 0.30, 0.1, 0.62, 0.95), (1.68, -0.32, 0, 0.50, 0.8), (-1.72, -0.34, 0, 0.48, 0.8), (0.3, -0.25, 0.62, 0.55, 0.8), (-0.55, -0.28, 0.6, 0.5, 0.8)]
FAR2 = [(0, 0, 0, 0.82, 0.8), (0.85, 0.12, -0.1, 0.92, 0.85), (1.80, -0.12, 0, 0.70, 0.8), (-0.85, -0.12, 0, 0.62, 0.8), (-1.45, -0.24, 0.1, 0.42, 0.8), (2.50, -0.30, 0, 0.42, 0.75), (1.2, -0.25, 0.65, 0.5, 0.8), (0.2, -0.25, 0.6, 0.46, 0.8)]


def smin(a, b, k):
    h = np.clip(0.5 + 0.5 * (b - a) / k, 0, 1)
    return b + (a - b) * h - k * h * (1 - h)


def field(balls, k):
    def f(p):
        d = None
        for x, y, z, r, s in balls:
            q = (p - np.array([x, y, z], dtype=np.float32)) / np.array([1, s, 1], dtype=np.float32)
            e = (np.linalg.norm(q, axis=-1) - r) * (0.5 + 0.5 * s)
            d = e if d is None else smin(d, e, k)
        return d
    return f


def mesh(balls, step, faces, k=0.16):
    f = field(balls, k)
    b = np.array(balls)
    lo = (b[:, :3] - b[:, 3:4]).min(0) - 0.15
    hi = (b[:, :3] + b[:, 3:4]).max(0) + 0.15
    axes = [np.arange(lo[i], hi[i], step, dtype=np.float32) for i in range(3)]
    v, t, _, _ = marching_cubes(f(np.stack(np.meshgrid(*axes, indexing="ij"), -1)), 0.0, spacing=(step,) * 3)
    v, t = fast_simplification.simplify((v + lo).astype(np.float32), t.astype(np.int32), target_count=faces)
    v = v.astype(np.float32)
    e = np.eye(3, dtype=np.float32) * 0.01
    n = np.stack([f(v + e[i]) - f(v - e[i]) for i in range(3)], -1)
    n /= np.maximum(np.linalg.norm(n, axis=-1, keepdims=True), 1e-6)
    ao = sum(np.clip(h - f(v + n * h), 0, None) * w / h for h, w in ((0.10, 0.5), (0.24, 0.35), (0.5, 0.25)))
    ao = np.clip(1 - 0.75 * ao, 0.3, 1)
    a, b_, c = v[t[:, 0]], v[t[:, 1]], v[t[:, 2]]
    flip = np.einsum("ij,ij->i", np.cross(b_ - a, c - a), n[t].sum(1)) < 0
    t[flip] = t[flip][:, ::-1]
    lo, hi = v.min(0), v.max(0)
    b64 = lambda x: base64.b64encode(x.tobytes()).decode()
    print(len(v), "вершин", len(t), "граней")
    return {"lo": [round(float(x), 4) for x in lo], "size": [round(float(x), 4) for x in hi - lo], "p": b64(np.round((v - lo) / (hi - lo) * 65535).astype("<u2")),
            "n": b64(np.round(n * 127).astype("i1")), "a": b64(np.round(ao * 255).astype("u1")), "i": b64(t.astype("<u2"))}


if __name__ == "__main__":
    data = {"ride": mesh(RIDE, 0.045, 5200), "far1": mesh(FAR1, 0.07, 1300, 0.12), "far2": mesh(FAR2, 0.07, 1300, 0.12)}
    OUT.write_text("// Собрано scripts/build_novaya_clouds.py, руками не править\nexport default " + json.dumps(data) + ";\n")
    print(OUT.stat().st_size)

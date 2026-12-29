#!/usr/bin/env python3
"""Фирменный Кубыш для /novaya/: снимает серый фон с готовых картинок маскота и считает объем.

Маскота не перерисовываем: берем исходники из «Рилсы Ксюша/Референсы», увеличенные до 4x.
Вход: папка с lean.png, lean_blink.png (одинаковый кадр), toss.png, medal.png, coins34.png, bite.png,
chest-open.png, chest-closed.png
и масками *_mask.png рядом (swiftc scripts/novaya_mask.swift -o mask && ./mask *.png, macOS Vision).
Выход: landing/novaya/img/k-*.webp и landing/novaya/mascot.js (карта высоты для объемной посадки в 3D).
Запуск: python3 scripts/build_novaya_mascot.py <папка>
"""
from __future__ import annotations

import base64
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage as nd
from skimage.color import rgb2lab

OUT = Path(__file__).resolve().parents[1] / "landing" / "novaya"
WIDTH = {"lean": 1280, "lean_blink": 1280, "toss": 900, "medal": 900, "coins34": 820, "bite": 900, "chest-open": 820, "chest-closed": 820}
GRID = 60
LOW = 0.62  # ниже этой доли кадра серое это тень, выше это глаза и рот


def step(a, b, x):
    t = np.clip((x - a) / (b - a), 0, 1)
    return t * t * (3 - 2 * t)


def cut(path: Path) -> np.ndarray:
    rgb = np.asarray(Image.open(path).convert("RGB")).astype(np.float32) / 255
    mask = np.asarray(Image.open(path.with_name(path.stem + "_mask.png")).convert("L").resize(rgb.shape[1::-1], Image.BICUBIC)).astype(np.float32) / 255
    # Маска чуть шире силуэта: заходим внутрь на два пикселя, иначе остается серая кайма студии
    alpha = step(0.62, 0.98, nd.gaussian_filter(nd.grey_erosion(mask, size=(7, 7)), 3.0))
    inner = nd.binary_erosion(alpha > 0.97, iterations=4)
    idx = nd.distance_transform_edt(~inner, return_distances=False, return_indices=True)
    fore = np.where((alpha < 0.985)[..., None], 0.2 * rgb + 0.8 * rgb[idx[0], idx[1]], rgb)
    # Серая тень студии между лапами: красим в темно-зеленый, чтобы не спорила с небом
    lab = rgb2lab(fore)
    grey = nd.gaussian_filter((np.hypot(lab[..., 1], lab[..., 2]) < 14).astype(np.float32) * (np.mgrid[0:rgb.shape[0], 0:1][0] / rgb.shape[0] > LOW), 2.0)[..., None]
    fore = fore * (1 - grey) + (fore.mean(-1, keepdims=True) * np.array([0.30, 0.62, 0.22], dtype=np.float32)) * grey
    return np.dstack([np.clip(fore, 0, 1), alpha])


def main() -> None:
    src = Path(sys.argv[1])
    lean = cut(src / "lean.png")
    done = {n: cut(src / f"{n}.png") for n in ("toss", "medal", "coins34", "bite", "chest-open", "chest-closed")}
    done["lean"] = lean
    blink = np.asarray(Image.open(src / "lean_blink.png").convert("RGB")).astype(np.float32) / 255
    done["lean_blink"] = np.dstack([np.where((lean[..., 3:] > 0.97), blink, lean[..., :3]), lean[..., 3]])
    meta = {}
    for name in ("lean", "lean_blink", "toss", "medal", "coins34", "bite", "chest-open", "chest-closed"):
        img = done[name]
        ys, xs = np.nonzero((done["lean"] if name == "lean_blink" else img)[..., 3] > 0.02)
        pad = 6
        x0, x1, y0, y1 = max(0, xs.min() - pad), xs.max() + pad, max(0, ys.min() - pad), ys.max() + pad
        im = Image.fromarray((img[y0:y1, x0:x1] * 255).round().astype("u1"))
        w = min(WIDTH[name], im.width)
        im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
        im.save(OUT / "img" / f"k-{name.replace('_', '-')}.webp", quality=84, alpha_quality=90, method=6)
        if name == "lean_blink":
            continue
        gh = max(8, round(GRID * im.height / im.width))
        a = np.asarray(im.getchannel("A").resize((GRID * 6, gh * 6), Image.BILINEAR)) > 128
        d = nd.distance_transform_edt(np.pad(a, 1))[1:-1, 1:-1]
        d = np.sqrt(np.clip(1 - (1 - np.clip(d / (d.max() * 0.62), 0, 1)) ** 2, 0, 1))
        d = nd.gaussian_filter(d, 5)
        z = np.asarray(Image.fromarray((d * 255).astype("u1")).resize((GRID + 1, gh + 1), Image.BILINEAR))
        meta[name] = {"w": GRID, "h": gh, "ratio": round(im.height / im.width, 4), "z": base64.b64encode(z.tobytes()).decode()}
        print(name, im.size, (OUT / "img" / f"k-{name}.webp").stat().st_size)
    (OUT / "mascot.js").write_text("// Собрано scripts/build_novaya_mascot.py\nexport default " + json.dumps(meta) + ";\n")


if __name__ == "__main__":
    main()

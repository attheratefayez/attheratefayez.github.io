#!/usr/bin/env python3
"""Render a Drawing with Fourier Series demo video from an SVG outline.

Run from the repo root:
  python3 bin/make_fourier_animation.py      # maple leaf (default)
  python3 bin/make_fourier_animation.py --svg assets/img/drawing_with_fourier_series/humming_bird.svg \
      --out assets/video/fourier_humming_bird.mp4
Needs numpy, matplotlib and ffmpeg. The SVG must hold one closed outline (its first path is used).

Same method as the project: sample the outline as a complex signal, take its DFT,
then redraw it with the largest frequency components as rotating circles.
"""
import argparse
import re

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FFMpegWriter

SAMPLES = 512  # points on the outline
FRAMES = 360  # one full turn
FPS = 30
CURVE_STEPS = 16  # points sampled along each curve segment

parser = argparse.ArgumentParser()
parser.add_argument("--svg", default="assets/img/drawing_with_fourier_series/maple_leaf.svg")
parser.add_argument("--out", default="assets/video/fourier_maple_leaf.mp4")
parser.add_argument("--terms", type=int, default=100, help="number of circles drawn")
args = parser.parse_args()


def outline_from_svg(path):
    """Points along the first SVG path. Handles M L H V C S Q A Z, absolute and relative.

    shortcut: arcs become straight lines to their end point; fine for small corner rounding,
    use svgpathtools for paths with large arcs.
    """
    d = re.search(r'\sd="([^"]+)"', open(path).read()).group(1)
    tokens = re.findall(r"[a-zA-Z]|-?(?:\d+\.?\d*|\.\d+)", d)
    sizes = {"m": 2, "l": 2, "h": 1, "v": 1, "c": 6, "s": 4, "q": 4, "a": 7, "z": 0}
    t = np.linspace(0, 1, CURVE_STEPS)[1:, None]
    points, pos, start, ctrl, i, cmd = [], 0j, 0j, None, 0, None
    while i < len(tokens):
        if tokens[i].isalpha():
            cmd = tokens[i]
            i += 1
        rel, c = cmd.islower(), cmd.lower()
        if c == "z":
            pos, ctrl = start, None
            points.append(pos)
            continue
        n = [float(x) for x in tokens[i : i + sizes[c]]]
        i += sizes[c]
        base = pos if rel else 0j
        pt = lambda k: base + complex(n[k], n[k + 1])  # noqa: E731
        if c in "ml":
            pos = pt(0)
            if c == "m":
                start, cmd = pos, ("l" if rel else "L")  # more pairs after M are line-tos
            points.append(pos)
            ctrl = None
        elif c == "h":
            pos = complex((pos.real if rel else 0) + n[0], pos.imag)
            points.append(pos)
            ctrl = None
        elif c == "v":
            pos = complex(pos.real, (pos.imag if rel else 0) + n[0])
            points.append(pos)
            ctrl = None
        elif c in "cs":
            c1 = (2 * pos - ctrl if ctrl is not None else pos) if c == "s" else pt(0)
            c2, end = (pt(0), pt(2)) if c == "s" else (pt(2), pt(4))
            curve = (1 - t) ** 3 * pos + 3 * (1 - t) ** 2 * t * c1 + 3 * (1 - t) * t**2 * c2 + t**3 * end
            points.extend(curve.ravel())
            pos, ctrl = end, c2
        elif c == "q":
            c1, end = pt(0), pt(2)
            points.extend(((1 - t) ** 2 * pos + 2 * (1 - t) * t * c1 + t**2 * end).ravel())
            pos, ctrl = end, None
        elif c == "a":
            pos = pt(5)
            points.append(pos)
            ctrl = None
    return np.conj(np.array(points))  # flip y: SVG y points down


def resample(poly, n):
    """n points spaced evenly along the closed polygon."""
    closed = np.append(poly, poly[0])
    dist = np.concatenate([[0], np.cumsum(np.abs(np.diff(closed)))])
    s = np.linspace(0, dist[-1], n, endpoint=False)
    return np.interp(s, dist, closed.real) + 1j * np.interp(s, dist, closed.imag)


signal = resample(outline_from_svg(args.svg), SAMPLES)
signal -= signal.mean()
signal /= np.abs(signal).max()

coeffs = np.fft.fft(signal) / SAMPLES
freqs = np.fft.fftfreq(SAMPLES, d=1 / SAMPLES)
order = np.argsort(-np.abs(coeffs))[: args.terms]
coeffs, freqs = coeffs[order], freqs[order]

fig = plt.figure(figsize=(8, 8), dpi=100, facecolor="#11131a")
ax = fig.add_axes([0, 0, 1, 1])
ax.set_facecolor("#11131a")
ax.set_aspect("equal")
ax.set_xlim(-1.15, 1.15)
ax.set_ylim(-1.15, 1.15)
ax.axis("off")
ax.plot(np.append(signal.real, signal.real[0]), np.append(signal.imag, signal.imag[0]), color="#ffffff", alpha=0.08, lw=1)

theta = np.linspace(0, 2 * np.pi, 64)
circles = [ax.plot([], [], color="#7f8aa3", alpha=0.35, lw=0.7)[0] for _ in range(len(coeffs))]
(arms,) = ax.plot([], [], color="#e8ebf2", lw=0.9, alpha=0.9)
(trace,) = ax.plot([], [], color="#f5c542", lw=2)
traced = []

writer = FFMpegWriter(fps=FPS, codec="libx264", extra_args=["-pix_fmt", "yuv420p", "-crf", "23"])
with writer.saving(fig, args.out, dpi=100):
    for frame in range(FRAMES + FPS):  # one turn, then hold the finished drawing for a second
        t = min(frame, FRAMES) / FRAMES
        centres = np.concatenate([[0], np.cumsum(coeffs * np.exp(2j * np.pi * freqs * t))])
        for circle, c, r in zip(circles, centres[:-1], np.abs(coeffs)):
            circle.set_data(c.real + r * np.cos(theta), c.imag + r * np.sin(theta))
        arms.set_data(centres.real, centres.imag)
        if frame <= FRAMES:
            traced.append(centres[-1])
        trace.set_data(np.real(traced), np.imag(traced))
        writer.grab_frame(facecolor=fig.get_facecolor())

print(f"wrote {args.out}: {len(coeffs)} circles, {FRAMES + FPS} frames at {FPS} fps")

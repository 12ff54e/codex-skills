"""Render analytic examples of the thesis style. No dissertation data are used."""

import argparse
from pathlib import Path
import sys

import matplotlib
import numpy as np

matplotlib.use("Agg")
import matplotlib.pyplot as plt

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "assets"))
import qzhong_plot as qp


def envelope(r, center):
    return np.exp(-((r - center) / 0.105) ** 2)


def branches(r):
    split = np.hypot(0.65 * (r - 0.5), 0.14)
    return 1 - split, 1 + split


def profiles(ax):
    r = np.linspace(0, 1, 501)
    ax.plot(r, envelope(r, 0.40), label=r"$m=8$")
    ax.plot(r, envelope(r, 0.54), "--", label=r"$m=9$")
    ax.set(xlabel=r"$r/a$", ylabel=r"$A_m$", xlim=(0, 1), ylim=(-0.05, 1.06))
    ax.legend(loc="upper right")
    qp.panel(ax, "a")


def samples(ax):
    r = np.linspace(0.05, 0.95, 19)
    ax.axhspan(0.86, 1.14, color="0.85", lw=0, zorder=0)
    for y, marker, label in zip(branches(r), qp.MARKERS, ("Lower", "Upper")):
        ax.plot(r, y, marker, ms=4.6, mew=0, alpha=0.8, label=label)
    ax.set(xlabel=r"$r/a$", ylabel=r"$\omega/\omega_0$", xlim=(0, 1),
           ylim=(0.55, 1.45))
    ax.legend(loc="center", ncol=2, prop={"family": "serif"}, handlelength=0.8)
    qp.panel(ax, "b", xy=(0.16, 0.92))


def mode(ax):
    # Use cell centers so the image edges coincide with the stated limits.
    x = np.linspace(-1, 1, 601)
    u, v = np.meshgrid((x[:-1] + x[1:]) / 2, (x[:-1] + x[1:]) / 2)
    r, theta = np.hypot(u, v), np.arctan2(v, u)
    field = (envelope(r, 0.40) * np.cos(8 * theta)
             + envelope(r, 0.54) * np.cos(9 * theta))
    limit = np.abs(field).max()
    image = ax.imshow(field, origin="lower", extent=(-1, 1, -1, 1), aspect="equal",
                      cmap="bwr", vmin=-limit, vmax=limit, interpolation="none")
    boundary = ax.add_patch(plt.Circle((0, 0), 0.96, fill=False, linewidth=0.75))
    image.set_clip_path(boundary)
    ax.set(xlabel=r"$x/a$", ylabel=r"$z/a$")
    qp.panel(ax, "c")


def spectrum(ax):
    r = np.linspace(0, 1, 501)
    omega = np.linspace(0.55, 1.45, 401)[:, None]
    power = sum(np.exp(-((omega - y) / 0.045) ** 2) for y in branches(r))
    mesh = ax.pcolormesh(r, omega[:, 0], power, shading="nearest",
                         cmap=qp.THERMOMETER, rasterized=True, vmin=0, vmax=1)
    ax.set(xlabel=r"$r/a$", ylabel=r"$\omega/\omega_0$", xlim=(0, 1),
           ylim=(0.55, 1.45))
    ax.figure.colorbar(mesh, ax=ax, pad=0.04, label=r"$S/S_0$")
    qp.panel(ax, "d", xy=(0.16, 0.92), color="white")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path, help="Output directory for PDF and PNG")
    args = parser.parse_args()
    args.directory.mkdir(parents=True, exist_ok=True)
    with qp.style():
        fig, axes = plt.subplots(2, 2, figsize=(6.4, 4.4))
        for draw, ax in zip((profiles, samples, mode, spectrum), axes.flat):
            draw(ax)
        fig.savefig(args.directory / "thesis-style.pdf")
        fig.savefig(args.directory / "thesis-style.png", dpi=240)
        plt.close(fig)


if __name__ == "__main__":
    main()

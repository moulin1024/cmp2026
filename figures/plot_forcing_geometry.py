"""Draw the Fourier geometry used in Proposition 3.1.

The numerical values below provide a finite-lattice realization of the
schematic construction.  They are used only for visualization; the labels and
caption state the scale-independent content of the argument.
"""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import FancyArrowPatch, Wedge


OUTPUT = Path(__file__).resolve().parent / "forcing_annulus_geometry.pdf"

# An illustrative finite-lattice configuration.
L = 40
LAMBDA = 1.65
A, B = 0.50, 0.90
K = np.array([5, 0])
R_MINUS, R_PLUS = 1.15 * L, 1.40 * L
THETA_MINUS, THETA_PLUS = 130.0, 160.0

# Independent display positions for the logarithmic radial axis.  Only their
# ordering matters; the tick labels retain the scale-independent notation.
LOG_L = 1000.0
LOG_R = 40.0
LOG_K = 30.0

FORCING_FILL = "#dce6ee"
FORCING_EDGE = "#486581"
TARGET_FILL = "#f2c66d"
TARGET_EDGE = "#8a6418"
P_FILL = "#76ad9f"
P_EDGE = "#285f54"
Q_FILL = "#e9a97d"
Q_EDGE = "#8f4d29"
K_COLOR = "#8f2633"
NEUTRAL = "#252525"
GRID = "#a8adb2"


def add_annulus(ax, outer, inner, facecolor, edgecolor, **kwargs):
    """Add a centered annulus to *ax*."""
    patch = Wedge(
        (0.0, 0.0),
        outer,
        0.0,
        360.0,
        width=outer - inner,
        facecolor=facecolor,
        edgecolor=edgecolor,
        linewidth=1.0,
        **kwargs,
    )
    ax.add_patch(patch)
    return patch


def add_vector(ax, start, end, color=NEUTRAL, linestyle="-", linewidth=1.3,
               mutation_scale=9.0, zorder=6):
    """Draw a vector with consistent arrow styling."""
    patch = FancyArrowPatch(
        start,
        end,
        arrowstyle="-|>",
        mutation_scale=mutation_scale,
        linewidth=linewidth,
        linestyle=linestyle,
        color=color,
        shrinkA=0.0,
        shrinkB=0.0,
        zorder=zorder,
    )
    ax.add_patch(patch)
    return patch


def configure_cartesian_axis(ax, panel):
    ax.axhline(0.0, color=GRID, linewidth=0.55, zorder=0)
    ax.axvline(0.0, color=GRID, linewidth=0.55, zorder=0)
    ax.set_aspect("equal")
    ax.set_xlim(-1.76, 1.76)
    ax.set_ylim(-1.76, 1.76)
    ax.set_xticks([])
    ax.set_yticks([])
    for spine in ax.spines.values():
        spine.set_visible(False)
    ax.text(
        0.015,
        0.985,
        panel,
        transform=ax.transAxes,
        ha="left",
        va="top",
        fontweight="bold",
    )
    ax.text(1.70, -0.08, r"$\xi_1/L$", ha="right", va="top")
    ax.text(0.06, 1.70, r"$\xi_2/L$", ha="left", va="top")
    ax.plot(0.0, 0.0, "o", markersize=2.6, color=NEUTRAL, zorder=7)


def candidate_pairs():
    """Return all displayed lattice points p and their partners q = k - p."""
    extent = int(np.ceil(LAMBDA * L))
    coordinates = np.arange(-extent, extent + 1)
    xx, yy = np.meshgrid(coordinates, coordinates)
    points = np.column_stack((xx.ravel(), yy.ravel()))

    p_radius = np.linalg.norm(points, axis=1)
    p_angle = np.mod(np.degrees(np.arctan2(points[:, 1], points[:, 0])), 360.0)
    partners = K - points
    q_radius = np.linalg.norm(partners, axis=1)

    mask = (
        (p_radius >= R_MINUS)
        & (p_radius <= R_PLUS)
        & (p_angle >= THETA_MINUS)
        & (p_angle <= THETA_PLUS)
        & (q_radius >= L)
        & (q_radius <= LAMBDA * L)
    )
    return points[mask], partners[mask]


def draw_scale_panel(ax):
    target_left = A * LOG_R
    target_right = B * LOG_R
    forcing_left = LOG_L
    forcing_right = LAMBDA * LOG_L

    ax.set_xscale("log")
    ax.set_xlim(0.8, 2.1 * forcing_right)
    ax.set_ylim(0.0, 1.04)
    ax.set_yticks([])
    ax.set_xticks(
        [1.0, LOG_R, LOG_L, forcing_right],
        labels=[r"$1$", r"$R$", r"$L$", r"$\Lambda L$"],
    )
    ax.minorticks_off()
    ax.tick_params(axis="x", length=3.0, width=0.7, pad=3.0)
    for name, spine in ax.spines.items():
        spine.set_visible(name == "bottom")
        spine.set_linewidth(0.7)
        spine.set_color(NEUTRAL)
    ax.text(
        0.015,
        0.985,
        "(a)",
        transform=ax.transAxes,
        ha="left",
        va="top",
        fontweight="bold",
    )

    band_bottom, band_top = 0.54, 0.69
    ax.fill_betweenx(
        [band_bottom, band_top],
        target_left,
        target_right,
        facecolor=TARGET_FILL,
        edgecolor=TARGET_EDGE,
        linewidth=1.0,
        zorder=3,
    )
    ax.fill_betweenx(
        [band_bottom, band_top],
        forcing_left,
        forcing_right,
        facecolor=FORCING_FILL,
        edgecolor=FORCING_EDGE,
        linewidth=1.0,
        zorder=3,
    )

    ax.plot(
        LOG_K,
        0.5 * (band_bottom + band_top),
        marker="D",
        markersize=5.0,
        markerfacecolor=K_COLOR,
        markeredgecolor=K_COLOR,
        zorder=5,
    )
    ax.text(LOG_K, 0.77, r"$|k|$", color=K_COLOR, ha="center", va="bottom")
    ax.text(
        np.sqrt(target_left * target_right),
        0.86,
        r"output annulus $\mathcal{A}_L$",
        ha="center",
        va="bottom",
    )
    ax.text(
        np.sqrt(forcing_left * forcing_right),
        0.86,
        r"forcing annulus $\mathcal{F}_L$",
        ha="center",
        va="bottom",
    )
    ax.text(
        np.sqrt(target_left * target_right),
        0.47,
        r"$aR\leq|\xi|\leq bR$",
        ha="center",
        va="top",
    )
    ax.text(
        np.sqrt(forcing_left * forcing_right),
        0.47,
        r"$L\leq|\xi|\leq\Lambda L$",
        ha="center",
        va="top",
    )

    ax.vlines(
        LOG_R,
        0.52,
        0.74,
        color=NEUTRAL,
        linewidth=0.8,
        linestyle="--",
        zorder=2,
    )
    ax.annotate(
        "",
        xy=(forcing_left, 0.27),
        xytext=(LOG_R, 0.27),
        arrowprops=dict(
            arrowstyle="<->",
            color=NEUTRAL,
            linewidth=0.9,
            shrinkA=1.0,
            shrinkB=1.0,
        ),
    )
    ax.text(
        np.sqrt(LOG_R * forcing_left),
        0.20,
        r"$R\leq\kappa L$",
        ha="center",
        va="top",
    )
    ax.set_xlabel(r"wavenumber magnitude $|\xi|$ (log scale)", labelpad=5.0)


def draw_triad_panel(ax):
    configure_cartesian_axis(ax, "(b)")
    add_annulus(
        ax,
        LAMBDA,
        1.0,
        facecolor=FORCING_FILL,
        edgecolor=FORCING_EDGE,
        alpha=0.80,
    )

    p_sector = Wedge(
        (0.0, 0.0),
        R_PLUS / L,
        THETA_MINUS,
        THETA_PLUS,
        width=(R_PLUS - R_MINUS) / L,
        facecolor=P_FILL,
        edgecolor=P_EDGE,
        linewidth=1.0,
        hatch="///",
        alpha=0.72,
        zorder=2,
    )
    ax.add_patch(p_sector)

    k_scaled = K / L
    q_sector = Wedge(
        tuple(k_scaled),
        R_PLUS / L,
        THETA_MINUS + 180.0,
        THETA_PLUS + 180.0,
        width=(R_PLUS - R_MINUS) / L,
        facecolor=Q_FILL,
        edgecolor=Q_EDGE,
        linewidth=1.0,
        hatch="\\\\\\",
        alpha=0.62,
        zorder=2,
    )
    ax.add_patch(q_sector)

    p_points, q_points = candidate_pairs()
    p_scaled = p_points / L
    q_scaled = q_points / L
    ax.scatter(
        p_scaled[:, 0],
        p_scaled[:, 1],
        s=5.0,
        color=P_EDGE,
        alpha=0.72,
        linewidths=0,
        zorder=3,
    )
    ax.scatter(
        q_scaled[:, 0],
        q_scaled[:, 1],
        s=8.0,
        facecolors="none",
        edgecolors=Q_EDGE,
        alpha=0.68,
        linewidths=0.55,
        zorder=3,
    )

    desired = 1.28 * L * np.array(
        [np.cos(np.deg2rad(145.0)), np.sin(np.deg2rad(145.0))]
    )
    selected = int(np.argmin(np.linalg.norm(p_points - desired, axis=1)))
    p = p_points[selected] / L
    q = q_points[selected] / L

    # Draw q once from the origin to locate it in the forcing annulus and once
    # translated to p to display the vector identity p + q = k.
    add_vector(
        ax,
        (0.0, 0.0),
        q,
        color=Q_EDGE,
        linestyle="--",
        linewidth=0.9,
        mutation_scale=7.0,
        zorder=4,
    )
    add_vector(ax, (0.0, 0.0), p, color=P_EDGE, linewidth=1.45)
    add_vector(ax, p, k_scaled, color=Q_EDGE, linewidth=1.45)
    add_vector(
        ax,
        (0.0, 0.0),
        k_scaled,
        color=K_COLOR,
        linewidth=2.0,
        mutation_scale=8.0,
        zorder=8,
    )

    ax.plot(*p, "o", markersize=4.2, color=P_EDGE, zorder=8)
    ax.plot(
        *q,
        "o",
        markersize=4.8,
        markerfacecolor="white",
        markeredgecolor=Q_EDGE,
        markeredgewidth=1.0,
        zorder=8,
    )

    ax.text(p[0] - 0.07, p[1] + 0.11, r"$p$", color=P_EDGE,
            ha="right", va="bottom")
    ax.text(q[0] + 0.06, q[1] + 0.05, r"$q$", color=Q_EDGE,
            ha="left", va="bottom")
    translated_q_midpoint = 0.5 * (p + k_scaled)
    ax.text(
        translated_q_midpoint[0] - 0.02,
        translated_q_midpoint[1] + 0.07,
        r"$q$",
        color=Q_EDGE,
        ha="right",
        va="bottom",
    )
    ax.text(k_scaled[0] + 0.04, 0.06, r"$k=p+q$", color=K_COLOR,
            ha="left", va="bottom")
    ax.text(-1.31, 0.98, r"$\mathcal{S}_L$", color=NEUTRAL,
            ha="center", va="center")
    ax.text(1.30, -1.05, r"$k-\mathcal{S}_L$", color=NEUTRAL,
            ha="center", va="center")
    ax.text(
        -1.68,
        1.57,
        r"$\#(\mathcal{S}_L\cap\mathbb{Z}^2)\asymp L^2$",
        ha="left",
        va="center",
    )


def main():
    plt.rcParams.update(
        {
            "font.family": "serif",
            "font.serif": ["STIX Two Text", "STIXGeneral", "DejaVu Serif"],
            "mathtext.fontset": "stix",
            "font.size": 9.0,
            "axes.labelsize": 9.0,
            "pdf.fonttype": 42,
            "ps.fonttype": 42,
        }
    )

    figure, axes = plt.subplots(1, 2, figsize=(7.2, 3.55))
    draw_scale_panel(axes[0])
    draw_triad_panel(axes[1])
    figure.subplots_adjust(left=0.015, right=0.995, bottom=0.02, top=0.99,
                           wspace=0.12)
    figure.savefig(OUTPUT, bbox_inches="tight", pad_inches=0.015)
    plt.close(figure)


if __name__ == "__main__":
    main()

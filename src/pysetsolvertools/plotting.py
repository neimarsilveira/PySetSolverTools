from __future__ import annotations

from typing import TYPE_CHECKING

import pandas as pd

from pysetsolvertools.processing import band_from_curves

if TYPE_CHECKING:  # only for the type hints, so matplotlib is not a dependency of the package
    from matplotlib.axes import Axes


def plot_experimental_data(ax: Axes, lower: pd.DataFrame, upper: pd.DataFrame, label: str = "Experiment") -> Axes:
    """Shade the experimental range between two curves with columns disp, load."""
    ax.plot(lower["disp"], lower["load"], color="lightgray")
    ax.plot(upper["disp"], upper["load"], color="lightgray")

    band = band_from_curves(lower, upper)
    ax.fill_between(band["disp"], band["low"], band["high"], label=label, color="gray", alpha=0.4)
    return ax

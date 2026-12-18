import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import pytest

import grplot
from grplot import plot2d


@pytest.fixture(autouse=True)
def restore_bw():
    grplot.set_theme("bw")
    yield
    plt.close("all")
    grplot.set_theme("bw")


@pytest.fixture
def combo_data():
    rng = np.random.default_rng(7)
    return pd.DataFrame(
        {
            "category": rng.choice(["A", "B"], 60),
            "value": rng.normal(size=60),
            "group": rng.choice(["X", "Y"], 60),
        }
    )


@pytest.mark.integration
def test_boxplot_stripplot_custom_options_on_default_theme(combo_data):
    grplot.set_theme("default")
    ax = plot2d(
        plot="boxplot+stripplot",
        df=combo_data,
        x="category",
        y="value",
        hue="group",
        zorder=7,
        whis=1.5,
        width=0.5,
        size=5,
        linewidth=2,
    )
    assert len(ax.patches) > 0
    assert len(ax.collections) > 0
    assert len(ax.lines) > 0


@pytest.mark.integration
def test_boxplot_swarmplot_custom_options_on_default_theme(combo_data):
    grplot.set_theme("default")
    ax = plot2d(
        plot="boxplot+swarmplot",
        df=combo_data,
        x="category",
        y="value",
        hue="group",
        zorder=7,
        whis=1.5,
        width=0.5,
        size=5,
        linewidth=2,
    )
    assert len(ax.patches) > 0
    assert len(ax.collections) > 0


@pytest.mark.integration
def test_violinplot_stripplot_default_theme_color_branch(combo_data):
    grplot.set_theme("default")
    ax = plot2d(
        plot="violinplot+stripplot",
        df=combo_data,
        x="category",
        y="value",
        hue="group",
    )
    assert len(ax.patches) > 0
    assert len(ax.collections) > 0


@pytest.mark.integration
def test_violinplot_swarmplot_default_theme_color_branch(combo_data):
    grplot.set_theme("default")
    ax = plot2d(
        plot="violinplot+swarmplot",
        df=combo_data,
        x="category",
        y="value",
        hue="group",
    )
    assert len(ax.patches) > 0
    assert len(ax.collections) > 0


@pytest.mark.integration
def test_stripplot_pointplot_custom_options(combo_data):
    grplot.set_theme("default")
    ax = plot2d(
        plot="stripplot+pointplot",
        df=combo_data,
        x="category",
        y="value",
        hue="group",
        dodge=0.2,
        alpha=0.5,
        size=5,
        linestyles="-",
    )
    assert len(ax.collections) > 0
    assert len(ax.lines) > 0
    assert ax.get_legend() is not None

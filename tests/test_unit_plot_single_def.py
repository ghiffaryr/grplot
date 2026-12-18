import inspect

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import pytest

import grplot
from grplot.features.plot.plot_single_def import _hue_level_count, plot_single_def


_SINGLE_PARAMS = inspect.signature(plot_single_def).parameters


def _single(plot, data, ax, x=None, y=None, **overrides):
    values = {name: None for name in _SINGLE_PARAMS}
    values.update(plot=plot, data=data, ax=ax, x=x, y=y, plot_group=None)
    values.update(overrides)
    return plot_single_def(**values)


@pytest.fixture(autouse=True)
def restore_theme():
    grplot.set_theme("bw")
    yield
    plt.close("all")
    grplot.set_theme("bw")


@pytest.fixture
def data():
    categories = ["A", "A", "B", "B", "C", "C"] * 5
    return pd.DataFrame(
        {
            "category": categories,
            "group": ["G1", "G2"] * 15,
            "value": np.arange(1.0, 31.0),
            "x": np.linspace(-2.0, 2.0, 30),
            "y": np.linspace(3.0, 1.0, 30),
        }
    )


@pytest.fixture
def ax():
    fig, axes = plt.subplots()
    yield axes
    plt.close(fig)


@pytest.mark.unit
def test_hue_level_count_edge_cases():
    assert _hue_level_count({"hue": ["a", "b", "a", "nan"]}, "hue", None) == 2
    assert _hue_level_count({"hue": ["a", "b"]}, "hue", ["x"]) == 1

    class BadLength:
        def __len__(self):
            raise RuntimeError("bad order")

    assert _hue_level_count({"hue": ["a"]}, "hue", BadLength()) is None
    assert _hue_level_count(object(), "hue", None) is None
    assert _hue_level_count({}, "hue", None) is None
    assert _hue_level_count({"hue": [object(), object()]}, "hue", None) is None


@pytest.mark.unit
@pytest.mark.parametrize(
    "plot",
    [
        "scatterplot",
        "lineplot",
        "histplot",
        "kdeplot",
        "ecdfplot",
        "rugplot",
        "stripplot",
        "swarmplot",
        "boxplot",
        "violinplot",
        "boxenplot",
        "pointplot",
        "barplot",
        "countplot",
        "regplot",
        "residplot",
    ],
)
def test_plot_single_def_missing_axis_errors(plot, data, ax):
    with pytest.raises(Exception, match="Define axis label!"):
        _single(plot, data, ax, x=None, y=None)


@pytest.mark.unit
@pytest.mark.parametrize("plot", ["pieplot", "treemapsplot", "packedbubblesplot"])
def test_plot_single_def_discrete_plot_axis_errors(plot, data, ax):
    with pytest.raises(Exception, match="Define axis label!"):
        _single(plot, data, ax, x=None, y=None)
    with pytest.raises(Exception, match="Ambiguous axis label!"):
        _single(plot, data, ax, x="category", y="value")


@pytest.mark.unit
def test_plot_single_def_unsupported_plot(data, ax):
    with pytest.raises(Exception, match="Unsupported plot!"):
        _single("unsupported", data, ax, x="x", y="y")


@pytest.mark.unit
def test_plot_single_def_scatter_and_line_options(data, ax):
    assert _single("scatterplot", data, ax, x="x", y="y", markers=True, legend="auto") is ax
    assert len(ax.collections) > 0
    ax.clear()
    assert (
        _single(
            "lineplot",
            data,
            ax,
            x="value",
            y="y",
            dashes=True,
            estimator="mean",
            n_boot=1000,
            orient="x",
            sort=True,
            err_style="band",
            legend="auto",
        )
        is ax
    )
    assert len(ax.lines) + len(ax.collections) > 0


@pytest.mark.unit
def test_plot_single_def_hist_kde_ecdf_rug_options(data, ax):
    _single(
        "histplot",
        data,
        ax,
        x="value",
        common_bins=True,
        common_norm=True,
        fill=True,
        shrink=1,
        thresh=0,
        cbar=False,
        legend=True,
    )
    assert len(ax.patches) > 0
    ax.clear()
    _single(
        "kdeplot",
        data,
        ax,
        x="value",
        multiple="layer",
        common_norm=True,
        common_grid=False,
        cumulative=False,
        bw_method="scott",
        bw_adjust=1,
        warn_singular=True,
        levels=10,
        thresh=0.05,
        gridsize=200,
        cut=3,
        legend=True,
        cbar=False,
    )
    assert len(ax.lines) + len(ax.collections) > 0
    ax.clear()
    _single("ecdfplot", data, ax, x="value", legend=True)
    assert len(ax.lines) > 0
    ax.clear()
    _single("rugplot", data, ax, x="value", height=0.025, expand_margins=True, legend=True)
    assert len(ax.lines) + len(ax.collections) > 0


@pytest.mark.unit
def test_plot_single_def_pie_treemap_packed_options(data, ax):
    _single(
        "pieplot",
        data,
        ax,
        x="category",
        pctdistance=0.6,
        shadow=False,
        labeldistance=1.1,
        startangle=0,
        radius=1,
        counterclock=True,
        center=(0, 0),
        frame=False,
        rotatelabels=False,
        normalize=True,
        autopct="%1.2f%%",
    )
    assert len(ax.patches) > 0
    ax.clear()
    _single(
        "treemapsplot",
        data,
        ax,
        x="category",
        norm_x=100,
        norm_y=100,
        treemaps_pad=False,
        text=False,
    )
    assert len(ax.patches) > 0
    ax.clear()
    _single(
        "packedbubblesplot",
        data,
        ax,
        x="category",
        bubble_spacing=0.1,
        text=False,
    )
    assert len(ax.patches) + len(ax.collections) > 0


@pytest.mark.unit
def test_plot_single_def_categorical_options(data, ax):
    cases = [
        (
            "stripplot",
            dict(x="category", y="value", edgecolor="auto", native_scale=False, legend="auto"),
        ),
        (
            "swarmplot",
            dict(x="category", y="value", dodge=False, size=5, linewidth=0, native_scale=False, legend="auto"),
        ),
        (
            "boxplot",
            dict(
                x="category",
                y="value",
                gap=0,
                linecolor="auto",
                native_scale=False,
                legend="auto",
                showmeans=False,
                meanprops={
                    "marker": "s",
                    "markerfacecolor": "white",
                    "markeredgecolor": ".3",
                },
            ),
        ),
        (
            "violinplot",
            dict(
                x="category",
                y="value",
                saturation=0.75,
                fill=True,
                split=False,
                width=0.8,
                dodge="auto",
                gap=0,
                linecolor="auto",
                cut=2,
                gridsize=100,
                bw_method="scott",
                bw_adjust=1,
                density_norm="area",
                common_norm=True,
                native_scale=False,
                legend="auto",
            ),
        ),
        (
            "boxenplot",
            dict(
                x="category",
                y="value",
                saturation=0.75,
                fill=True,
                dodge=True,
                width=0.8,
                gap=0,
                width_method="exponential",
                k_depth="tukey",
                outlier_prop=0.007,
                trust_alpha=0.05,
                showfliers=True,
                native_scale=False,
                legend="auto",
            ),
        ),
        (
            "pointplot",
            dict(
                x="category",
                y="value",
                hue="group",
                estimator="mean",
                n_boot=1000,
                markers=["o", "s"],
                linestyles=["-", "--"],
                native_scale=False,
                capsize=0,
                legend="auto",
            ),
        ),
        (
            "barplot",
            dict(
                x="category",
                y="value",
                estimator="mean",
                n_boot=1000,
                saturation=0.75,
                fill=True,
                width=0.8,
                gap=0,
                native_scale=False,
                legend="auto",
                capsize=0,
            ),
        ),
        (
            "countplot",
            dict(
                x="category",
                saturation=0.75,
                fill=True,
                stat="count",
                width=0.8,
                dodge="auto",
                native_scale=False,
                legend="auto",
            ),
        ),
    ]
    for plot, kwargs in cases:
        fig, local_ax = plt.subplots()
        try:
            assert _single(plot, data, local_ax, **kwargs) is local_ax
            assert len(local_ax.patches) + len(local_ax.collections) + len(local_ax.lines) > 0
        finally:
            plt.close(fig)
    assert ax.get_legend() is None


@pytest.mark.unit
def test_plot_single_def_paretoplot_both_orientations(data):
    options = dict(
        estimator="mean",
        n_boot=1000,
        saturation=0.75,
        fill=True,
        width=0.8,
        dodge=True,
        gap=0,
        native_scale=False,
        legend="auto",
        capsize=0,
        color2=".26",
        marker="D",
        markersize=7,
    )
    for x_col, y_col in (("category", "value"), ("value", "category")):
        for kwargs in (dict(x=x_col, y=y_col), dict(x=x_col, y=y_col, **options)):
            fig, local_ax = plt.subplots()
            try:
                assert _single("paretoplot", data, local_ax, **kwargs) is local_ax
                assert len(local_ax.figure.axes) == 2
                assert len(local_ax.patches) > 0
                assert any(len(axis.lines) > 0 for axis in local_ax.figure.axes)
            finally:
                plt.close(fig)


@pytest.mark.unit
def test_plot_single_def_regplot_and_residplot_options(data, ax):
    _single(
        "regplot",
        data,
        ax,
        x="x",
        y="y",
        scatter=True,
        fit_reg=True,
        ci=95,
        n_boot=1000,
        order=1,
        logistic=False,
        lowess=False,
        robust=False,
        regplot_logx=False,
        truncate=True,
        dropna=True,
        marker="o",
    )
    assert len(ax.lines) + len(ax.collections) > 0
    ax.clear()
    _single(
        "residplot",
        data,
        ax,
        x="x",
        y="y",
        lowess=False,
        order=1,
        robust=False,
        dropna=True,
    )
    assert len(ax.lines) + len(ax.collections) > 0

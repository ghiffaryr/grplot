import matplotlib.pyplot as plt
import pandas as pd
import pytest

from grplot.features.font.check_fontcolor import check_fontcolor
from grplot.features.font.check_fontsize import check_fontsize
from grplot.features.font.font_def import _paretoplot_siblings, font_def


@pytest.fixture
def fig_ax():
    fig, ax = plt.subplots()
    yield fig, ax
    plt.close(fig)


@pytest.mark.unit
def test_font_def_applies_sizes_and_colors(fig_ax):
    fig, ax = fig_ax
    df = pd.DataFrame({"x": [1, 2], "y": [3, 4]})
    ax.set_xticks([1, 2])
    ax.set_yticks([3, 4])
    result = font_def(
        plot="scatterplot",
        df=df,
        x="x",
        y="y",
        ax=ax,
        tick_fontsize=8,
        label_fontsize=12,
        tick_fontcolor="red",
        label_fontcolor="blue",
    )
    fig.canvas.draw()
    assert result is ax
    assert ax.xaxis.get_label().get_fontsize() == 12
    assert ax.yaxis.get_label().get_fontsize() == 12
    assert ax.xaxis.get_label().get_color() == "blue"
    assert ax.yaxis.get_label().get_color() == "blue"
    assert [label.get_fontsize() for label in ax.get_xticklabels()] == [8, 8]
    assert [label.get_color() for label in ax.get_xticklabels()] == ["red", "red"]
    assert [label.get_fontsize() for label in ax.get_yticklabels()] == [8, 8]
    assert [label.get_color() for label in ax.get_yticklabels()] == ["red", "red"]


@pytest.mark.unit
def test_font_def_noop_when_all_options_none(fig_ax):
    _, ax = fig_ax
    df = pd.DataFrame({"x": [1, 2], "y": [3, 4]})
    assert font_def("scatterplot", df, "x", "y", ax, None, None) is ax


@pytest.mark.unit
def test_font_def_rejects_bad_arguments(fig_ax):
    _, ax = fig_ax
    df = pd.DataFrame({"x": [1, 2], "y": [3, 4]})
    with pytest.raises(Exception, match="Unknown tick fontsize argument!"):
        font_def("scatterplot", df, "x", "y", ax, "bad", None)
    with pytest.raises(Exception, match="Unknown label fontsize argument!"):
        font_def("scatterplot", df, "x", "y", ax, None, "bad")
    with pytest.raises(Exception, match="Unknown tick fontcolor argument!"):
        font_def("scatterplot", df, "x", "y", ax, None, None, tick_fontcolor="bad")
    with pytest.raises(Exception, match="Unknown label fontcolor argument!"):
        font_def("scatterplot", df, "x", "y", ax, None, None, label_fontcolor="bad")


@pytest.mark.unit
def test_paretoplot_font_paths_with_category_x_and_y():
    cat_num = pd.DataFrame({"cat": ["A", "B", "C"], "val": [1.0, 2.0, 3.0]})
    fig, (ax, sibling) = plt.subplots(2, 1, sharex=True)
    try:
        target = _paretoplot_siblings("paretoplot", cat_num, "cat", "val", ax)[0]
        font_def(
            "paretoplot",
            cat_num,
            "cat",
            "val",
            ax,
            tick_fontsize=8,
            label_fontsize=12,
            tick_fontcolor="red",
            label_fontcolor="blue",
        )
        fig.canvas.draw()
        assert target.yaxis.get_label().get_fontsize() == 12
        assert target.xaxis.get_label().get_color() == "blue"
        assert {label.get_fontsize() for label in target.get_xticklabels()} == {8}
        assert {label.get_color() for label in target.get_xticklabels()} == {"red"}
    finally:
        plt.close(fig)


@pytest.mark.unit
def test_paretoplot_font_paths_with_numeric_x_and_category_y():
    num_cat = pd.DataFrame({"val": [1.0, 2.0, 3.0], "cat": ["A", "B", "C"]})
    fig, (ax, sibling) = plt.subplots(1, 2, sharey=True)
    try:
        target = _paretoplot_siblings("paretoplot", num_cat, "val", "cat", ax)[0]
        font_def(
            "paretoplot",
            num_cat,
            "val",
            "cat",
            ax,
            tick_fontsize=8,
            label_fontsize=12,
            tick_fontcolor="red",
            label_fontcolor="blue",
        )
        fig.canvas.draw()
        assert target.xaxis.get_label().get_fontsize() == 12
        assert target.yaxis.get_label().get_color() == "blue"
        assert {label.get_fontsize() for label in target.get_xticklabels()} == {8}
        assert {label.get_color() for label in target.get_xticklabels()} == {"red"}
    finally:
        plt.close(fig)


@pytest.mark.unit
def test_paretoplot_font_invalid_data_raises(fig_ax):
    _, ax = fig_ax
    invalid = pd.DataFrame({"x": [1.0, 2.0], "y": [3.0, 4.0]})
    with pytest.raises(Exception, match="Either x or y must be numerical or object data type!"):
        font_def("paretoplot", invalid, "x", "y", ax, 8, None)
    with pytest.raises(Exception, match="Either x or y must be numerical or object data type!"):
        font_def("paretoplot", invalid, "x", "y", ax, None, 8)
    with pytest.raises(Exception, match="Either x or y must be numerical or object data type!"):
        font_def("paretoplot", invalid, "x", "y", ax, None, None, tick_fontcolor="red")
    assert _paretoplot_siblings("scatterplot", invalid, "x", "y", ax) == []


@pytest.mark.unit
def test_check_font_helpers_resolve_shared_defaults():
    sizes = check_fontsize(
        fontsize=10,
        tick_fontsize=None,
        legend_fontsize=None,
        text_fontsize=None,
        label_fontsize=None,
        title_fontsize=None,
        axes="[1,1]",
    )
    assert sizes == (10, 10, 10, 10, 10)
    custom_sizes = check_fontsize(
        fontsize=10,
        tick_fontsize=8,
        legend_fontsize=9,
        text_fontsize=11,
        label_fontsize=12,
        title_fontsize=14,
        axes="[1,1]",
    )
    assert custom_sizes == (8, 9, 11, 12, 14)
    colors = check_fontcolor(
        fontcolor="black",
        tick_fontcolor=None,
        legend_fontcolor=None,
        text_fontcolor=None,
        label_fontcolor=None,
        title_fontcolor=None,
        axes="[1,1]",
    )
    assert colors == ("black", "black", "black", "black", "black")
    custom_colors = check_fontcolor(
        fontcolor="black",
        tick_fontcolor="red",
        legend_fontcolor="blue",
        text_fontcolor="green",
        label_fontcolor="orange",
        title_fontcolor="purple",
        axes="[1,1]",
    )
    assert custom_colors == ("red", "blue", "green", "orange", "purple")

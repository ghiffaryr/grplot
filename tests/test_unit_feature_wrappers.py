import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import pytest

from grplot.features.add.label_add.check_label_add import check_label_add
from grplot.features.add.label_add.label_add_def import label_add_def
from grplot.features.add.label_add.label_add_type import label_add_type
from grplot.features.add.tick_add.check_tick_add import check_tick_add
from grplot.features.add.tick_add.tick_add_def import tick_add_def
from grplot.features.add.tick_add.tick_add_type import tick_add_type
from grplot.features.dt.check_dt import check_dt
from grplot.features.dt.dt_def import dt_def
from grplot.features.dt.dt_type import dt_type
from grplot.features.label.check_label import check_label
from grplot.features.label.label_def import label_def
from grplot.features.label.label_type import label_type
from grplot.features.lim.check_lim import check_lim
from grplot.features.lim.lim_def import lim_def
from grplot.features.lim.lim_type import lim_type
from grplot.features.log.check_log import check_log
from grplot.features.log.log_def import log_def
from grplot.features.log.log_type import log_type
from grplot.features.pad.check_pad import check_pad
from grplot.features.rot.check_rot import check_rot
from grplot.features.rot.rot_def import rot_def
from grplot.features.rot.rot_type import rot_type
from grplot.features.sep.tick_sep.tick_sep_data_def import tick_sep_data_def
from grplot.features.sep.tick_sep.tick_sep_type import tick_sep_type
from grplot.features.statdesc.statdesc_plot_def import statdesc_plot_def
from grplot.features.title.check_title import check_title
from grplot.features.title.title_def import title_def
from grplot.hotfix.histplot_legend_fix import histplot_legend_fix
from grplot.hotfix.histplot_percent_add import histplot_percent_add


@pytest.fixture
def fig_ax():
    fig, ax = plt.subplots()
    yield fig, ax
    plt.close(fig)


@pytest.mark.unit
def test_label_helpers_and_errors(fig_ax):
    _, ax = fig_ax
    check_label(ax, "X", "Y", "[1,1]")
    assert ax.get_xlabel() == "X" and ax.get_ylabel() == "Y"
    check_label(ax, None, None, "[1,1]")
    assert ax.get_xlabel() == "X" and ax.get_ylabel() == "Y"
    label_type(ax, "x", None, "[1,1]")
    label_type(ax, "x", {"[1,1]": "Sales"}, "[1,1]")
    label_type(ax, "y", "Profit", "[1,1]")
    assert ax.get_xlabel() == "Sales" and ax.get_ylabel() == "Profit"
    with pytest.raises(Exception, match="Unknown label argument!"):
        label_type(ax, "x", 42, "[1,1]")
    with pytest.raises(Exception, match="Unsupported axis!"):
        label_def(ax, "z", "Value")


@pytest.mark.unit
def test_title_helpers_and_error_paths(fig_ax):
    _, ax = fig_ax
    title_def(ax, "Plain", None)
    assert ax.get_title() == "Plain"
    title_def(ax, "Sized", 12)
    assert ax.get_title() == "Sized" and ax.title.get_fontsize() == 12
    title_def(ax, "Colored", None, "red")
    assert ax.get_title() == "Colored" and ax.title.get_color() == "red"
    title_def(ax, "Styled", 14, "blue")
    assert ax.get_title() == "Styled"
    assert ax.title.get_fontsize() == 14 and ax.title.get_color() == "blue"
    with pytest.raises(Exception, match="Unknown title fontsize or fontcolor argument!"):
        title_def(ax, "Bad", "bad")
    with pytest.raises(Exception, match="Unknown title fontsize or fontcolor argument!"):
        title_def(ax, "Bad", None, object())
    check_title(ax, "Checked", 10, "[1,1]")
    assert ax.get_title() == "Checked"
    check_title(ax, {"[1,1]": "Mapped"}, 10, "[1,1]")
    assert ax.get_title() == "Mapped"
    check_title(ax, None, 10, "[1,1]")
    assert ax.get_title() == "Mapped"
    with pytest.raises(Exception, match="Unknown title argument!"):
        check_title(ax, 42, 10, "[1,1]")


@pytest.mark.unit
def test_lim_helpers_and_errors(fig_ax):
    _, ax = fig_ax
    lim_def(ax, "x", [0, 10])
    lim_def(ax, "y", [2, 8])
    assert ax.get_xlim() == (0.0, 10.0)
    assert ax.get_ylim() == (2.0, 8.0)
    lim_type(ax, "x", None, "X", "[1,1]")
    lim_type(ax, "x", {"[1,1]": {"X": [1, 5]}}, "X", "[1,1]")
    assert ax.get_xlim() == (1.0, 5.0)
    check_lim(ax, [3, 6], None, None, "X", "Y", "[1,1]")
    assert ax.get_xlim() == (3.0, 6.0)
    assert ax.get_ylim() == (3.0, 6.0)
    check_lim(ax, [0, 10], [4, 7], [5, 9], "X", "Y", "[1,1]")
    assert ax.get_xlim() == (4.0, 7.0)
    assert ax.get_ylim() == (5.0, 9.0)
    check_lim(ax, [0, 10], None, None, None, None, "[1,1]")
    with pytest.raises(Exception, match="Unknown lim argument!"):
        lim_def(ax, "x", object())
    with pytest.raises(Exception, match="Unknown lim argument!"):
        lim_type(ax, "x", 42, "X", "[1,1]")
    with pytest.raises(Exception, match="Unsupported axis!"):
        lim_def(ax, "z", [0, 1])


@pytest.mark.unit
def test_log_helpers_and_errors(fig_ax):
    _, ax = fig_ax
    log_def(ax, "x", "log")
    log_def(ax, "y", "symlog")
    assert ax.get_xscale() == "log" and ax.get_yscale() == "symlog"
    log_type(ax, "x", None, "X", "[1,1]")
    log_type(ax, "x", {"[1,1]": {"X": "linear"}}, "X", "[1,1]")
    assert ax.get_xscale() == "linear"
    check_log(ax, "log", None, None, "X", "Y", "[1,1]")
    assert ax.get_xscale() == "log" and ax.get_yscale() == "log"
    check_log(ax, None, "linear", "symlog", "X", "Y", "[1,1]")
    assert ax.get_xscale() == "linear" and ax.get_yscale() == "symlog"
    check_log(ax, "log", None, None, None, None, "[1,1]")
    with pytest.raises(Exception, match="Unknown log argument!"):
        log_def(ax, "x", "not-a-scale")
    with pytest.raises(Exception, match="Unknown log argument!"):
        log_type(ax, "x", 42, "X", "[1,1]")
    with pytest.raises(Exception, match="Unsupported axis!"):
        log_def(ax, "z", "log")


@pytest.mark.unit
def test_rot_helpers_and_errors(fig_ax):
    fig, ax = fig_ax
    ax.set_xticks([1, 2])
    ax.set_yticks([3, 4])
    rot_def(ax, "x", 45)
    rot_def(ax, "y", 90)
    ax.set_xticklabels(["1", "2"])
    ax.set_yticklabels(["3", "4"])
    assert [t.get_rotation() for t in ax.get_xticklabels()] == [45, 45]
    assert [t.get_rotation() for t in ax.get_yticklabels()] == [90, 90]
    rot_type(ax, "x", None, "X", "[1,1]")
    rot_type(ax, "x", {"[1,1]": {"X": 30}}, "X", "[1,1]")
    check_rot(ax, 15, None, None, "X", "Y", "[1,1]")
    assert [t.get_rotation() for t in ax.get_xticklabels()] == [15, 15]
    assert [t.get_rotation() for t in ax.get_yticklabels()] == [15, 15]
    check_rot(ax, None, 0, 60, "X", "Y", "[1,1]")
    assert [t.get_rotation() for t in ax.get_xticklabels()] == [0, 0]
    assert [t.get_rotation() for t in ax.get_yticklabels()] == [60, 60]
    check_rot(ax, 0, None, None, None, None, "[1,1]")
    with pytest.raises(Exception, match="Unknown rot argument!"):
        rot_def(ax, "x", object())
    with pytest.raises(Exception, match="Unknown rot argument!"):
        rot_type(ax, "x", "bad", "X", "[1,1]")
    with pytest.raises(Exception, match="Unsupported axis!"):
        rot_def(ax, "z", 0)
    fig.canvas.draw()


@pytest.mark.unit
def test_dt_helpers_and_errors(fig_ax):
    _, ax = fig_ax
    dt_def(ax, "x", "%Y-%m")
    dt_def(ax, "y", "%d/%m")
    assert ax.xaxis.get_major_formatter().fmt == "%Y-%m"
    assert ax.yaxis.get_major_formatter().fmt == "%d/%m"
    dt_type(ax, "x", None, "X", "[1,1]")
    dt_type(ax, "x", {"[1,1]": {"X": "%Y"}}, "X", "[1,1]")
    assert ax.xaxis.get_major_formatter().fmt == "%Y"
    check_dt(ax, "%Y", None, None, "X", "Y", "[1,1]")
    assert ax.xaxis.get_major_formatter().fmt == "%Y"
    assert ax.yaxis.get_major_formatter().fmt == "%Y"
    check_dt(ax, None, "%m", "%d", "X", "Y", "[1,1]")
    assert ax.xaxis.get_major_formatter().fmt == "%m"
    assert ax.yaxis.get_major_formatter().fmt == "%d"
    check_dt(ax, "%Y", None, None, None, None, "[1,1]")
    with pytest.raises(Exception, match="Unknown dt argument!"):
        dt_type(ax, "x", 42, "X", "[1,1]")
    with pytest.raises(Exception, match="Unsupported axis!"):
        dt_def(ax, "z", "%Y")


@pytest.mark.unit
def test_tick_add_and_label_add_helpers_and_wrappers(monkeypatch, fig_ax):
    fig, ax = fig_ax
    ax.set_xticks([-1, 2])
    ax.set_yticks([-3, 4])
    fig.canvas.draw()
    tick_add_def(ax, "x", "USD_")
    assert [t.get_text() for t in ax.get_xticklabels()] == ["USD−1", "USD2"]
    tick_add_def(ax, "y", "_kg")
    assert [t.get_text() for t in ax.get_yticklabels()] == ["−3kg", "4kg"]
    with pytest.raises(Exception, match="Unknown tick add argument!"):
        tick_add_def(ax, "x", "USD")
    with pytest.raises(Exception, match="Unsupported axis!"):
        tick_add_def(ax, "z", "USD_")
    ax.set_xlabel("Sales")
    ax.set_ylabel("Profit")
    label_add_def(ax, "x", "USD_")
    label_add_def(ax, "y", "_net")
    assert ax.get_xlabel() == "USDSales"
    assert ax.get_ylabel() == "Profitnet"
    label_add_def(ax, "x", "pre_post")
    assert ax.get_xlabel() == "preUSDSalespost"
    label_add_def(ax, "y", "pre_post")
    assert ax.get_ylabel() == "preProfitnetpost"
    with pytest.raises(Exception, match="Unknown label add argument!"):
        label_add_def(ax, "x", "USD")
    with pytest.raises(Exception, match="Unsupported axis!"):
        label_add_def(ax, "z", "USD_")

    assert tick_add_type(ax, "x", None, "X", "[1,1]") is ax
    assert tick_add_type(ax, "x", {"[1,1]": {"X": "USD_"}}, "X", "[1,1]") is ax
    with pytest.raises(Exception, match="Unknown tick add argument!"):
        tick_add_type(ax, "x", 42, "X", "[1,1]")
    assert label_add_type(ax, "x", None, "X", "[1,1]") is ax
    assert label_add_type(ax, "x", {"[1,1]": {"X": "USD_"}}, "X", "[1,1]") is ax
    with pytest.raises(Exception, match="Unknown label add argument!"):
        label_add_type(ax, "x", 42, "X", "[1,1]")

    tick_calls = []
    monkeypatch.setattr("grplot.features.add.tick_add.check_tick_add.tick_add_type", lambda **kw: tick_calls.append(kw))
    check_tick_add(ax, "_", None, None, None, None, "[1,1]")
    assert tick_calls == []
    check_tick_add(ax, "_", None, None, "X", "Y", "[1,1]")
    assert tick_calls[-2]["add"] == "_" and tick_calls[-1]["add"] == "_"
    tick_calls.clear()
    check_tick_add(ax, "_", "xadd", "yadd", "X", "Y", "[1,1]")
    assert tick_calls == [
        dict(ax=ax, axis="x", add="xadd", axislabel="X", axes="[1,1]"),
        dict(ax=ax, axis="y", add="yadd", axislabel="Y", axes="[1,1]"),
    ]
    label_calls = []
    monkeypatch.setattr("grplot.features.add.label_add.check_label_add.label_add_type", lambda **kw: label_calls.append(kw))
    check_label_add(ax, "_", None, None, None, None, "[1,1]")
    assert label_calls == []
    check_label_add(ax, "_", None, None, "X", "Y", "[1,1]")
    assert label_calls[-2]["add"] == "_" and label_calls[-1]["add"] == "_"
    label_calls.clear()
    check_label_add(ax, "_", "xadd", "yadd", "X", "Y", "[1,1]")
    assert label_calls == [
        dict(ax=ax, axis="x", add="xadd", axislabel="X", axes="[1,1]"),
        dict(ax=ax, axis="y", add="yadd", axislabel="Y", axes="[1,1]"),
    ]


@pytest.mark.unit
def test_tick_sep_type_and_data_def_paths(fig_ax):
    _, ax = fig_ax
    ax.set_xticks([1000, 2000])
    ax.set_yticks([1000, 2000])
    df = pd.DataFrame({"Sales": [1000.0, 2000.0], "Label": ["a", "b"]})
    assert tick_sep_type(df, ax, "x", None, "Sales", "[1,1]") is ax
    assert tick_sep_type(df, ax, "x", {"[1,1]": {"Sales": ","}}, "Sales", "[1,1]") is ax
    with pytest.raises(Exception, match="Unknown sep argument!"):
        tick_sep_type(df, ax, "x", 42, "Sales", "[1,1]")
    assert tick_sep_data_def(df, ax, "x", "Sales", ",") is ax
    assert tick_sep_data_def(df, ax, "x", "Label", ",") is ax
    assert tick_sep_data_def({}, ax, "x", "Probability", ",c") is ax
    assert tick_sep_data_def({}, ax, "y", "Density", ".cL") is ax
    assert tick_sep_data_def({}, ax, "x", "Unknown", ",") is ax
    assert tick_sep_data_def({}, ax, "x", "Percent", ".") is ax


@pytest.mark.unit
def test_statdesc_plot_def_axes_and_errors(fig_ax):
    _, ax = fig_ax
    assert statdesc_plot_def(ax, "x", 5.0, None, "count", "5") is ax
    assert statdesc_plot_def(ax, "x", 5.0, "red", "min", "5") is ax
    assert statdesc_plot_def(ax, "y", 6.0, "blue", "max", "6") is ax
    assert len(ax.get_lines()) == 3
    with pytest.raises(Exception, match="Unsupported axis!"):
        statdesc_plot_def(ax, "z", 5.0, "red", "min", "5")


@pytest.mark.unit
def test_check_pad_paths(fig_ax):
    fig, _ = fig_ax
    assert check_pad(fig, None, None, None) is fig
    assert check_pad(fig, 1.0, 2.0, None) is fig
    assert check_pad(fig, None, None, 1.5) is fig
    with pytest.raises(Exception, match="hpad argument must not be None!"):
        check_pad(fig, None, 2.0, None)
    with pytest.raises(Exception, match="wpad argument must not be None!"):
        check_pad(fig, 1.0, None, None)


@pytest.mark.unit
@pytest.mark.parametrize(
    "plot, tick_add, xtick_add, ytick_add, xlabel, ylabel, expected_tick, expected_xtick, expected_ytick",
    [
        ("scatterplot", None, None, None, "Percent", "Y", None, None, None),
        ("histplot", None, None, None, "Percent", "Y", {"Percent": "_%"}, None, None),
        ("histplot", {"A": "_a"}, {"B": "_b"}, None, "Percent", "Y", {"A": "_a"}, {"B": "_b", "Percent": "_%"}, None),
        ("histplot", {"A": "_a"}, None, None, "Percent", "Y", {"A": "_a", "Percent": "_%"}, None, None),
        ("histplot", None, {"B": "_b"}, None, "Percent", "Y", None, {"B": "_b", "Percent": "_%"}, None),
        ("histplot", None, None, {"C": "_c"}, "X", "Percent", None, None, {"C": "_c", "Percent": "_%"}),
        ("histplot", {"A": "_a"}, None, None, "X", "Percent", {"A": "_a", "Percent": "_%"}, None, None),
        ("histplot", {"A": "_a"}, None, {"C": "_c"}, "X", "Percent", {"A": "_a"}, None, {"C": "_c", "Percent": "_%"}),
        ("histplot", {"A": "_a"}, None, None, "X", "Y", {"A": "_a"}, None, None),
    ],
)
def test_histplot_percent_add_all_paths(
    plot,
    tick_add,
    xtick_add,
    ytick_add,
    xlabel,
    ylabel,
    expected_tick,
    expected_xtick,
    expected_ytick,
):
    result = histplot_percent_add(
        plot=plot,
        tick_add=tick_add,
        xtick_add=xtick_add,
        ytick_add=ytick_add,
        xaxislabel=xlabel,
        yaxislabel=ylabel,
    )
    assert result == (expected_tick, expected_xtick, expected_ytick)


@pytest.mark.unit
def test_histplot_legend_fix_paths(fig_ax):
    _, ax = fig_ax
    line = ax.plot([0, 1], [0, 1], label="A")[0]
    ax.legend([line], ["A"])
    h, l = histplot_legend_fix("histplot", ax, "hue", None, 8, legend_fontcolor="red")
    assert len(h) == 1
    assert l == ["A"]
    legend = ax.get_legend()
    assert legend is not None
    assert [t.get_text() for t in legend.get_texts()] == ["A"]
    assert legend.get_texts()[0].get_fontsize() == 8
    assert legend.get_texts()[0].get_color() == "red"
    assert histplot_legend_fix("scatterplot", ax, "hue", None, 8) == ([], [])
    assert histplot_legend_fix("histplot", ax, None, None, 8) == ([], [])

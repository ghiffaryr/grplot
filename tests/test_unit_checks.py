import matplotlib.pyplot as plt
import pytest

from grplot.features.legend.check_legend import check_legend, dedupe_legend
from grplot.features.sep.tick_sep.check_tick_sep import check_tick_sep
from grplot.features.statdesc.check_statdesc import check_statdesc
from grplot.features.text.check_text import check_text


@pytest.mark.unit
def test_check_text_delegates_axis_overrides(monkeypatch):
    calls = []

    def recorder(**kwargs):
        calls.append(kwargs)

    monkeypatch.setattr("grplot.features.text.check_text.text_type", recorder)
    df = {"x": [1], "y": [2]}
    ax = object()
    base = dict(
        plot="scatterplot",
        df=df,
        x="xcol",
        y="ycol",
        ax=ax,
        ci="ci",
        errorbar="err",
        hue="hue",
        multiple="fill",
        text="i",
        sep=",",
        add="USD_",
        text_fontsize=8,
        text_fontcolor="red",
        axes="[1,1]",
    )

    for xtext in [None, "h"]:
        for xsep in [None, "."]:
            for xadd in [None, "_kg"]:
                calls.clear()
                check_text(
                    xaxislabel="X",
                    yaxislabel=None,
                    xtext=xtext,
                    xsep=xsep,
                    xadd=xadd,
                    ytext=None,
                    ysep=None,
                    yadd=None,
                    **base,
                )
                assert calls == [
                    dict(
                        plot="scatterplot",
                        df=df,
                        ax=ax,
                        ci="ci",
                        errorbar="err",
                        hue="hue",
                        multiple="fill",
                        axis="x",
                        text=xtext if xtext is not None else "i",
                        sep=xsep if xsep is not None else ",",
                        add=xadd if xadd is not None else "USD_",
                        text_fontsize=8,
                        text_fontcolor="red",
                        naxislabel="xcol",
                        axislabel="X",
                        axes="[1,1]",
                    )
                ]

    for ytext in [None, "v"]:
        for ysep in [None, "."]:
            for yadd in [None, "_kg"]:
                calls.clear()
                check_text(
                    xaxislabel=None,
                    yaxislabel="Y",
                    xtext=None,
                    xsep=None,
                    xadd=None,
                    ytext=ytext,
                    ysep=ysep,
                    yadd=yadd,
                    **base,
                )
                assert calls == [
                    dict(
                        plot="scatterplot",
                        df=df,
                        ax=ax,
                        ci="ci",
                        errorbar="err",
                        hue="hue",
                        multiple="fill",
                        axis="y",
                        text=ytext if ytext is not None else "i",
                        sep=ysep if ysep is not None else ",",
                        add=yadd if yadd is not None else "USD_",
                        text_fontsize=8,
                        text_fontcolor="red",
                        naxislabel="ycol",
                        axislabel="Y",
                        axes="[1,1]",
                    )
                ]

    calls.clear()
    check_text(
        xaxislabel=None,
        yaxislabel=None,
        xtext=None,
        xsep=None,
        xadd=None,
        ytext=None,
        ysep=None,
        yadd=None,
        **base,
    )
    assert calls == []


@pytest.mark.unit
def test_check_text_pieplot_delegates_without_axis_label(monkeypatch):
    calls = []

    def recorder(**kwargs):
        calls.append(kwargs)

    monkeypatch.setattr("grplot.features.text.check_text.text_type", recorder)
    df = {"x": [1], "y": [2]}
    ax = object()
    base = dict(
        plot="pieplot",
        df=df,
        ax=ax,
        ci="ci",
        errorbar="err",
        hue="hue",
        multiple="fill",
        text="i",
        sep=",",
        add="USD_",
        text_fontsize=8,
        text_fontcolor="red",
        axes="[1,1]",
        xaxislabel="ignored-x",
        yaxislabel="ignored-y",
    )
    for xtext in [None, "h"]:
        for xsep in [None, "."]:
            for xadd in [None, "_kg"]:
                calls.clear()
                check_text(
                    x="xcol",
                    y=None,
                    xtext=xtext,
                    xsep=xsep,
                    xadd=xadd,
                    ytext=None,
                    ysep=None,
                    yadd=None,
                    **base,
                )
                assert calls == [
                    dict(
                        plot="pieplot",
                        df=df,
                        ax=ax,
                        ci=None,
                        errorbar="err",
                        hue=None,
                        multiple=None,
                        axis=None,
                        text=xtext if xtext is not None else "i",
                        sep=xsep if xsep is not None else ",",
                        add=xadd if xadd is not None else "USD_",
                        text_fontsize=8,
                        text_fontcolor="red",
                        naxislabel="xcol",
                        axislabel=None,
                        axes="[1,1]",
                    )
                ]
    for ytext in [None, "v"]:
        for ysep in [None, "."]:
            for yadd in [None, "_kg"]:
                calls.clear()
                check_text(
                    x=None,
                    y="ycol",
                    xtext=None,
                    xsep=None,
                    xadd=None,
                    ytext=ytext,
                    ysep=ysep,
                    yadd=yadd,
                    **base,
                )
                assert calls == [
                    dict(
                        plot="pieplot",
                        df=df,
                        ax=ax,
                        ci=None,
                        errorbar="err",
                        hue=None,
                        multiple=None,
                        axis=None,
                        text=ytext if ytext is not None else "i",
                        sep=ysep if ysep is not None else ",",
                        add=yadd if yadd is not None else "USD_",
                        text_fontsize=8,
                        text_fontcolor="red",
                        naxislabel="ycol",
                        axislabel=None,
                        axes="[1,1]",
                    )
                ]
    calls.clear()
    check_text(
        x=None,
        y=None,
        xtext=None,
        xsep=None,
        xadd=None,
        ytext=None,
        ysep=None,
        yadd=None,
        **base,
    )
    assert calls == []


@pytest.mark.unit
def test_check_statdesc_delegates_axis_overrides(monkeypatch):
    calls = []

    def recorder(**kwargs):
        calls.append(kwargs)

    monkeypatch.setattr("grplot.features.statdesc.check_statdesc.statdesc_type", recorder)
    df = {"x": [1], "y": [2]}
    ax = object()
    base = dict(
        df=df,
        ax=ax,
        statdesc="mean",
        sep=",",
        add="USD_",
        axes="[1,1]",
    )
    for xstatdesc in [None, "median"]:
        for xsep in [None, "."]:
            for xadd in [None, "_kg"]:
                calls.clear()
                check_statdesc(
                    xstatdesc=xstatdesc,
                    xsep=xsep,
                    xadd=xadd,
                    ystatdesc=None,
                    ysep=None,
                    yadd=None,
                    xaxislabel="X",
                    yaxislabel=None,
                    **base,
                )
                assert calls == [
                    dict(
                        df=df,
                        ax=ax,
                        axis="x",
                        statdesc=xstatdesc if xstatdesc is not None else "mean",
                        sep=xsep if xsep is not None else ",",
                        add=xadd if xadd is not None else "USD_",
                        axislabel="X",
                        axes="[1,1]",
                    )
                ]
    for ystatdesc in [None, "median"]:
        for ysep in [None, "."]:
            for yadd in [None, "_kg"]:
                calls.clear()
                check_statdesc(
                    xstatdesc=None,
                    xsep=None,
                    xadd=None,
                    ystatdesc=ystatdesc,
                    ysep=ysep,
                    yadd=yadd,
                    xaxislabel=None,
                    yaxislabel="Y",
                    **base,
                )
                assert calls == [
                    dict(
                        df=df,
                        ax=ax,
                        axis="y",
                        statdesc=ystatdesc if ystatdesc is not None else "mean",
                        sep=ysep if ysep is not None else ",",
                        add=yadd if yadd is not None else "USD_",
                        axislabel="Y",
                        axes="[1,1]",
                    )
                ]
    calls.clear()
    check_statdesc(
        xstatdesc=None,
        xsep=None,
        xadd=None,
        ystatdesc=None,
        ysep=None,
        yadd=None,
        xaxislabel=None,
        yaxislabel=None,
        **base,
    )
    assert calls == []


@pytest.mark.unit
@pytest.mark.parametrize(
    "xsep, ysep, expected_x, expected_y",
    [
        (None, None, ",", ","),
        (":", None, ":", ","),
        (None, ".", ",", "."),
        (":", ".", ":", "."),
    ],
)
def test_check_tick_sep_delegates_axis_overrides(monkeypatch, xsep, ysep, expected_x, expected_y):
    calls = []

    def recorder(**kwargs):
        calls.append(kwargs)

    monkeypatch.setattr("grplot.features.sep.tick_sep.check_tick_sep.tick_sep_type", recorder)
    df = {"x": [1], "y": [2]}
    ax = object()
    assert (
        check_tick_sep(
            df=df,
            ax=ax,
            sep=",",
            xsep=xsep,
            ysep=ysep,
            xaxislabel="X",
            yaxislabel="Y",
            axes="[1,1]",
        )
        is ax
    )
    assert calls == [
        dict(df=df, ax=ax, axis="x", sep=expected_x, axislabel="X", axes="[1,1]"),
        dict(df=df, ax=ax, axis="y", sep=expected_y, axislabel="Y", axes="[1,1]"),
    ]


@pytest.mark.unit
def test_check_tick_sep_skips_missing_axis_labels(monkeypatch):
    calls = []
    monkeypatch.setattr(
        "grplot.features.sep.tick_sep.check_tick_sep.tick_sep_type",
        lambda **kwargs: calls.append(kwargs),
    )
    ax = object()
    assert (
        check_tick_sep(
            df={},
            ax=ax,
            sep=",",
            xsep=None,
            ysep=None,
            xaxislabel=None,
            yaxislabel=None,
            axes="[1,1]",
        )
        is ax
    )
    assert calls == []


@pytest.fixture
def legend_ax():
    fig, ax = plt.subplots()
    yield fig, ax
    plt.close(fig)


@pytest.mark.unit
def test_dedupe_legend_returns_without_legend_or_duplicates(legend_ax):
    fig, ax = legend_ax
    assert dedupe_legend(ax) is ax
    ax.plot([0, 1], [0, 1], label="A")
    ax.plot([0, 1], [1, 0], label="B")
    original = ax.legend()
    assert dedupe_legend(ax) is ax
    assert ax.get_legend() is original
    assert [t.get_text() for t in ax.get_legend().get_texts()] == ["A", "B"]


@pytest.mark.unit
def test_dedupe_legend_keeps_last_handle_and_applies_style(legend_ax):
    fig, ax = legend_ax
    h1 = ax.plot([0], [0], label="A", color="red")[0]
    h2 = ax.plot([0], [1], label="B", color="green")[0]
    h3 = ax.plot([1], [0], label="A", color="blue")[0]
    h4 = ax.plot([1], [1], label="B", color="orange")[0]
    ax.legend([h1, h2, h3, h4], ["A", "B", "A", "B"])
    assert dedupe_legend(ax, fontsize=9, loc="upper right", fontcolor="red") is ax
    legend = ax.get_legend()
    assert [t.get_text() for t in legend.get_texts()] == ["A", "B"]
    assert [t.get_color() for t in legend.get_texts()] == ["red", "red"]
    assert [handle.get_color() for handle in legend.legend_handles] == ["blue", "orange"]


@pytest.mark.unit
def test_dedupe_legend_empty_handles(legend_ax):
    _, ax = legend_ax
    ax.legend([], [])
    assert dedupe_legend(ax) is ax
    assert ax.get_legend() is not None


@pytest.mark.unit
def test_check_legend_creates_and_skips_legends(legend_ax):
    fig, ax = legend_ax
    ax.plot([0, 1], [0, 1], label="A")
    assert check_legend("scatterplot", ax, 8, None, None, None, [], []) is ax
    legend = ax.get_legend()
    assert legend is not None
    assert [t.get_text() for t in legend.get_texts()] == ["A"]
    assert legend.get_texts()[0].get_fontsize() == 8

    fig2, ax2 = plt.subplots()
    try:
        ax2.plot([0, 1], [0, 1], label="A")
        check_legend("scatterplot", ax2, 9, "upper left", "hue", None, [], [])
        legend2 = ax2.get_legend()
        assert legend2 is not None
        assert legend2.get_texts()[0].get_fontsize() == 9
    finally:
        plt.close(fig2)


@pytest.mark.unit
def test_check_legend_histplot_and_skip_plot_types(legend_ax):
    fig, ax = legend_ax
    line = ax.plot([0, 1], [0, 1], label="A")[0]
    extra = ax.plot([0], [0])[0]
    check_legend("histplot", ax, 8, None, "hue", None, [extra], ["extra"])
    legend = ax.get_legend()
    assert legend is not None
    assert [t.get_text() for t in legend.get_texts()] == ["A", "extra"]
    fig2, ax2 = plt.subplots()
    try:
        line2 = ax2.plot([0, 1], [0, 1], label="A")[0]
        extra2 = ax2.plot([0], [0])[0]
        check_legend("histplot", ax2, 8, "upper right", "hue", None, [extra2], ["extra"])
        assert ax2.get_legend().get_texts()[0].get_fontsize() == 8
    finally:
        plt.close(fig2)
    for plot in ["pieplot", "treemapsplot", "packedbubblesplot"]:
        fig3, ax3 = plt.subplots()
        try:
            ax3.plot([0, 1], [0, 1], label="A")
            check_legend(plot, ax3, 8, None, "hue", None, [], [])
            assert ax3.get_legend() is None
        finally:
            plt.close(fig3)
    fig4, ax4 = plt.subplots()
    try:
        ax4.plot([0, 1], [0, 1], label="A")
        check_legend("pieplot", ax4, 8, None, None, None, [], [])
        assert ax4.get_legend() is None
    finally:
        plt.close(fig4)


@pytest.mark.unit
def test_check_legend_fontcolor_and_no_legend(legend_ax):
    fig, ax = legend_ax
    assert check_legend("scatterplot", ax, 8, None, None, None, [], [], legend_fontcolor="red") is ax
    line = ax.plot([0, 1], [0, 1], label="A")[0]
    check_legend("scatterplot", ax, 8, None, None, None, [], [])
    legend = ax.get_legend()
    legend.set_title("Title")
    line.set_label("_nolegend_")
    check_legend("scatterplot", ax, 8, None, None, None, [], [], legend_fontcolor="blue")
    legend = ax.get_legend()
    assert [t.get_color() for t in legend.get_texts()] == ["blue"]
    assert legend.get_title().get_color() == "blue"
    ax.clear()
    ax.plot([0, 1], [0, 1], label="A")


@pytest.mark.unit
def test_check_legend_rejects_bad_fontsize_loc_and_fontcolor(legend_ax):
    fig, ax = legend_ax
    ax.plot([0, 1], [0, 1], label="A")
    with pytest.raises(Exception, match="Unknown legend fontsize argument!"):
        check_legend("scatterplot", ax, "bad", None, None, None, [], [])
    ax.clear()
    ax.plot([0, 1], [0, 1], label="A")
    with pytest.raises(Exception, match="Unknown legend loc argument!"):
        check_legend("scatterplot", ax, 8, "bad", None, None, [], [])
    ax.clear()
    ax.plot([0, 1], [0, 1], label="A")
    ax.plot([0], [0])
    with pytest.raises(Exception, match="Unknown legend fontsize argument!"):
        check_legend("histplot", ax, "bad", None, "hue", None, [ax.lines[-1]], ["extra"])
    ax.clear()
    ax.plot([0, 1], [0, 1], label="A")
    ax.plot([0], [0])
    with pytest.raises(Exception, match="Unknown legend loc argument!"):
        check_legend("histplot", ax, 8, "bad", "hue", None, [ax.lines[-1]], ["extra"])

    ax.clear()
    line = ax.plot([0, 1], [0, 1], label="A")[0]
    ax.legend([line], ["A"])
    line.set_label("_nolegend_")
    with pytest.raises(Exception, match="Unknown legend fontcolor argument!"):
        check_legend("scatterplot", ax, 8, None, None, None, [], [], legend_fontcolor="bad")

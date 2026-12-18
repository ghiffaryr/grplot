import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pytest

from grplot.features.statdesc.statdesc_multi_def import statdesc_multi_def


@pytest.fixture
def ax():
    fig, axes = plt.subplots()
    yield axes
    plt.close(fig)


def _labels(ax):
    return [line.get_label() for line in ax.get_lines()]


@pytest.mark.unit
@pytest.mark.parametrize("axis", ["x", "y"])
def test_statdesc_multi_general_and_boxplot(ax, axis):
    df = {"value": [1.0, 2.0, 3.0, 4.0, 5.0, 6.0]}
    assert (
        statdesc_multi_def(
            df=df,
            ax=ax,
            axis=axis,
            statdesc="general",
            sep=",",
            add="USD_",
            axislabel="value",
            axes="[1,1]",
        )
        is ax
    )
    labels = _labels(ax)
    for label in ["count", "non zero count", "unique count", "std", "range", "min", "q1", "median", "mean", "q3", "max"]:
        assert any(line.startswith(label + ":") for line in labels)

    ax.clear()
    statdesc_multi_def(
        df=df,
        ax=ax,
        axis=axis,
        statdesc="boxplot",
        sep=",",
        add="USD_",
        axislabel="value",
        axes="[1,1]",
    )
    labels = _labels(ax)
    for label in ["lower whisker", "q1", "95% CI low", "median", "mean", "95% CI hi", "q3", "upper whisker", "min", "max"]:
        assert any(line.startswith(label + ":") for line in labels)


@pytest.mark.unit
def test_statdesc_multi_percentile_tokens(ax):
    df = {"value": [1.0, 2.0, 3.0, 4.0, 5.0, 6.0, 7.0, 8.0, 9.0, 10.0]}
    statdesc_multi_def(
        df=df,
        ax=ax,
        axis="x",
        statdesc="pct1+pct5+pct95+pct99",
        sep=".",
        add="_%",
        axislabel="value",
        axes="[1,1]",
    )
    labels = _labels(ax)
    for label in ["1st pct", "5th pct", "95th pct", "99th pct"]:
        assert any(line.startswith(label + ":") for line in labels)


@pytest.mark.unit
def test_statdesc_multi_list_nan_and_non_numeric_data(ax):
    df = {"value": [1.0, 2.0, np.nan, 4.0]}
    statdesc_multi_def(
        df=df,
        ax=ax,
        axis="x",
        statdesc="count+nonzero+unique",
        sep=",",
        add="",
        axislabel="value",
        axes="[1,1]",
    )
    assert any(line.startswith("count: 3") for line in _labels(ax))

    ax.clear()
    string_df = {"value": [1.0, "nan", 2.0]}
    statdesc_multi_def(
        df=string_df,
        ax=ax,
        axis="x",
        statdesc="count",
        sep=",",
        add="",
        axislabel="value",
        axes="[1,1]",
    )
    assert any(line.startswith("count: 2") for line in _labels(ax))


@pytest.mark.unit
def test_statdesc_multi_unknown_token_and_invalid_inputs(ax):
    df = {"value": [1.0, 2.0]}
    assert (
        statdesc_multi_def(
            df=df,
            ax=ax,
            axis="x",
            statdesc="unknown",
            sep=",",
            add="",
            axislabel="value",
            axes="[1,1]",
        )
        is ax
    )
    assert ax.get_lines() == []
    with pytest.raises(Exception, match="Unknown statdesc argument!"):
        statdesc_multi_def(df=df, ax=ax, axis="x", statdesc=42, sep=",", add="", axislabel="value", axes="[1,1]")
    with pytest.raises(Exception, match="Unsupported dtype"):
        statdesc_multi_def(df={"value": 1}, ax=ax, axis="x", statdesc="count", sep=",", add="", axislabel="value", axes="[1,1]")


@pytest.mark.unit
@pytest.mark.parametrize(
    "token",
    [
        "count",
        "nonzero",
        "unique",
        "std",
        "range",
        "min",
        "pct1",
        "whislo",
        "pct5",
        "q1",
        "cilo",
        "median",
        "mean",
        "cihi",
        "q3",
        "pct95",
        "whishi",
        "pct99",
        "max",
    ],
)
def test_statdesc_multi_wraps_formatter_errors(monkeypatch, ax, token):
    def fail(**kwargs):
        raise ValueError("formatter failed")

    monkeypatch.setattr("grplot.features.statdesc.statdesc_multi_def.statdesc_sep_type", fail)
    df = {"value": list(range(1, 21))}
    with pytest.raises(Exception, match="Label not in the dataframe!"):
        statdesc_multi_def(
            df=df,
            ax=ax,
            axis="x",
            statdesc=token,
            sep=",",
            add="USD_",
            axislabel="value",
            axes="[1,1]",
        )

import numpy as np
import pandas as pd
import pytest

from grplot.features.optimizer.optimizer_analytic import optimizer_analytic
from grplot.features.optimizer.optimizer_data import optimizer_data
from grplot.features.optimizer.optimizer_key import optimizer_key


@pytest.mark.unit
def test_optimizer_key_collects_strings_lists_and_arrays():
    key = optimizer_key(["a", np.str_("b"), ["c", "d"], np.array(["e"]), 1, None])
    assert key.tolist() == ["a", "b", "c", "d", "e"]
    assert optimizer_key("not-a-list").tolist() == []
    assert optimizer_key(42).tolist() == []


@pytest.mark.unit
def test_optimizer_analytic_dict_modes():
    df = {"a": [1, 2], "b": np.array([3, 4])}
    result = optimizer_analytic(df, ["a", "b"], "numpy")
    assert isinstance(result["a"], np.ndarray)
    assert isinstance(result["b"], np.ndarray)
    assert result["a"].tolist() == [1, 2]
    result_saver = optimizer_analytic(df, np.array(["a", "b"]), "saver")
    assert result_saver["a"].tolist() == [1, 2]
    result_pandas = optimizer_analytic(df, ["a", "b"], "pandas")
    assert isinstance(result_pandas, pd.DataFrame)
    assert list(result_pandas.columns) == ["a", "b"]
    result_perf = optimizer_analytic(df, ["a", "b"], "perf")
    assert result_perf["b"].tolist() == [3, 4]


@pytest.mark.unit
def test_optimizer_analytic_dataframe_modes():
    df = pd.DataFrame({"a": [1, 2], "b": [3, 4]})
    result = optimizer_analytic(df, ["a"], "numpy")
    assert result["a"].tolist() == [1, 2]
    result_saver = optimizer_analytic(df, ["b"], "saver")
    assert result_saver["b"].tolist() == [3, 4]
    result_pandas = optimizer_analytic(df, ["a", "b"], "pandas")
    assert isinstance(result_pandas, pd.DataFrame)
    assert list(result_pandas.columns) == ["a", "b"]
    result_perf = optimizer_analytic(df, ["b"], "perf")
    assert result_perf["b"].tolist() == [3, 4]
    assert isinstance(optimizer_analytic(df, ["b"], "pandas"), pd.DataFrame)


@pytest.mark.unit
def test_optimizer_analytic_errors():
    with pytest.raises(Exception, match="Unsupported variables type!"):
        optimizer_analytic({"a": [1]}, "a", "numpy")
    with pytest.raises(Exception, match="Wrong data type of axis!"):
        optimizer_analytic({"a": [1]}, [], "numpy")
    with pytest.raises(Exception, match="Unknown optimizer argument!"):
        optimizer_analytic({"a": [1]}, ["a"], "bad")
    with pytest.raises(Exception, match="Unknown optimizer argument!"):
        optimizer_analytic({"a": np.array([1])}, ["a"], "bad")
    with pytest.raises(Exception, match="Unsupported dictionary sub data structure!"):
        optimizer_analytic({"a": 1}, ["a"], "numpy")
    with pytest.raises(Exception, match="Unknown optimizer argument!"):
        optimizer_analytic(pd.DataFrame({"a": [1]}), ["a"], "bad")
    with pytest.raises(Exception, match="Unsupported data structure!"):
        optimizer_analytic([1, 2], ["a"], "numpy")


@pytest.mark.unit
def test_optimizer_data_none_and_unsupported_plot():
    df = pd.DataFrame({"x": [1, 2], "y": [3, 4]})
    assert optimizer_data(None, df, "x", "y", None, None, None, None, "[1,1]", "numpy") is df
    assert (
        optimizer_data({"[1,1]": None}, df, "x", "y", None, None, None, None, "[1,1]", "numpy")
        is df
    )
    with pytest.raises(Exception, match="Unknown plot argument!"):
        optimizer_data(42, df, "x", "y", None, None, None, None, "[1,1]", "numpy")


@pytest.mark.unit
def test_optimizer_data_dataframe_and_dict_modes():
    df = pd.DataFrame({"x": [1, 2], "y": [3, 4], "hue": ["a", "b"]})
    result = optimizer_data(
        "scatterplot", df, "x", "y", "hue", None, None, None, "[1,1]", "numpy"
    )
    assert result["x"].tolist() == [1, 2]
    assert result["hue"].tolist() == ["a", "b"]
    result_pandas = optimizer_data(
        "scatterplot", df, "x", "y", "hue", None, None, None, "[1,1]", "pandas"
    )
    assert isinstance(result_pandas, pd.DataFrame)
    assert list(result_pandas.columns) == ["hue", "x", "y"]
    assert isinstance(
        optimizer_data("scatterplot", df, "x", "y", None, None, None, None, "[1,1]", "perf"),
        pd.DataFrame,
    )
    result_saver = optimizer_data(
        "scatterplot", df, "x", "y", None, None, None, None, "[1,1]", "saver"
    )
    assert result_saver["y"].tolist() == [3, 4]

    dict_df = {"x": [1, 2], "y": [3, 4], "hue": ["a", "b"]}
    dict_numpy = optimizer_data(
        "scatterplot", dict_df, "x", "y", "hue", None, None, None, "[1,1]", "numpy"
    )
    assert isinstance(dict_numpy["x"], np.ndarray)
    assert isinstance(dict_numpy["hue"], np.ndarray)
    dict_pandas = optimizer_data(
        "scatterplot", dict_df, "x", "y", "hue", None, None, None, "[1,1]", "pandas"
    )
    assert isinstance(dict_pandas, pd.DataFrame)
    assert list(dict_pandas.columns) == ["hue", "x", "y"]

    dict_array_df = {"x": np.array([1, 2]), "y": np.array([3, 4])}
    assert (
        optimizer_data(
            "scatterplot", dict_array_df, "x", "y", None, None, None, None, "[1,1]", "numpy"
        )["x"].tolist()
        == [1, 2]
    )
    assert isinstance(
        optimizer_data(
            "scatterplot", dict_array_df, "x", "y", None, None, None, None, "[1,1]", "pandas"
        ),
        pd.DataFrame,
    )


@pytest.mark.unit
def test_optimizer_data_errors_inside_modes():
    df = pd.DataFrame({"x": [1, 2], "y": [3, 4]})
    with pytest.raises(Exception, match="Unknown optimizer argument!"):
        optimizer_data("scatterplot", df, "x", "y", None, None, None, None, "[1,1]", "bad")
    with pytest.raises(Exception, match="Unknown optimizer argument!"):
        optimizer_data("scatterplot", {"x": [1], "y": [2]}, "x", "y", None, None, None, None, "[1,1]", "bad")
    with pytest.raises(Exception, match="Unknown optimizer argument!"):
        optimizer_data("scatterplot", {"x": np.array([1]), "y": np.array([2])}, "x", "y", None, None, None, None, "[1,1]", "bad")
    with pytest.raises(Exception, match="Unsupported dictionary sub data structure!"):
        optimizer_data("scatterplot", {"x": 1, "y": [2]}, "x", "y", None, None, None, None, "[1,1]", "numpy")
    with pytest.raises(Exception, match="Unsupported data structure!"):
        optimizer_data("scatterplot", [1, 2], "x", "y", None, None, None, None, "[1,1]", "numpy")

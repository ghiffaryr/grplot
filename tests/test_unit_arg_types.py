import pytest

from grplot.utils.arg_ax_type import arg_ax_type
from grplot.utils.arg_axis_ax_type import arg_axis_ax_type
from grplot.utils.arg_plot_ax_type import arg_plot_ax_type


@pytest.mark.unit
@pytest.mark.parametrize(
    "arg, expected",
    [
        ("red", "red"),
        (None, None),
        ({"scatterplot": "red"}, "red"),
        ({"scatterplot": None}, None),
        ({"[1,1]": "green"}, "green"),
        ({"[1,1]": None}, None),
        ({"[1,1]": {"scatterplot": "blue"}}, "blue"),
        ({"[1,1]": {"scatterplot": None}}, None),
        ({"[1,1]": {"red": "scatterplot"}}, "red"),
        ({"[1,1]": {None: "scatterplot"}}, None),
        ({"[1,1]": {"red": ["lineplot", "scatterplot"]}}, "red"),
        ({"[1,1]": {None: ["scatterplot"]}}, None),
        ({"[1,1]": {"red": "lineplot"}}, None),
        ({"[1,1]": {"red": ["lineplot"]}}, None),
        ({"[1,1]": {"red": 42}}, None),
        ({"red": "scatterplot"}, "red"),
        ({None: "scatterplot"}, None),
        ({"red": ["scatterplot", "lineplot"]}, "red"),
        ({None: ["scatterplot"]}, None),
        ({"red": ["lineplot"]}, None),
        ({"red": 42}, None),
        ({"lineplot": "scatterplot"}, "lineplot"),
        ({"other": "lineplot"}, None),
    ],
)
def test_arg_plot_ax_type(arg, expected):
    assert arg_plot_ax_type(arg=arg, plot="scatterplot", axes="[1,1]") == expected


@pytest.mark.unit
@pytest.mark.parametrize(
    "arg, expected",
    [
        ("red", "red"),
        (None, None),
        ({"Sales": "red"}, "red"),
        ({"Sales": None}, None),
        ({"[1,1]": "green"}, "green"),
        ({"[1,1]": None}, None),
        ({"[1,1]": {"Sales": "blue"}}, "blue"),
        ({"[1,1]": {"Sales": None}}, None),
        ({"[1,1]": {"red": "Sales"}}, "red"),
        ({"[1,1]": {None: "Sales"}}, None),
        ({"[1,1]": {"red": ["Profit", "Sales"]}}, "red"),
        ({"[1,1]": {None: ["Sales"]}}, None),
        ({"[1,1]": {"red": "Profit"}}, None),
        ({"[1,1]": {"red": ["Profit"]}}, None),
        ({"[1,1]": {"red": 42}}, None),
        ({"red": "Sales"}, "red"),
        ({None: "Sales"}, None),
        ({"red": ["Sales", "Profit"]}, "red"),
        ({None: ["Sales"]}, None),
        ({"red": ["Profit"]}, None),
        ({"red": 42}, None),
        ({"Profit": "Sales"}, "Profit"),
        ({"other": "Profit"}, None),
    ],
)
def test_arg_axis_ax_type(arg, expected):
    assert arg_axis_ax_type(arg=arg, axislabel="Sales", axes="[1,1]") == expected


@pytest.mark.unit
@pytest.mark.parametrize(
    "arg, expected",
    [
        ("x", "x"),
        (None, None),
        ({"[1,1]": "x"}, "x"),
        ({"[1,1]": None}, None),
        ({"red": "[1,1]"}, "red"),
        ({None: "[1,1]"}, None),
        ({"red": ["[1,1]", "[2,2]"]}, "red"),
        ({None: ["[1,1]"]}, None),
        ({"red": ["[2,2]"]}, None),
        ({"red": 42}, None),
        ({"[2,2]": "x"}, None),
    ],
)
def test_arg_ax_type(arg, expected):
    assert arg_ax_type(arg=arg, axes="[1,1]") == expected

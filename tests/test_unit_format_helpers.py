import matplotlib
import numpy as np
import pandas as pd
import pytest

from grplot.features.add.statdesc_add.statdesc_add_def import statdesc_add_def
from grplot.features.add.statdesc_add.statdesc_add_type import statdesc_add_type
from grplot.features.sep.statdesc_sep.statdesc_sep_data_def import statdesc_sep_data_def
from grplot.features.sep.statdesc_sep.statdesc_sep_def import statdesc_sep_def
from grplot.features.sep.statdesc_sep.statdesc_sep_type import statdesc_sep_type
from grplot.features.sep.text_sep.text_sep_data_def import text_sep_data_def
from grplot.features.sep.text_sep.text_sep_def import text_sep_def
from grplot.features.sep.text_sep.text_sep_type import text_sep_type


@pytest.mark.unit
@pytest.mark.parametrize(
    "num, add, expected",
    [
        (100, "USD(_)", "USD100"),
        (-100, "USD(_)", "(USD100)"),
        (100.5, "(_)USD", "100.5USD"),
        (-100.5, "(_)USD", "(100.5USD)"),
        (100, "a(_)b", "a100b"),
        (-100, "a(_)b", "(a100b)"),
        (100, "USD_", "USD100"),
        (-100, "USD_", "-USD100"),
        (100, "_kg", "100kg"),
        (-100, "_kg", "-100kg"),
        (100, "a_b", "a100b"),
        (-100, "a_b", "-a100b"),
        ("100", "USD_", "USD100"),
    ],
)
def test_statdesc_add_def_formats_numbers(num, add, expected):
    assert statdesc_add_def(num=num, add=add) == expected


@pytest.mark.unit
def test_statdesc_add_def_rejects_unknown_format():
    with pytest.raises(Exception, match="Unknown statdesc add argument!"):
        statdesc_add_def(num=100, add="USD")


@pytest.mark.unit
def test_statdesc_add_type_variants():
    assert statdesc_add_type(num=100, add=None, axislabel="Sales", axes="[1,1]") == 100
    assert statdesc_add_type(num=100, add="USD_", axislabel="Sales", axes="[1,1]") == "USD100"
    assert (
        statdesc_add_type(
            num=100,
            add={"[1,1]": {"Sales": "USD_"}},
            axislabel="Sales",
            axes="[1,1]",
        )
        == "USD100"
    )
    with pytest.raises(Exception, match="Unknown statdesc add argument!"):
        statdesc_add_type(num=100, add=42, axislabel="Sales", axes="[1,1]")


@pytest.mark.unit
@pytest.mark.parametrize(
    "sep, values, expected",
    [
        (",", [0, 0.005, 0.5, 1234.0, 1234.5, 1234567, 1e-7, -1234.5], ["0", "0.005", "0.5", "1,234", "1,234.5", "1.2e6", "1.0e-7", "-1,234.5"]),
        (",c", [0, 0.005, 0.5, 1234.0, 1234.5, 1234567, 1e-7, -1234.5], ["0.00", "0.005", "0.50", "1,234.00", "1,234.50", "1,234,567.00", "1.0e-7", "-1,234.50"]),
        (",L", [0, 0.005, 0.5, 1234.0, 1234.5, 1234567, 1e-7, -1234.5], ["0", "0.005", "0.5", "1,234", "1,234.5", "1.2e6", "1.0e-7", "-1,234.5"]),
        (",cL", [0, 0.005, 0.5, 1234.0, 1234.5, 1234567, 1e-7, -1234.5], ["0.00", "0.005", "0.50", "1,234.00", "1,234.50", "1,234,567.00", "1.0e-7", "-1,234.50"]),
        (".", [0, 0.005, 0.5, 1234.0, 1234.5, 1234567, 1e-7, -1234.5], ["0", "0,005", "0,5", "1.234", "1.234,5", "1,2e6", "1,0e-7", "-1.234,5"]),
        (".c", [0, 0.005, 0.5, 1234.0, 1234.5, 1234567, 1e-7, -1234.5], ["0,00", "0,005", "0,50", "1.234,00", "1.234,50", "1.234.567,00", "1,0e-7", "-1.234,50"]),
        (".L", [0, 0.005, 0.5, 1234.0, 1234.5, 1234567, 1e-7, -1234.5], ["0", "0,005", "0,5", "1.234", "1.234,5", "1,2e6", "1,0e-7", "-1.234,5"]),
        (".cL", [0, 0.005, 0.5, 1234.0, 1234.5, 1234567, 1e-7, -1234.5], ["0,00", "0,005", "0,50", "1.234,00", "1.234,50", "1.234.567,00", "1,0e-7", "-1.234,50"]),
    ],
)
def test_text_sep_def_formats_all_separators(sep, values, expected):
    assert [text_sep_def(value, sep) for value in values] == expected


@pytest.mark.unit
def test_text_sep_def_uses_math_superscript_when_enabled():
    with matplotlib.rc_context({"axes.formatter.use_mathtext": True}):
        assert text_sep_def(1234567, ",") == "1.2×10$⁶$"
        assert text_sep_def(1e-7, ",") == "1.0×10$⁻⁷$"
        assert text_sep_def(1234567, ".") == "1,2×10$⁶$"
        assert text_sep_def(1e-7, ".") == "1,0×10$⁻⁷$"


@pytest.mark.unit
def test_text_sep_def_rejects_unknown_separator():
    with pytest.raises(Exception, match="Unknown sep argument!"):
        text_sep_def(1234.5, ";")


@pytest.mark.unit
@pytest.mark.parametrize(
    "sep, values, expected",
    [
        (",", [0, 0.005, 0.5, 1234.0, 1234.5, -0.123456], ["0", "0.005", "0.5", "1,234", "1,234.5", "-0.123"]),
        (",c", [0, 0.005, 0.5, 1234.0, 1234.5, -0.123456], ["0", "0.005", "0.50", "1,234.00", "1,234.50", "-0.12"]),
        (",L", [0, 0.005, 0.5, 1234.0, 1234.5, -0.123456], ["0", "0.005", "0.5", "1,234", "1,234.5", "-0.123"]),
        (",cL", [0, 0.005, 0.5, 1234.0, 1234.5, -0.123456], ["0", "0.005", "0.50", "1,234.00", "1,234.50", "-0.12"]),
        (".", [0, 0.005, 0.5, 1234.0, 1234.5, -0.123456], ["0", "0,005", "0,5", "1.234", "1.234,5", "-0,123"]),
        (".c", [0, 0.005, 0.5, 1234.0, 1234.5, -0.123456], ["0", "0,005", "0,50", "1.234,00", "1.234,50", "-0,12"]),
        (".L", [0, 0.005, 0.5, 1234.0, 1234.5, -0.123456], ["0", "0,005", "0,5", "1.234", "1.234,5", "-0,123"]),
        (".cL", [0, 0.005, 0.5, 1234.0, 1234.5, -0.123456], ["0", "0,005", "0,50", "1.234,00", "1.234,50", "-0,12"]),
    ],
)
def test_statdesc_sep_def_formats_all_separators(sep, values, expected):
    assert [statdesc_sep_def(value, sep) for value in values] == expected


@pytest.mark.unit
def test_statdesc_sep_def_rejects_unknown_separator():
    with pytest.raises(Exception, match="Unknown sep argument!"):
        statdesc_sep_def(1234.5, ";")


@pytest.mark.unit
def test_statdesc_sep_type_and_data_def_variants():
    assert statdesc_sep_type(1234.5, "mean", sep=None, axislabel="Sales", axes="[1,1]") == 1234.5
    assert statdesc_sep_type(1234.5, "mean", sep={"[1,1]": {"Sales": "."}}, axislabel="Sales", axes="[1,1]") == "1.234,5"
    with pytest.raises(Exception, match="Unknown sep argument!"):
        statdesc_sep_type(1234.5, "mean", sep=42, axislabel="Sales", axes="[1,1]")
    assert statdesc_sep_data_def(1234.5, "count", ",cL") == "1,234.5"
    assert statdesc_sep_data_def(1234.5, "mean", ",cL") == "1,234.50"
    assert statdesc_sep_data_def(0.5, "count", ".cL") == "0,5"
    assert statdesc_sep_data_def(np.int64(1234), "mean", ",") == "1,234"
    with pytest.raises(Exception, match="Unsupported data type!"):
        statdesc_sep_data_def("bad", "mean", ",")


@pytest.mark.unit
def test_text_sep_type_and_data_def_variants():
    df = pd.DataFrame({"Sales": [1.0, 2.0]})
    assert text_sep_type("scatterplot", df, 1234.5, ",", "Sales", "[1,1]") == "1,234.5"
    assert text_sep_type("scatterplot", df, 1234.0, None, "Sales", "[1,1]") == "1234"
    assert text_sep_type("scatterplot", df, 1234.5, None, "Sales", "[1,1]") == "1234.5"
    assert text_sep_type("scatterplot", df, 42, None, "Sales", "[1,1]") == 42
    assert text_sep_type("pieplot", df, 1234.5, {"[1,1]": ".c"}, "Sales", "[1,1]") == "1.234,50"
    with pytest.raises(Exception, match="Unknown sep argument!"):
        text_sep_type("scatterplot", df, 1234.5, 42, "Sales", "[1,1]")
    assert text_sep_data_def({"Sales": [1]}, 1234.5, "Sales", ",") == "1,234.5"
    assert text_sep_data_def({"Sales": [1]}, "abc", "Sales", ",") == "abc"
    assert text_sep_data_def({}, 1234.5, "Probability", ".c") == "1.234,5"
    assert text_sep_data_def({}, 1234.5, "Density", ",cL") == "1,234.5"
    assert text_sep_data_def({}, 1234.5, "Unknown", ",") == 1234.5
    assert text_sep_data_def({}, 1234.5, "Percent", ",") == "1,234.5"

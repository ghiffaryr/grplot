import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import pytest

from grplot.features.saveas.check_saveas import check_saveas
from grplot.features.saveas.saveas_type import saveas_type
from grplot.utils.check_axes import check_axes
from grplot.utils.check_data_structure import check_data_structure
from grplot.utils.check_pandas_index import check_pandas_index
from grplot.utils.first_valid_index import first_valid_index
from grplot.utils.scientific_superscript import scientific_superscript
from grplot.utils.trim_to_3_nonzero_after_decimal import trim_to_3_nonzero_after_decimal


@pytest.mark.unit
def test_check_data_structure_all_types():
    assert check_data_structure({"a": [1, 2]}) == "dictionary-list"
    assert check_data_structure({"a": np.array([1, 2])}) == "dictionary-numpy.array"
    assert check_data_structure(pd.DataFrame({"a": [1, 2]})) == "pandas dataframe"
    with pytest.raises(Exception, match="Unsupported dictionary sub data structure!"):
        check_data_structure({"a": 1})
    with pytest.raises(Exception, match="Unsupported data structure!"):
        check_data_structure([1, 2])


@pytest.mark.unit
def test_check_pandas_index_converts_indices():
    x = pd.Index([1, 2])
    y = pd.Index([3, 4])
    out_x, out_y = check_pandas_index(x, y)
    assert isinstance(out_x, np.ndarray)
    assert isinstance(out_y, np.ndarray)
    assert out_x.tolist() == [1, 2]
    assert out_y.tolist() == [3, 4]
    same_x, same_y = check_pandas_index([1], [2])
    assert same_x == [1] and same_y == [2]


@pytest.mark.unit
def test_first_valid_index_numeric_and_missing_values():
    assert first_valid_index([np.nan, 2, 3]) == 1
    assert first_valid_index(np.array([np.nan, np.nan, 4.0])) == 2
    assert first_valid_index(pd.Series([None, 5.0])) == 1
    assert first_valid_index(np.array(["nan", "value", "other"])) == 1
    with pytest.raises(Exception, match="Unsupported data structure!"):
        first_valid_index(123)


@pytest.mark.unit
def test_trim_to_3_nonzero_after_decimal_examples():
    assert trim_to_3_nonzero_after_decimal(0.000123456) == "0.000123"
    assert trim_to_3_nonzero_after_decimal(0.004560078) == "0.00456"
    assert trim_to_3_nonzero_after_decimal(0.12) == "0.12"
    assert trim_to_3_nonzero_after_decimal(-0.000123456) == "-0.000123"
    assert trim_to_3_nonzero_after_decimal(0.000123456, dec_point=",") == "0,000123"
    assert trim_to_3_nonzero_after_decimal(0) == "0"


@pytest.mark.unit
def test_scientific_superscript_formats_and_exponent_adjustment():
    assert scientific_superscript(1234567) == "1.2×10$⁶$"
    assert scientific_superscript(1e-7, digits=2) == "1.00×10$⁻⁷$"
    assert "×10" in scientific_superscript(0.00123, exp=0)
    assert "×10" in scientific_superscript(1234567, exp=6)


@pytest.mark.unit
def test_check_axes_grid_dimensions():
    assert check_axes(None, None, None, None) == (1, 1)
    assert check_axes(["a", "b"], None, None, None) == (2, 1)
    assert check_axes(None, ["a", "b", "c"], None, None) == (2, 2)
    assert check_axes(["a", "b", "c", "d", "e"], None, None, None) == (2, 3)
    assert check_axes(None, None, 2, 3) == (2, 3)


@pytest.mark.unit
def test_saveas_helpers(tmp_path):
    fig, _ = plt.subplots()
    check_saveas(fig, None)
    output = tmp_path / "saved.png"
    saveas_type(fig, str(output))
    assert output.exists()
    with pytest.raises(Exception, match="Unknown saveas argument!"):
        saveas_type(fig, 42)
    plt.close(fig)

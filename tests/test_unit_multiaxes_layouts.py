import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import pytest

from grplot import plot2d


@pytest.fixture
def layout_data():
    values = np.arange(1.0, 11.0)
    return pd.DataFrame(
        {
            "a": values,
            "b": values + 1,
            "c": values + 2,
            "d": values + 3,
            "e": values + 4,
        }
    )


@pytest.mark.integration
def test_x_list_1d_layout_and_stopper(layout_data):
    axes = plot2d(plot="histplot", df=layout_data, x=["a", "b"], Nx=3, Ny=1)
    assert axes.shape == (3,)
    assert len(axes[0].patches) > 0
    assert len(axes[1].patches) > 0
    assert len(axes[2].patches) == 0


@pytest.mark.integration
def test_x_list_2d_layout_and_stopper(layout_data):
    axes = plot2d(plot="histplot", df=layout_data, x=["a", "b", "c"], Nx=2, Ny=2)
    assert axes.shape == (2, 2)
    assert len(axes[0, 0].patches) > 0
    assert len(axes[0, 1].patches) > 0
    assert len(axes[1, 0].patches) > 0
    assert len(axes[1, 1].patches) == 0


@pytest.mark.integration
def test_y_list_1d_layout_and_stopper(layout_data):
    axes = plot2d(plot="histplot", df=layout_data, y=["a", "b"], Nx=1, Ny=3)
    assert axes.shape == (3,)
    assert len(axes[0].patches) > 0
    assert len(axes[1].patches) > 0
    assert len(axes[2].patches) == 0


@pytest.mark.integration
def test_y_list_2d_layout_and_stopper(layout_data):
    axes = plot2d(plot="histplot", df=layout_data, y=["a", "b", "c"], Nx=2, Ny=2)
    assert axes.shape == (2, 2)
    assert len(axes[0, 0].patches) > 0
    assert len(axes[0, 1].patches) > 0
    assert len(axes[1, 0].patches) > 0
    assert len(axes[1, 1].patches) == 0


@pytest.mark.integration
def test_x_and_y_lists_1d_layout_and_stopper(layout_data):
    axes = plot2d(
        plot="scatterplot",
        df=layout_data,
        x=["a", "b"],
        y=["c", "d"],
        Nx=3,
        Ny=1,
    )
    assert axes.shape == (3,)
    assert len(axes[0].collections) > 0
    assert len(axes[1].collections) > 0
    assert len(axes[2].collections) == 0


@pytest.mark.integration
def test_x_and_y_lists_2d_layout_and_stopper(layout_data):
    axes = plot2d(
        plot="scatterplot",
        df=layout_data,
        x=["a", "b", "c"],
        y=["c", "d", "e"],
        Nx=2,
        Ny=2,
    )
    assert axes.shape == (2, 2)
    assert len(axes[0, 0].collections) > 0
    assert len(axes[0, 1].collections) > 0
    assert len(axes[1, 0].collections) > 0
    assert len(axes[1, 1].collections) == 0


@pytest.mark.integration
def test_plot2d_rejects_unsupported_axis_types(layout_data):
    with pytest.raises(Exception, match="Wrong data type of axis!"):
        plot2d(plot="scatterplot", df=layout_data, x=42, y=42)
    plt.close("all")

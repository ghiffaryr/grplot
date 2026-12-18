import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import importlib

import pytest

from grplot.features.plot import treemaps


theme = importlib.import_module("grplot.theme")


@pytest.fixture(autouse=True)
def restore_bw():
    theme.set_theme("bw")
    yield
    theme.set_theme("bw")


@pytest.mark.unit
def test_pad_rectangle_and_layout_helpers():
    rect = {"x": 0.0, "y": 0.0, "dx": 5.0, "dy": 3.0}
    treemaps.pad_rectangle(rect)
    assert rect == {"x": 1.0, "y": 1.0, "dx": 3.0, "dy": 1.0}
    small = {"x": 0.0, "y": 0.0, "dx": 1.0, "dy": 1.0}
    treemaps.pad_rectangle(small)
    assert small == {"x": 0.0, "y": 0.0, "dx": 1.0, "dy": 1.0}

    sizes = [4.0, 2.0, 1.0]
    row = treemaps.layoutrow(sizes, 0, 0, 10, 5)
    col = treemaps.layoutcol(sizes, 0, 0, 5, 10)
    assert len(row) == 3 and len(col) == 3
    assert treemaps.layout(sizes, 0, 0, 10, 5) == row
    assert treemaps.layout(sizes, 0, 0, 5, 10) == col
    assert treemaps.leftoverrow(sizes, 0, 0, 10, 5)[0] > 0
    assert treemaps.leftovercol(sizes, 0, 0, 5, 10)[1] > 0
    assert treemaps.worst_ratio(sizes, 0, 0, 10, 10) > 0


@pytest.mark.unit
def test_squarify_padded_and_normalize_sizes():
    sizes = [6.0, 6.0, 4.0, 3.0, 2.0, 1.0, 1.0]
    rects = treemaps.squarify(sizes, 0, 0, 100, 100)
    assert len(rects) == len(sizes)
    padded = treemaps.padded_squarify(sizes, 0, 0, 100, 100)
    assert len(padded) == len(sizes)
    assert padded[0]["dx"] < rects[0]["dx"] or padded[0]["dy"] < rects[0]["dy"]
    assert treemaps.squarify([], 0, 0, 100, 100) == []
    assert len(treemaps.squarify([10.0], 0, 0, 100, 50)) == 1
    normalized = treemaps.normalize_sizes(sizes, 10, 10)
    assert sum(normalized) == pytest.approx(100.0)


@pytest.mark.unit
def test_treemap_plot_with_defaults_and_global_axes():
    plt.figure()
    ax = treemaps.plot([5, 3, 2], norm_x=20, norm_y=10)
    assert ax is plt.gca()
    assert len(ax.patches) == 3
    assert not ax.axison
    assert len(ax.texts) == 0
    plt.close("all")


@pytest.mark.unit
def test_treemap_plot_color_cycle_extension_and_kwargs():
    fig, ax = plt.subplots()
    sizes = list(range(1, 13))
    treemaps.plot(
        sizes,
        norm_x=30,
        norm_y=10,
        ax=ax,
        pad=True,
        bar_kwargs={"alpha": 0.7},
        text_kwargs={"fontsize": 7},
        edgecolor="black",
    )
    assert len(ax.patches) == 12
    assert all(patch.get_alpha() == 0.7 for patch in ax.patches)
    assert len({tuple(round(c, 4) for c in patch.get_facecolor()) for patch in ax.patches}) == len(theme.BW_COLORS)
    plt.close(fig)


@pytest.mark.unit
def test_treemap_plot_text_label_and_value_modes():
    fig, ax = plt.subplots()
    treemaps.plot([5, 3, 2], label=["A", "B", "C"], ax=ax)
    assert [text.get_text() for text in ax.texts] == ["A", "B", "C"]
    ax.clear()
    treemaps.plot([5, 3, 2], value=[50, 30, 20], ax=ax)
    assert [text.get_text() for text in ax.texts] == ["50", "30", "20"]
    ax.clear()
    treemaps.plot([5, 3, 2], label=["A", "B", "C"], value=[50, 30, 20], ax=ax)
    assert [text.get_text() for text in ax.texts] == ["A\n50", "B\n30", "C\n20"]
    assert all(text.get_ha() == "center" and text.get_va() == "center" for text in ax.texts)
    plt.close(fig)

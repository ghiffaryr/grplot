from types import SimpleNamespace

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.text import Text
import numpy as np
import pytest

from grplot.features.text.text_def import text_def


class _SharedAxes:
    def __init__(self, siblings):
        self._siblings = siblings

    def get_siblings(self, ax):
        return self._siblings


class _Axes:
    def __init__(self, patches=None, collections=None, lines=None, children=None, texts=None):
        self.patches = patches or []
        self.collections = collections or []
        self._lines = lines or []
        self._children = children if children is not None else []
        self.texts = texts if texts is not None else []
        self.annotations = []
        self.fail_annotate = False

    def annotate(self, text, xy, **kwargs):
        if self.fail_annotate:
            raise RuntimeError("annotation failed")
        self.annotations.append((text, xy, kwargs))
        return object()

    def get_lines(self):
        return self._lines

    def get_children(self):
        return self._children

    def get_shared_y_axes(self):
        return _SharedAxes([self])

    def get_shared_x_axes(self):
        return _SharedAxes([self])


class _Patch:
    def __init__(self, width, height, x=0.0, y=0.0):
        self.bounds = (x, y, width, height)

    def get_bbox(self):
        return SimpleNamespace(bounds=self.bounds)

    def get_height(self):
        return self.bounds[3]

    def get_width(self):
        return self.bounds[2]


class _Collection:
    def __init__(self, offsets):
        self._offsets = offsets

    def get_offsets(self):
        return self._offsets


class _Line:
    def __init__(self, x_arr, y_arr):
        self._x = x_arr
        self._y = y_arr

    def get_data(self):
        return self._x, self._y


class _BadFontText(Text):
    def set_fontsize(self, *args, **kwargs):
        raise RuntimeError("bad fontsize")


def _call(plot, ax, axis="x", text="h", text_fontsize=None, df=None, text_fontcolor=None):
    if df is None:
        df = {"value": [1.0]}
    return text_def(
        plot=plot,
        df=df,
        ax=ax,
        ci=None,
        errorbar=None,
        hue=None,
        multiple=None,
        axis=axis,
        text=text,
        sep=",",
        add="USD_",
        text_fontsize=text_fontsize,
        naxislabel="value",
        axislabel="value",
        axes="[1,1]",
        text_fontcolor=text_fontcolor,
    )


@pytest.mark.unit
def test_text_def_filled_bar_axes_all_modes_and_fontsizes():
    for axis in ("x", "y"):
        for text in ("h", "v", "i", "h+i"):
            patches = (
                [_Patch(2.0, 1.0), _Patch(-2.0, 1.0), _Patch(0.0, 1.0)]
                if axis == "x"
                else [_Patch(1.0, 2.0), _Patch(1.0, -2.0), _Patch(1.0, 0.0)]
            )
            ax = _Axes(patches=patches)
            assert _call("barplot", ax, axis=axis, text=text) is ax
            assert len(ax.annotations) == 2
            assert all("fontsize" not in kwargs for _, _, kwargs in ax.annotations)

            ax = _Axes(patches=patches)
            _call("barplot", ax, axis=axis, text=text, text_fontsize=8)
            assert len(ax.annotations) == 2
            assert all(kwargs["fontsize"] == 8 for _, _, kwargs in ax.annotations)


@pytest.mark.unit
def test_text_def_filled_bar_unknown_text_and_empty_patches():
    ax = _Axes(patches=[_Patch(2.0, 1.0), _Patch(-2.0, 1.0)])
    _call("barplot", ax, text="unknown")
    assert ax.annotations == []

    for patches in ([], None):
        ax = _Axes(patches=patches)
        assert _call("barplot", ax, text="h") is ax
        assert ax.annotations == []


@pytest.mark.unit
def test_text_def_filled_bar_non_numeric_label_and_bad_axis():
    ax = _Axes(patches=[_Patch(2.0, 1.0)])
    _call("barplot", ax, text="h", df={})
    assert ax.annotations == []

    ax = _Axes(patches=[_Patch(2.0, 1.0)])
    with pytest.raises(Exception, match="Unsupported axis!"):
        _call("barplot", ax, axis="z", text="h")


@pytest.mark.unit
@pytest.mark.parametrize("axis", ["x", "y"])
@pytest.mark.parametrize("text", ["h", "v", "i", "h+i"])
def test_text_def_filled_bar_fontsize_errors(axis, text):
    for width, height in ((2.0, 1.0), (-2.0, -1.0)):
        ax = _Axes(patches=[_Patch(width, height)])
        ax.fail_annotate = True
        with pytest.raises(Exception, match="Unknown text fontsize argument!"):
            _call("barplot", ax, axis=axis, text=text, text_fontsize=8)


@pytest.mark.unit
def test_text_def_paretoplot_axis_paths_and_empty_lines():
    lines = [
        _Line([10.0, 20.0], [25.0, 50.0]),
        _Line(np.array([30.0]), np.array([75.0])),
        _Line([], []),
        _Line([40.0], []),
    ]
    for axis in ("x", "y"):
        for fontsize in (None, 8):
            ax = _Axes(lines=lines)
            _call("paretoplot", ax, axis=axis, text="h", text_fontsize=fontsize)
            assert len(ax.annotations) >= 3
            if fontsize is not None:
                assert any(item[2].get("fontsize") == 8 for item in ax.annotations)


@pytest.mark.unit
def test_text_def_paretoplot_errors():
    for axis in ("x", "y"):
        ax = _Axes(lines=[_Line([10.0], [20.0])])
        ax.fail_annotate = True
        with pytest.raises(Exception, match="Unknown text fontsize argument!"):
            _call("paretoplot", ax, axis=axis, text="h", text_fontsize=8)
    ax = _Axes(lines=[_Line([10.0], [20.0])])
    with pytest.raises(Exception, match="Unsupported axis!"):
        _call("paretoplot", ax, axis="z", text="h")


@pytest.mark.unit
def test_text_def_scatter_and_resid_paths():
    offsets = [(1.0, 2.0), (2.0, -1.0), (3.0, 0.0)]
    for plot in ("scatterplot", "residplot"):
        for axis in ("x", "y"):
            for fontsize in (None, 8):
                ax = _Axes(collections=[_Collection(offsets)])
                _call(plot, ax, axis=axis, text=True, text_fontsize=fontsize)
                assert len(ax.annotations) == 2
                if fontsize is not None:
                    assert all(item[2]["fontsize"] == 8 for item in ax.annotations)
    ax = _Axes(collections=[_Collection([])])
    _call("scatterplot", ax, text=True)
    assert ax.annotations == []


@pytest.mark.unit
def test_text_def_scatter_errors():
    for axis in ("x", "y"):
        for offset in ((1.0, 2.0), (1.0, -2.0)):
            ax = _Axes(collections=[_Collection([offset])])
            ax.fail_annotate = True
            with pytest.raises(Exception, match="Unknown text fontsize argument!"):
                _call("scatterplot", ax, axis=axis, text=True, text_fontsize=8)
    ax = _Axes(collections=[_Collection([(1.0, 2.0)])])
    with pytest.raises(Exception, match="Unsupported axis!"):
        _call("scatterplot", ax, axis="z", text=True)


@pytest.mark.unit
def test_text_def_line_and_ecdf_paths():
    lines = [
        _Line([-np.inf, 1.0, -1.0, 2.0], [1.0, -1.0, 0.0, -np.inf]),
        _Line(np.array([1.0, 2.0]), np.array([3.0, 4.0])),
        _Line([], []),
        _Line([1.0], []),
    ]
    for plot in ("lineplot", "ecdfplot"):
        for axis in ("x", "y"):
            for fontsize in (None, 8):
                ax = _Axes(lines=lines)
                _call(plot, ax, axis=axis, text=True, text_fontsize=fontsize)
                assert len(ax.annotations) >= 3
                if fontsize is not None:
                    assert all(item[2]["fontsize"] == 8 for item in ax.annotations)


@pytest.mark.unit
def test_text_def_line_errors_and_unsupported_axis():
    for axis in ("x", "y"):
        for offset in ((1.0, 2.0), (1.0, -2.0)):
            ax = _Axes(lines=[_Line([offset[0]], [offset[1]])])
            ax.fail_annotate = True
            with pytest.raises(Exception, match="Unknown text fontsize argument!"):
                _call("lineplot", ax, axis=axis, text=True, text_fontsize=8)
    ax = _Axes(lines=[_Line([1.0], [2.0])])
    with pytest.raises(Exception, match="Unsupported axis!"):
        _call("lineplot", ax, axis="z", text=True)


@pytest.mark.unit
def test_text_def_pie_and_treemap_children():
    pie_children = [Text(text="25.0%"), Text(text="Label"), Text(text="50%"), object()]
    ax = _Axes(children=pie_children)
    _call("pieplot", ax, text=True, text_fontsize=None)
    assert [child.get_text() for child in pie_children if isinstance(child, Text)] == [
        "25%",
        "Label",
        "50%",
    ]

    pie_children = [Text(text="25.0%"), Text(text="Label")]
    ax = _Axes(children=pie_children)
    _call("pieplot", ax, text=True, text_fontsize=8)
    assert all(child.get_fontsize() == 8 for child in pie_children)

    tree_children = [
        Text(text="A\n1500"),
        Text(text="1500"),
        Text(text="Header"),
        object(),
    ]
    ax = _Axes(children=tree_children)
    _call("treemapsplot", ax, text=True, text_fontsize=8, df={"value": [1.0]})
    assert "1,500" in tree_children[0].get_text()
    assert "1,500" in tree_children[1].get_text()
    assert tree_children[2].get_text() == "Header"
    assert all(child.get_fontsize() == 8 for child in tree_children if isinstance(child, Text))

    packed_children = [Text(text="1.0\n2500")]
    ax = _Axes(children=packed_children)
    _call("packedbubblesplot", ax, text=True, df={"value": [1.0]})
    assert "2,500" in packed_children[0].get_text()


@pytest.mark.unit
def test_text_def_pie_treemap_fontsize_errors():
    ax = _Axes(children=[_BadFontText(text="50%")])
    with pytest.raises(Exception, match="Unknown text fontsize argument!"):
        _call("pieplot", ax, text=True, text_fontsize=8)
    ax = _Axes(children=[_BadFontText(text="A\n5")])
    with pytest.raises(Exception, match="Unknown text fontsize argument!"):
        _call("treemapsplot", ax, text=True, text_fontsize=8, df={"value": [1.0]})


@pytest.mark.unit
def test_text_def_fontcolor_success_and_error():
    colors = [Text(text="a"), Text(text="b")]
    ax = _Axes(texts=colors)
    _call("unknown", ax, text=False, text_fontcolor="red")
    assert [text.get_color() for text in colors] == ["red", "red"]

    bad_ax = SimpleNamespace(texts=42)
    with pytest.raises(Exception, match="Unknown text fontcolor argument!"):
        _call("unknown", bad_ax, text=False, text_fontcolor="red")

import importlib

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Patch
import pytest


theme = importlib.import_module("grplot.theme")


@pytest.fixture(autouse=True)
def restore_bw():
    theme.set_theme("bw")
    yield
    plt.close("all")
    theme.set_theme("bw")


@pytest.mark.unit
def test_theme_normalization_aliases_and_custom_rc():
    for name in ("bw", "black-and-white", "black_and_white"):
        theme.set_theme(name)
        assert theme.is_bw()
    for name in ("default", "color", "colour", "original"):
        theme.set_theme(name)
        assert not theme.is_bw()
    with pytest.raises(ValueError, match="Unknown theme"):
        theme.set_theme("not-a-theme")
    custom = {"axes.grid": False, "text.color": "blue"}
    assert theme.set_theme(custom) is custom
    assert theme._ACTIVE_THEME == "custom"
    assert matplotlib.rcParams["axes.grid"] is False
    assert matplotlib.rcParams["text.color"] == "blue"
    assert theme.reset_theme() == "default"


@pytest.mark.unit
def test_theme_pristine_checks_and_default_installer():
    assert theme._is_gray(object()) is False
    with matplotlib.rc_context():
        matplotlib.rcParams.update(matplotlib.rcParamsDefault)
        assert theme._is_pristine() is True
        assert theme.install_default_theme() is True
        assert theme.is_bw()
    with matplotlib.rc_context():
        matplotlib.rcParams["axes.grid"] = not matplotlib.rcParamsDefault["axes.grid"]
        assert theme._is_pristine() is False
    with matplotlib.rc_context():
        matplotlib.rcParams["image.cmap"] = "viridis"
        assert theme._is_pristine() is False
    with matplotlib.rc_context():
        matplotlib.rcParams["axes.prop_cycle"] = matplotlib.cycler(color=["red", "blue"])
        assert theme._is_pristine() is False


@pytest.mark.unit
def test_is_bw_exception_and_empty_color_paths(monkeypatch):
    class BadCycle:
        def by_key(self):
            raise RuntimeError("bad cycle")

    monkeypatch.setattr(theme, "_ACTIVE_THEME", "bw")
    monkeypatch.setattr(theme.mpl, "rcParams", {"axes.prop_cycle": BadCycle()})
    assert theme.is_bw() is False
    monkeypatch.setattr(theme.mpl, "rcParams", {"axes.prop_cycle": type("Empty", (), {"by_key": lambda self: {"color": ()}})()})
    assert theme.is_bw() is False

    class BadColors:
        def __iter__(self):
            raise RuntimeError("bad colors")

    monkeypatch.setattr(theme.mpl, "rcParams", {"axes.prop_cycle": type("Bad", (), {"by_key": lambda self: {"color": BadColors()}})()})
    assert theme.is_bw() is False


@pytest.mark.unit
def test_bw_pointplot_styles_and_patch_errors():
    assert theme.bw_pointplot_styles(None) == (None, None)
    assert theme.bw_pointplot_styles(0) == (None, None)
    assert theme.bw_pointplot_styles(-2) == (None, None)
    markers, linestyles = theme.bw_pointplot_styles(10)
    assert len(markers) == 10 and len(linestyles) == 10

    class FaceError:
        def set_facecolor(self, color):
            raise RuntimeError("face")

        def set_edgecolor(self, color):
            self.edge = color

        def get_linewidth(self):
            return 1.5

        def set_linewidth(self, width):
            self.width = width

    face = FaceError()
    assert theme._bw_patch(face, fill_face=True) is True

    class EdgeError:
        def set_facecolor(self, color):
            self.face = color

        def set_edgecolor(self, color):
            raise RuntimeError("edge")

        def get_linewidth(self):
            return 0.5

        def set_linewidth(self, width):
            self.width = width

        def set_hatch(self, hatch):
            raise RuntimeError("hatch")

    edge = EdgeError()
    assert theme._bw_patch(edge, hatch="///") is True

    class LinewidthFallback:
        def set_facecolor(self, color):
            pass

        def set_edgecolor(self, color):
            pass

        def get_linewidth(self):
            raise RuntimeError("get width")

        def set_linewidth(self, width):
            self.width = width

    fallback = LinewidthFallback()
    assert theme._bw_patch(fallback) is True
    assert fallback.width == 1.0

    class LinewidthFailure:
        def set_facecolor(self, color):
            pass

        def set_edgecolor(self, color):
            pass

        def get_linewidth(self):
            return 1.0

        def set_linewidth(self, width):
            raise RuntimeError("set width")

    assert theme._bw_patch(LinewidthFailure()) is True


@pytest.mark.unit
def test_line_collection_and_halo_error_paths():
    class BadLine:
        def set_color(self, color):
            raise RuntimeError("line")

        def get_color(self):
            raise RuntimeError("get color")

    line = BadLine()
    theme._bw_line(line)
    theme._bw_line_gray(line)

    class EmptyCollection:
        def get_facecolor(self):
            return []

        def set_facecolor(self, colors):
            raise AssertionError("should not set colors")

    theme._bw_collection(EmptyCollection())

    class BadCollection:
        def get_facecolor(self):
            raise RuntimeError("bad collection")

    theme._bw_collection(BadCollection())

    class BadText:
        def get_color(self):
            raise RuntimeError("bad color")

    assert theme._bw_text_halo_color(BadText()) == "white"
    assert theme._has_filled_text(42) is False
    assert theme._has_filled_text("scatterplot") is False
    assert theme._has_filled_text("scatterplot+barplot") is True


@pytest.mark.unit
def test_text_in_filled_patch_edge_cases():
    class PositionError:
        def get_position(self):
            raise RuntimeError("position")

    assert theme._text_in_filled_patch(object(), PositionError()) is False

    class Patch:
        def __init__(self, visible=True, face=(1, 1, 1, 1), contains=False, fail=False):
            self.visible = visible
            self.face = face
            self.contains = contains
            self.fail = fail

        def get_visible(self):
            return self.visible

        def get_facecolor(self):
            if self.fail:
                raise RuntimeError("face")
            return self.face

        def get_data_transform(self):
            class Transform:
                def transform(self, point):
                    return point

            return Transform()

        def contains_point(self, point):
            return self.contains

    class Text:
        def get_position(self):
            return (0.5, 0.5)

    ax = type(
        "Axes",
        (),
        {
            "patches": [
                Patch(visible=False),
                Patch(face=(0, 0, 0, 0)),
                Patch(fail=True),
                Patch(contains=False),
            ]
        },
    )()
    assert theme._text_in_filled_patch(ax, Text()) is False
    ax.patches.append(Patch(contains=True))
    assert theme._text_in_filled_patch(ax, Text()) is True


@pytest.mark.unit
def test_apply_bw_text_effects_branches(monkeypatch):
    class Text:
        def __init__(self, color="black", position="normal"):
            self.color = color
            self.position = position
            self.bbox = None
            self.effects = []
            self.set_bbox_calls = []
            self.set_effects_calls = []

        def get_color(self):
            return self.color

        def get_bbox_patch(self):
            return self.bbox

        def get_path_effects(self):
            return self.effects

        def set_bbox(self, bbox):
            self.bbox = bbox
            self.set_bbox_calls.append(bbox)

        def set_path_effects(self, effects):
            self.effects = effects
            self.set_effects_calls.append(effects)

        def get_fontsize(self):
            if self.position == "font-error":
                raise RuntimeError("fontsize")
            if self.position == "font-bad":
                return object()
            return 10.0

    inside_box = Text(position="bbox")
    inside_box.bbox = object()
    inside = Text(position="inside")
    outside_effect = Text(position="effect")
    outside_effect.effects = [object()]
    outside = Text(position="normal", color="white")
    outside_font_error = Text(position="font-error")
    outside_font_bad = Text(position="font-bad")

    monkeypatch.setattr(theme, "_text_in_filled_patch", lambda ax, text: text in (inside_box, inside))
    ax = type(
        "Axes",
        (),
        {"texts": [inside_box, inside, outside_effect, outside, outside_font_error, outside_font_bad]},
    )()
    result = theme.apply_bw_text_effects(ax, plot="barplot")
    assert result is ax
    assert len(inside_box.set_bbox_calls) == 0
    assert len(inside.set_bbox_calls) == 1
    assert inside.bbox["facecolor"] == "white"
    assert len(outside_effect.set_effects_calls) == 0
    assert len(outside.set_effects_calls) == 1
    assert len(outside_font_error.set_effects_calls) == 1
    assert len(outside_font_bad.set_effects_calls) == 1


@pytest.mark.unit
def test_apply_bw_text_effects_noop_when_not_bw(monkeypatch):
    theme.set_theme("default")
    seen = []
    monkeypatch.setattr(theme, "_bw_text_halo_color", lambda text: seen.append(text) or "white")
    text = type("Text", (), {"get_path_effects": lambda self: []})()
    ax = type("Axes", (), {"texts": [text]})()
    assert theme.apply_bw_text_effects(ax, plot="barplot") is ax
    assert seen == []


@pytest.mark.unit
def test_sync_bw_legend_fallback_and_missing_handles():
    class LegendWithoutHandles:
        legendHandles = []

    class AxesWithoutHandles:
        containers = []

        def get_legend(self):
            return LegendWithoutHandles()

    ax_without_handles = AxesWithoutHandles()
    assert theme.sync_bw_legend(ax_without_handles) is ax_without_handles

    class Container:
        _grplot_hatch = "///"

    class LegendWithHandles:
        def __init__(self):
            self.legend_handles = [Patch(), Patch()]

    class AxesWithHandles:
        containers = [Container()]

        def __init__(self):
            self.legend = LegendWithHandles()

        def get_legend(self):
            return self.legend

    ax = AxesWithHandles()
    assert theme.sync_bw_legend(ax) is ax
    assert ax.legend.legend_handles[0].get_hatch() == "///"
    assert ax.legend.legend_handles[1].get_hatch() == theme.BW_HATCHES[1]

    class AxesNoLegend:
        containers = []

        def get_legend(self):
            return None

    no_legend = AxesNoLegend()
    assert theme.sync_bw_legend(no_legend) is no_legend


@pytest.mark.unit
def test_sync_bw_legend_skips_non_patch_and_empty_containers():
    class Container:
        _grplot_hatch = "///"

    class LegendPatchAndLine:
        def __init__(self):
            self.legend_handles = [object(), Patch()]

    class AxesHandler:
        containers = [Container()]

        def __init__(self):
            self.legend = LegendPatchAndLine()

        def get_legend(self):
            return self.legend

    ax = AxesHandler()
    assert theme.sync_bw_legend(ax) is ax
    assert ax.legend.legend_handles[1].get_hatch() == "///"

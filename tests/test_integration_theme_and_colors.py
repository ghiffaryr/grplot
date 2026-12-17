"""
Integration tests for the black-and-white default theme and font colors.

Exercises theme installation, black-and-white mark defaults, statdesc
adaptation, and the font color parameters through the public plot2d() API.
"""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import pytest

import grplot
from grplot import plot2d


def _rgb(color):
    return matplotlib.colors.to_rgb(color)


def _is_white(color):
    return all(abs(channel - 1.0) < 1e-6 for channel in _rgb(color))


def _is_black(color):
    return all(abs(channel) < 1e-6 for channel in _rgb(color))


def _is_gray(color):
    channels = _rgb(color)
    return max(channels) - min(channels) < 1e-6


@pytest.fixture(autouse=True)
def restore_bw_theme():
    grplot.set_theme('bw')
    yield
    grplot.set_theme('bw')
    plt.close('all')


@pytest.fixture
def dataset():
    np.random.seed(42)
    n = 60
    return pd.DataFrame({
        'x': np.random.randn(n),
        'y': np.random.randn(n),
        'category': np.random.choice(['A', 'B', 'C'], n),
        'group': np.random.choice(['X', 'Y'], n),
        'value': np.random.randint(1, 20, n),
    })


@pytest.mark.integration
class TestBlackAndWhiteTheme:
    def test_default_theme_is_installed(self):
        assert grplot.theme.is_bw()
        assert matplotlib.rcParams['text.color'] == 'black'
        assert matplotlib.rcParams['axes.grid'] is True
        assert matplotlib.rcParams['image.cmap'] == 'Greys'

    def test_filled_marks_are_white_with_black_edges(self, dataset):
        ax = plot2d(plot='barplot', df=dataset, x='category', y='value')
        assert len(ax.patches) > 0
        for patch in ax.patches:
            assert _is_white(patch.get_facecolor())
            assert _is_black(patch.get_edgecolor())

    def test_hue_uses_hatches(self, dataset):
        ax = plot2d(plot='barplot', df=dataset, x='category', y='value', hue='group')
        hatches = [patch.get_hatch() for patch in ax.patches]
        assert any(hatches)
        assert len(set(hatches)) >= 2

    def test_marker_hue_uses_distinct_grayscale_colors(self, dataset):
        ax = plot2d(plot='scatterplot', df=dataset, x='x', y='y', hue='category')
        assert len(ax.collections) > 0
        facecolors = ax.collections[0].get_facecolor()
        assert len(facecolors) > 0
        for color in facecolors:
            assert _is_gray(color)
        grays = {round(float(color[0]), 3) for color in facecolors}
        assert len(grays) == dataset['category'].nunique()

        legend = ax.get_legend()
        assert legend is not None
        legend_grays = {round(float(_rgb(handle.get_color())[0]), 3)
                        for handle in legend.legend_handles}
        assert legend_grays == grays

    def test_line_hue_uses_distinct_grayscale_colors(self, dataset):
        ax = plot2d(plot='lineplot', df=dataset, x='x', y='y', hue='category')
        groups = set(dataset['category'])
        lines = [line for line in ax.lines if line.get_label() in groups]
        assert len(lines) > 0
        grays = set()
        for line in lines:
            assert _is_gray(line.get_color())
            grays.add(round(float(_rgb(line.get_color())[0]), 3))
        assert len(grays) == len(groups)

    def test_explicit_color_is_respected(self, dataset):
        ax = plot2d(plot='barplot', df=dataset, x='category', y='value', color='red')
        assert len(ax.patches) > 0
        assert not _is_white(ax.patches[0].get_facecolor())

    def test_theme_default_opt_out(self, dataset):
        grplot.set_theme('default')
        ax = plot2d(plot='barplot', df=dataset, x='category', y='value')
        assert len(ax.patches) > 0
        assert not _is_white(ax.patches[0].get_facecolor())

    def test_set_theme_and_reset_theme(self):
        grplot.set_theme('bw')
        assert grplot.theme.is_bw()
        grplot.reset_theme()
        assert not grplot.theme.is_bw()
        grplot.set_theme('bw')
        assert grplot.theme.is_bw()


@pytest.mark.integration
class TestStatdescTheme:
    def test_bw_statdesc_uses_grayscale_and_dashes(self, dataset):
        ax = plot2d(plot='barplot', df=dataset, x='category', y='value',
                    ystatdesc='mean+median+min+max+q1+q3')
        lines = {}
        for line in ax.lines:
            label = line.get_label().split(':')[0]
            if label in ('mean', 'median', 'min', 'max', 'q1', 'q3'):
                lines[label] = line

        assert set(lines) == {'mean', 'median', 'min', 'max', 'q1', 'q3'}
        for line in lines.values():
            assert _is_gray(line.get_color())
            assert line.get_linewidth() >= 1.4

        assert lines['mean'].get_linestyle() == '-'
        assert lines['median'].get_linestyle() == '-'
        assert lines['q1'].get_linestyle() == '--'
        assert lines['q3'].get_linestyle() == '--'
        assert lines['min']._unscaled_dash_pattern == (0, (1, 1))
        assert lines['max']._unscaled_dash_pattern == (0, (1, 1))

        assert lines['mean'].get_linewidth() == 1.6
        assert lines['median'].get_linewidth() == 1.6
        assert max(_rgb(lines['mean'].get_color())) == 0.0
        assert max(_rgb(lines['q1'].get_color())) <= 0.10
        assert max(_rgb(lines['min'].get_color())) <= 0.35
        assert max(_rgb(lines['max'].get_color())) <= 0.35

    def test_color_statdesc_keeps_original_colors(self, dataset):
        grplot.set_theme('default')
        ax = plot2d(plot='barplot', df=dataset, x='category', y='value',
                    ystatdesc='mean+min+max')
        lines = {}
        for line in ax.lines:
            label = line.get_label().split(':')[0]
            if label in ('mean', 'min', 'max'):
                lines[label] = line

        assert lines['mean'].get_color() == 'blue'
        assert lines['min'].get_color() == 'red'
        assert lines['max'].get_color() == 'red'
        for line in lines.values():
            assert line.get_linestyle() == ':'


@pytest.mark.integration
class TestFontColors:
    def test_global_fontcolor_applies_to_every_element(self, dataset):
        ax = plot2d(plot='scatterplot', df=dataset, x='x', y='y', hue='category',
                    text=True, title='Title', xlabel='X label', ylabel='Y label',
                    fontcolor='red')

        assert ax.title.get_color() == 'red'
        assert ax.xaxis.label.get_color() == 'red'
        assert ax.yaxis.label.get_color() == 'red'
        assert all(text.get_color() == 'red' for text in ax.get_xticklabels())
        assert all(text.get_color() == 'red' for text in ax.get_yticklabels())
        assert all(text.get_color() == 'red' for text in ax.get_legend().get_texts())
        assert len(ax.texts) > 0
        assert all(text.get_color() == 'red' for text in ax.texts)

    def test_per_element_fontcolor_overrides(self, dataset):
        ax = plot2d(plot='scatterplot', df=dataset, x='x', y='y', hue='category',
                    text=True, title='Title', xlabel='X label', ylabel='Y label',
                    fontcolor='red',
                    tick_fontcolor='blue',
                    label_fontcolor='green',
                    title_fontcolor='orange',
                    legend_fontcolor='purple',
                    text_fontcolor='brown')

        assert ax.title.get_color() == 'orange'
        assert ax.xaxis.label.get_color() == 'green'
        assert ax.yaxis.label.get_color() == 'green'
        assert ax.get_xticklabels()[0].get_color() == 'blue'
        assert ax.get_yticklabels()[0].get_color() == 'blue'
        assert ax.get_legend().get_texts()[0].get_color() == 'purple'
        assert ax.texts[0].get_color() == 'brown'

    def test_per_axes_fontcolor_dictionary(self, dataset):
        ax = plot2d(plot='scatterplot', df=dataset,
                    x=['x', 'y'], y=['y', 'x'],
                    Nx=2, Ny=1,
                    tick_fontcolor={'[1]': 'red', '[2]': 'blue'})

        assert ax[0].get_xticklabels()[0].get_color() == 'red'
        assert ax[1].get_xticklabels()[0].get_color() == 'blue'


def _halo_foregrounds(text):
    foregrounds = []
    for effect in text.get_path_effects():
        gc = getattr(effect, '_gc', None)
        if isinstance(gc, dict) and 'foreground' in gc:
            foregrounds.append(gc['foreground'])
    return foregrounds


@pytest.mark.integration
class TestSmartTextAnnotations:
    @pytest.mark.parametrize("plot", ['treemapsplot', 'packedbubblesplot'])
    def test_bw_patterned_text_gets_box(self, dataset, plot):
        ax = plot2d(plot=plot, df=dataset, x='category', text=True)

        assert len(ax.texts) > 0
        for text in ax.texts:
            bbox = text.get_bbox_patch()
            assert bbox is not None
            assert _is_white(bbox.get_facecolor())
            assert len(text.get_path_effects()) == 0

    def test_bw_patterned_light_text_gets_dark_box(self, dataset):
        ax = plot2d(plot='treemapsplot', df=dataset, x='category', text=True,
                    text_fontcolor='white')

        assert len(ax.texts) > 0
        for text in ax.texts:
            bbox = text.get_bbox_patch()
            assert bbox is not None
            assert _is_black(bbox.get_facecolor())

    def test_bw_pie_text_boxes_only_inside(self, dataset):
        ax = plot2d(plot='pieplot', df=dataset, x='category', text=True)

        inside = [text for text in ax.texts if '%' in text.get_text()]
        outside = [text for text in ax.texts if '%' not in text.get_text()]
        assert len(inside) > 0
        assert len(outside) > 0
        for text in inside:
            assert text.get_bbox_patch() is not None
            assert len(text.get_path_effects()) == 0
        for text in outside:
            assert text.get_bbox_patch() is None
            assert len(text.get_path_effects()) == 1

    @pytest.mark.parametrize("plot,kwargs", [
        ('histplot', {'x': 'value', 'ytext': 'i'}),
        ('barplot', {'x': 'category', 'y': 'value', 'text': 'i'}),
    ])
    def test_bw_filled_text_gets_box(self, dataset, plot, kwargs):
        ax = plot2d(plot=plot, df=dataset, **kwargs)

        assert len(ax.texts) > 0
        for text in ax.texts:
            bbox = text.get_bbox_patch()
            assert bbox is not None
            assert _is_white(bbox.get_facecolor())

    @pytest.mark.parametrize("plot,kwargs", [
        ('histplot', {'x': 'value', 'ytext': 'h'}),
        ('barplot', {'x': 'category', 'y': 'value', 'text': 'h'}),
    ])
    def test_bw_outside_filled_text_gets_halo(self, dataset, plot, kwargs):
        ax = plot2d(plot=plot, df=dataset, **kwargs)

        assert len(ax.texts) > 0
        for text in ax.texts:
            assert text.get_bbox_patch() is None
            assert len(text.get_path_effects()) == 1

    def test_bw_paretoplot_text_styling(self, dataset):
        ax = plot2d(plot='paretoplot', df=dataset, x='category', y='value',
                    ytext='h+i', text_fontcolor='red')

        assert len(ax.texts) > 0
        for text in ax.texts:
            assert text.get_color() == 'red'
            assert text.get_bbox_patch() is not None
            assert len(text.get_path_effects()) == 0

        siblings = [item for item in ax.figure.axes if item is not ax]
        assert len(siblings) == 1
        twin = siblings[0]
        assert len(twin.texts) > 0
        for text in twin.texts:
            assert text.get_color() == 'red'
            assert text.get_bbox_patch() is None
            assert len(text.get_path_effects()) == 1

    def test_bw_scatter_text_gets_halo(self, dataset):
        ax = plot2d(plot='scatterplot', df=dataset, x='x', y='y', text=True)

        assert len(ax.texts) > 0
        for text in ax.texts:
            assert len(text.get_path_effects()) == 1
            assert text.get_bbox_patch() is None

    def test_color_theme_has_no_text_effects(self, dataset):
        grplot.set_theme('default')
        ax = plot2d(plot='pieplot', df=dataset, x='category', text=True)

        assert len(ax.texts) > 0
        for text in ax.texts:
            assert len(text.get_path_effects()) == 0
            assert text.get_bbox_patch() is None


@pytest.mark.integration
class TestOverlayMarks:
    def test_pointplot_overlay_is_grayscale(self, dataset):
        ax = plot2d(plot='stripplot+pointplot', df=dataset,
                    x='value', y='category', hue='group')

        assert len(ax.lines) > 0
        for line in ax.lines:
            assert _is_gray(line.get_color())
        for collection in ax.collections:
            for color in collection.get_facecolor():
                assert _is_gray(color)

    def test_boxplot_faces_are_white(self, dataset):
        ax = plot2d(plot='boxplot', df=dataset, x='category', y='value')

        assert len(ax.patches) > 0
        for patch in ax.patches:
            assert _is_white(patch.get_facecolor())
            assert _is_black(patch.get_edgecolor())

    def test_boxplot_overlay_keeps_marks_visible(self, dataset):
        ax = plot2d(plot='boxplot+swarmplot', df=dataset,
                    x='category', y='value')

        assert len(ax.patches) > 0
        for patch in ax.patches:
            assert _is_white(patch.get_facecolor())
        assert len(ax.collections) > 0
        for collection in ax.collections:
            for color in collection.get_facecolor():
                assert _is_gray(color)

    def test_boxplot_fill_false_stays_unfilled(self, dataset):
        ax = plot2d(plot='boxplot', df=dataset, x='category', y='value',
                    fill=False)

        assert not any(patch.get_facecolor()[3] > 0 for patch in ax.patches)

    @pytest.mark.parametrize("plot", ['treemapsplot', 'packedbubblesplot'])
    def test_label_and_value_share_one_boxed_text(self, dataset, plot):
        ax = plot2d(plot=plot, df=dataset, x='category', text=True)

        assert len(ax.texts) == dataset['category'].nunique()
        for text in ax.texts:
            assert '\n' in text.get_text()
            assert text.get_bbox_patch() is not None


@pytest.mark.integration
class TestPointplotStyles:
    def test_pointplot_hue_uses_distinct_markers_and_linestyles(self, dataset):
        ax = plot2d(plot='pointplot', df=dataset, x='category', y='value',
                    hue='group')

        groups = set(dataset['group'])
        lines = [line for line in ax.lines if line.get_label() in groups]
        markers = {line.get_marker() for line in lines}
        linestyles = {line.get_linestyle() for line in lines}

        assert len(markers) == len(groups)
        assert len(linestyles) == len(groups)

    def test_pointplot_overlay_hue_uses_distinct_markers(self, dataset):
        ax = plot2d(plot='stripplot+pointplot', df=dataset,
                    x='value', y='category', hue='group')

        groups = set(dataset['group'])
        markers = {line.get_marker() for line in ax.lines
                   if line.get_label() in groups}
        point_markers = markers - {'o'}

        assert len(point_markers) == len(groups)


@pytest.mark.integration
class TestLegendHatches:
    @pytest.mark.parametrize("plot,kwargs", [
        ('barplot', {'x': 'category', 'y': 'value', 'hue': 'group'}),
        ('histplot', {'x': 'value', 'hue': 'group', 'multiple': 'stack'}),
    ])
    def test_bw_patch_legend_matches_fill_hatches(self, dataset, plot, kwargs):
        ax = plot2d(plot=plot, df=dataset, **kwargs)

        legend = ax.get_legend()
        assert legend is not None
        hatches = []
        for handle in legend.legend_handles:
            assert _is_white(handle.get_facecolor())
            assert _is_black(handle.get_edgecolor())
            hatch = handle.get_hatch()
            assert hatch
            hatches.append(hatch)
        assert len(set(hatches)) >= 2

    def test_color_theme_legend_keeps_colors(self, dataset):
        grplot.set_theme('default')
        ax = plot2d(plot='barplot', df=dataset, x='category', y='value',
                    hue='group')

        legend = ax.get_legend()
        assert legend is not None
        for handle in legend.legend_handles:
            assert not handle.get_hatch()
            assert not _is_white(handle.get_facecolor())


@pytest.mark.integration
class TestStripPointOverlay:
    def test_pointplot_markers_are_emphasized(self, dataset):
        ax = plot2d(plot='stripplot+pointplot', df=dataset,
                    x='value', y='category', hue='group')

        groups = set(dataset['group'])
        point_lines = [
            line for line in ax.lines
            if line.get_label() in groups and line.get_marker() != 'o'
        ]
        assert len(point_lines) == len(groups)
        for line in point_lines:
            assert _is_white(line.get_markerfacecolor())
            assert _is_black(line.get_markeredgecolor())
            assert line.get_markersize() >= 10
            assert line.get_alpha() >= 0.9

        assert len(ax.collections) > 0
        for collection in ax.collections:
            if collection.get_alpha() is not None:
                assert collection.get_alpha() <= 0.2
            assert max(collection.get_sizes()) <= 20

    @pytest.mark.parametrize("theme", [None, 'default'])
    def test_legend_has_one_entry_per_category(self, dataset, theme):
        if theme is not None:
            grplot.set_theme(theme)
        else:
            pass
        ax = plot2d(plot='stripplot+pointplot', df=dataset,
                    x='value', y='category', hue='group')

        legend = ax.get_legend()
        assert legend is not None
        labels = [text.get_text() for text in legend.get_texts()]
        assert len(labels) == len(set(labels))
        assert len(labels) == dataset['group'].nunique()
        assert len(legend.legend_handles) == len(labels)

        if theme is None:
            for handle in legend.legend_handles:
                assert handle.get_marker() != 'o'
                assert _is_white(handle.get_markerfacecolor())

    def test_standalone_pointplot_unaffected(self, dataset):
        ax = plot2d(plot='pointplot', df=dataset, x='category', y='value',
                    hue='group')

        groups = set(dataset['group'])
        point_lines = [line for line in ax.lines if line.get_label() in groups]
        assert len(point_lines) > 0
        for line in point_lines:
            assert line.get_alpha() == 0.5

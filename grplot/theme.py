"""Plot theme management for grplot.

grplot installs a publication-oriented black-and-white theme by default so that
figures are ready for print without requiring an explicit ``set_theme`` call.
The theme can be changed globally through :func:`set_theme` and restored with
:func:`reset_theme`.
"""
import matplotlib as mpl
import matplotlib.patheffects as pe
from cycler import cycler

import grplot_seaborn as gs


# grayscale color cycle used for data marks in black-and-white mode
BW_COLORS = ['0.0', '0.35', '0.55', '0.7', '0.85']

# hatch patterns used to differentiate hue levels / areas without color
BW_HATCHES = ['///', '\\\\', '...', 'xxx', '+++']

# marker and line styles used to differentiate pointplot hue levels without color
BW_MARKERS = ['s', '^', 'D', 'v', 'P', 'X', '<', '>']
BW_LINESTYLES = ['-', '--', ':', '-.']

# plots whose marks are filled areas
_FILL_PLOTS = {
    'histplot',
    'barplot',
    'countplot',
    'boxplot',
    'violinplot',
    'boxenplot',
    'pieplot',
    'paretoplot',
    'treemapsplot',
    'packedbubblesplot',
}

# filled plots whose adjacent areas need hatches even without an explicit hue
_HATCH_ALWAYS = {'pieplot', 'treemapsplot', 'packedbubblesplot'}

# filled plots whose hatches are ordered per container (hue level)
_CONTAINER_HATCH_PLOTS = {
    'barplot',
    'countplot',
    'histplot',
    'paretoplot',
    'boxplot',
}

# plots whose marks are lines
_LINE_PLOTS = {'lineplot', 'ecdfplot', 'pointplot', 'residplot'}

# plots whose marks are individual points / collections
_MARKER_PLOTS = {'scatterplot', 'swarmplot', 'stripplot'}

# regression plots mix a line and a scatter collection
_REGRESSION_PLOTS = {'regplot'}


# captured before the default theme is installed so set_theme('default') can
# restore whatever the user had set before importing grplot
_ORIG_RC = dict(mpl.rcParams)

# name of the theme currently installed globally; None means unknown
_ACTIVE_THEME = None


def _is_gray(color):
    try:
        red, green, blue = mpl.colors.to_rgb(color)
    except:
        return False
    return max(red, green, blue) - min(red, green, blue) < 1e-9


def _bw_rc():
    rc = {}
    rc.update(dict(gs.axes_style('whitegrid')))
    rc.update(dict(gs.plotting_context('paper')))
    rc.update({
        'figure.facecolor': 'white',
        'savefig.facecolor': 'white',
        'axes.facecolor': 'white',
        'axes.edgecolor': 'black',
        'axes.labelcolor': 'black',
        'axes.titlecolor': 'black',
        'text.color': 'black',
        'xtick.color': 'black',
        'ytick.color': 'black',
        'axes.grid': True,
        'grid.color': '0.85',
        'grid.linestyle': '-',
        'patch.facecolor': 'white',
        'patch.edgecolor': 'black',
        'patch.force_edgecolor': True,
        'lines.color': 'black',
        'scatter.edgecolors': 'black',
        'image.cmap': 'Greys',
        'axes.prop_cycle': cycler(color=BW_COLORS),
    })
    # drop keys that are not present in the running matplotlib version
    return {key: value for key, value in rc.items() if key in mpl.rcParams}


def _normalize_theme(name):
    if isinstance(name, dict):
        return 'custom'
    if name in ('bw', 'black-and-white', 'black_and_white'):
        return 'bw'
    if name in ('default', 'color', 'colour', 'original'):
        return 'default'
    raise ValueError(
        "Unknown theme {!r}. Use 'bw', 'default', a dict of rcParams, or None."
        .format(name)
    )


def _rc_for(name):
    normalized = _normalize_theme(name)
    if normalized == 'bw':
        return _bw_rc()
    if normalized == 'default':
        return dict(_ORIG_RC)
    return dict(name)


def _is_pristine():
    """Return True when the current rcParams still look like matplotlib defaults."""
    try:
        if mpl.rcParams['axes.grid'] != mpl.rcParamsDefault['axes.grid']:
            return False
        if mpl.rcParams['image.cmap'] != mpl.rcParamsDefault['image.cmap']:
            return False
        if list(mpl.rcParams['axes.prop_cycle']) != list(mpl.rcParamsDefault['axes.prop_cycle']):
            return False
    except:
        return False
    return True


def is_bw():
    """Return True when grplot's black-and-white theme is currently active."""
    if _ACTIVE_THEME != 'bw':
        return False
    try:
        colors = mpl.rcParams['axes.prop_cycle'].by_key().get('color', ())
    except:
        return False
    if not colors:
        return False
    try:
        return all(_is_gray(color) for color in colors)
    except:
        return False


def set_theme(name='bw'):
    """Install a theme globally through matplotlib's rcParams.

    Parameters
    ----------
    name : {"bw", "default"} or dict
        ``"bw"`` installs the black-and-white default, ``"default"`` restores
        the rcParams captured before grplot was imported, and a dict applies
        custom rcParams.
    """
    global _ACTIVE_THEME
    rc = _rc_for(name)
    normalized = _normalize_theme(name)
    mpl.rcParams.update(rc)
    _ACTIVE_THEME = normalized
    return name


def reset_theme():
    """Restore the rcParams captured before grplot installed its default theme."""
    return set_theme('default')


def install_default_theme():
    """Install the black-and-white default when rcParams are still pristine."""
    if _is_pristine():
        set_theme('bw')
        return True
    return False


def bw_pointplot_styles(n_levels):
    """Return BW marker and linestyle lists for the given number of hue levels."""
    if n_levels is None or n_levels <= 0:
        return None, None
    markers = [BW_MARKERS[index % len(BW_MARKERS)] for index in range(n_levels)]
    linestyles = [BW_LINESTYLES[index % len(BW_LINESTYLES)] for index in range(n_levels)]
    return markers, linestyles


def _bw_patch(artist, hatch='', fill_face=True):
    changed = False
    if fill_face and hasattr(artist, 'set_facecolor'):
        try:
            artist.set_facecolor('white')
            changed = True
        except:
            pass
    if hasattr(artist, 'set_edgecolor'):
        try:
            artist.set_edgecolor('black')
            changed = True
        except:
            pass
    if hasattr(artist, 'set_linewidth'):
        try:
            artist.set_linewidth(max(artist.get_linewidth(), 1.0))
        except:
            try:
                artist.set_linewidth(1.0)
            except:
                pass
    if hatch and hasattr(artist, 'set_hatch'):
        try:
            artist.set_hatch(hatch)
        except:
            pass
    return changed


def _bw_line(line):
    try:
        line.set_color('black')
    except:
        pass


def _bw_line_gray(line):
    try:
        red, green, blue = mpl.colors.to_rgb(line.get_color())
        gray = 0.299 * red + 0.587 * green + 0.114 * blue
        line.set_color((gray, gray, gray))
    except:
        pass


def _bw_collection(collection):
    try:
        facecolors = collection.get_facecolor()
        grays = []
        for color in facecolors:
            red, green, blue = mpl.colors.to_rgb(color)
            gray = 0.299 * red + 0.587 * green + 0.114 * blue
            alpha = color[3] if len(color) > 3 else 1.0
            grays.append((gray, gray, gray, alpha))
        if grays:
            collection.set_facecolor(grays)
    except:
        pass


def _bw_text_halo_color(text):
    try:
        red, green, blue = mpl.colors.to_rgb(text.get_color())
    except:
        return 'white'
    luminance = 0.299 * red + 0.587 * green + 0.114 * blue
    return 'black' if luminance > 0.5 else 'white'


def _has_filled_text(plot):
    if not isinstance(plot, str):
        return False
    return any(token in _FILL_PLOTS for token in plot.split('+'))


def _text_in_filled_patch(ax, text):
    try:
        point = text.get_position()
    except:
        return False
    for patch in ax.patches:
        try:
            if not patch.get_visible():
                continue
            facecolor = patch.get_facecolor()
            if len(facecolor) == 4 and facecolor[3] == 0:
                continue
            transformed = patch.get_data_transform().transform(point)
            if patch.contains_point(transformed):
                return True
        except:
            pass
    return False


def apply_bw_text_effects(ax, plot=None):
    """Make annotations readable on BW backgrounds.

    Text inside filled marks (which may carry hatch patterns) gets a compact
    contrast-matched background box. Other annotations get a contrasting halo.
    """
    if not is_bw():
        return ax
    filled = _has_filled_text(plot)
    for text in ax.texts:
        contrast = _bw_text_halo_color(text)
        if filled and _text_in_filled_patch(ax, text):
            if text.get_bbox_patch() is not None or text.get_path_effects():
                continue
            text.set_bbox({
                'boxstyle': 'round,pad=0.15',
                'facecolor': contrast,
                'edgecolor': 'none',
                'alpha': 0.9,
            })
            continue
        if text.get_path_effects():
            continue
        try:
            size = text.get_fontsize()
        except:
            size = 10.0
        try:
            linewidth = max(1.5, min(4.0, float(size) * 0.2))
        except:
            linewidth = 2.0
        text.set_path_effects([
            pe.withStroke(linewidth=linewidth, foreground=contrast)
        ])
    return ax


def sync_bw_legend(ax):
    """Match patch legend swatches to the black-and-white hatch fills."""
    if not is_bw():
        return ax
    legend = ax.get_legend()
    if legend is None:
        return ax
    handles = getattr(legend, 'legend_handles', None)
    if handles is None:
        handles = getattr(legend, 'legendHandles', None)
    if not handles:
        return ax
    containers = [
        container for container in (getattr(ax, 'containers', []) or [])
        if hasattr(container, '_grplot_hatch')
    ]
    if not containers:
        return ax
    index = 0
    for handle in handles:
        if not isinstance(handle, mpl.patches.Patch):
            continue
        if index < len(containers):
            hatch = getattr(containers[index], '_grplot_hatch', '')
        else:
            hatch = BW_HATCHES[index % len(BW_HATCHES)]
        _bw_patch(handle, hatch, fill_face=True)
        index += 1
    return ax


def bw_artist_defaults(ax, plot, hue, color, palette, fill=True,
                       containers_before=0, patches_before=0,
                       lines_before=0, collections_before=0):
    """Apply black-and-white mark defaults when no explicit color was given."""
    if not is_bw():
        return ax
    if color is not None or palette is not None:
        return ax

    fill_face = fill is not False

    if plot in _FILL_PLOTS:
        containers = list(getattr(ax, 'containers', []) or [])[containers_before:]
        patches = list(ax.patches)[patches_before:]
        collections = list(ax.collections)[collections_before:]
        lines = list(ax.get_lines())[lines_before:]

        if containers and plot in _CONTAINER_HATCH_PLOTS:
            for index, container in enumerate(containers):
                hatch = ''
                if hue is not None:
                    hatch = BW_HATCHES[index % len(BW_HATCHES)]
                container._grplot_hatch = hatch
                for artist in container:
                    _bw_patch(artist, hatch, fill_face=fill_face)
                for box in getattr(container, 'boxes', None) or []:
                    _bw_patch(box, hatch, fill_face=fill_face)

        for index, patch in enumerate(patches):
            hatch = ''
            if plot in _HATCH_ALWAYS:
                hatch = BW_HATCHES[index % len(BW_HATCHES)]
            elif (hue is not None) and (plot not in _CONTAINER_HATCH_PLOTS):
                hatch = BW_HATCHES[index % len(BW_HATCHES)]
            _bw_patch(patch, hatch, fill_face=fill_face)

        for index, collection in enumerate(collections):
            hatch = ''
            if plot in _HATCH_ALWAYS:
                hatch = BW_HATCHES[index % len(BW_HATCHES)]
            elif (hue is not None) and (plot not in _CONTAINER_HATCH_PLOTS):
                hatch = BW_HATCHES[index % len(BW_HATCHES)]
            _bw_patch(collection, hatch, fill_face=fill_face)

        for line in lines:
            _bw_line(line)
    elif plot in _LINE_PLOTS:
        for line in list(ax.get_lines())[lines_before:]:
            _bw_line_gray(line)
    elif plot in _MARKER_PLOTS:
        for collection in list(ax.collections)[collections_before:]:
            _bw_collection(collection)
    elif plot in _REGRESSION_PLOTS:
        for line in list(ax.get_lines())[lines_before:]:
            _bw_line(line)
        for collection in list(ax.collections)[collections_before:]:
            _bw_collection(collection)

    return ax

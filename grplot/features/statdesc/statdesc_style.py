from grplot.theme import is_bw


# black-and-white statdesc styles; the color gradient is replaced by a
# luminance gradient (dark center -> light extremes) plus distinct dashes so
# statistics remain distinguishable in grayscale and print
_BW_STYLES = {
    'median': ('black', '-', 1.6),
    'mean': ('black', '-', 1.6),
    'q1': ('0.10', '--', 1.4),
    'q3': ('0.10', '--', 1.4),
    '5th pct': ('0.18', '-.', 1.4),
    '95% CI low': ('0.18', '-.', 1.4),
    '95% CI hi': ('0.18', '-.', 1.4),
    '95th pct': ('0.18', '-.', 1.4),
    '1st pct': ('0.27', (0, (7, 2)), 1.4),
    'lower whisker': ('0.27', (0, (7, 2)), 1.4),
    'upper whisker': ('0.27', (0, (7, 2)), 1.4),
    '99th pct': ('0.27', (0, (7, 2)), 1.4),
    'min': ('0.35', (0, (1, 1)), 1.4),
    'max': ('0.35', (0, (1, 1)), 1.4),
}


def statdesc_style(stat_label, color=None):
    if not is_bw():
        return color, ':', 1.0
    return _BW_STYLES.get(stat_label, (color, ':', 1.0))

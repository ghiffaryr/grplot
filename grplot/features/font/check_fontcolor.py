from grplot.utils.arg_ax_type import arg_ax_type


def check_fontcolor(fontcolor, tick_fontcolor, legend_fontcolor, text_fontcolor, label_fontcolor, title_fontcolor, axes):
    tick_fontcolor = arg_ax_type(arg=tick_fontcolor, axes=axes)
    legend_fontcolor = arg_ax_type(arg=legend_fontcolor, axes=axes)
    text_fontcolor = arg_ax_type(arg=text_fontcolor, axes=axes)
    label_fontcolor = arg_ax_type(arg=label_fontcolor, axes=axes)
    title_fontcolor = arg_ax_type(arg=title_fontcolor, axes=axes)
    # check fontcolor
    if tick_fontcolor is None:
        tick_fontcolor = fontcolor
    else:
        pass
    if legend_fontcolor is None:
        legend_fontcolor = fontcolor
    else:
        pass
    if text_fontcolor is None:
        text_fontcolor = fontcolor
    else:
        pass
    if label_fontcolor is None:
        label_fontcolor = fontcolor
    else:
        pass
    if title_fontcolor is None:
        title_fontcolor = fontcolor
    else:
        pass
    return tick_fontcolor, legend_fontcolor, text_fontcolor, label_fontcolor, title_fontcolor

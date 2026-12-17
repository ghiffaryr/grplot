def dedupe_legend(ax, fontsize=None, loc=None, fontcolor=None):
    """Collapse duplicate legend labels, keeping the last handle per label."""
    legend = ax.get_legend()
    if legend is None:
        return ax
    handles = getattr(legend, 'legend_handles', None)
    if handles is None:
        handles = getattr(legend, 'legendHandles', None)
    if not handles:
        return ax
    labels = [text.get_text() for text in legend.get_texts()]
    if len(labels) != len(handles):
        return ax
    keep = {}
    for handle, label in zip(handles, labels):
        keep[label] = handle
    order = []
    for label in labels:
        if label not in order:
            order.append(label)
    if len(order) == len(labels):
        return ax
    new_handles = [keep[label] for label in order]
    kwargs = {}
    if fontsize is not None:
        kwargs['fontsize'] = fontsize
    if loc is not None:
        kwargs['loc'] = loc
    new_legend = ax.legend(new_handles, order, **kwargs)
    if fontcolor is not None:
        for text in new_legend.get_texts():
            text.set_color(fontcolor)
    return ax


def check_legend(plot, ax, legend_fontsize, legend_loc, hue, size, h, l, legend_fontcolor=None):
    # legend font size
    if ax.get_legend_handles_labels() != ([], []):
        # temporary fix for histplot legend, waiting for seaborn to fix it's source code
        if hue is not None or size is not None:
            if plot == 'histplot':
                handles, labels = ax.get_legend_handles_labels()
                if legend_loc is None:
                    try:
                        ax.legend(handles+h, labels+l, fontsize=legend_fontsize)
                    except:
                        raise Exception('Unknown legend fontsize argument!')
                else:
                    try:
                        ax.legend(handles+h, labels+l, loc=legend_loc, fontsize=legend_fontsize)
                    except:
                        raise Exception('Unknown legend loc argument!')
            else:
                if plot in ['pieplot', 'treemapsplot', 'packedbubblesplot']:
                    pass
                else:
                    if legend_loc is None:
                        try:
                            ax.legend(fontsize=legend_fontsize)
                        except:
                            raise Exception('Unknown legend fontsize argument!')
                    else:
                        try:
                            ax.legend(loc=legend_loc, fontsize=legend_fontsize)
                        except:
                            raise Exception('Unknown legend loc argument!')
        else:
            if plot in ['pieplot', 'treemapsplot', 'packedbubblesplot']:
                pass
            else:
                if legend_loc is None:
                    try:
                        ax.legend(fontsize=legend_fontsize)
                    except:
                        raise Exception('Unknown legend fontsize argument!')
                else:
                    try:
                        ax.legend(loc=legend_loc, fontsize=legend_fontsize)
                    except:
                        raise Exception('Unknown legend loc argument!')
    else:
        pass
    # legend font color
    if legend_fontcolor is not None:
        legend = ax.get_legend()
        if legend is not None:
            try:
                for text in legend.get_texts():
                    text.set_color(legend_fontcolor)
                title = legend.get_title()
                if title is not None:
                    title.set_color(legend_fontcolor)
            except:
                raise Exception('Unknown legend fontcolor argument!')
        else:
            pass
    else:
        pass
    return ax
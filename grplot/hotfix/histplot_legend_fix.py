def histplot_legend_fix(plot, ax, hue, size, legend_fontsize, legend_fontcolor=None):
    # temporary fix for histplot legend, waiting for seaborn to fix it's source code
    if hue is not None or size is not None:
        if plot == 'histplot':
            h = ax.legend_.legend_handles
            l = [t.get_text() for t in ax.legend_.texts]
            legend = ax.legend(h, l, fontsize=legend_fontsize)
            if legend_fontcolor is not None:
                for text in legend.get_texts():
                    text.set_color(legend_fontcolor)
                title = legend.get_title()
                if title is not None:
                    title.set_color(legend_fontcolor)
        else:
            h = []
            l = [] 
    else:
        h = []
        l = []
    return h, l

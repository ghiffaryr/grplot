def title_def(ax, title, title_fontsize, title_fontcolor=None):
    if title_fontsize is None and title_fontcolor is None:
        ax.set_title(label=title)
    else:
        try:
            if title_fontsize is None:
                ax.set_title(label=title, color=title_fontcolor)
            elif title_fontcolor is None:
                ax.set_title(label=title, fontsize=title_fontsize)
            else:
                ax.set_title(label=title, fontsize=title_fontsize, color=title_fontcolor)
        except:
            raise Exception('Unknown title fontsize or fontcolor argument!')
    return ax

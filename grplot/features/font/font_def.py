from pandas.api.types import is_numeric_dtype, is_object_dtype, is_categorical_dtype, is_string_dtype
from grplot.utils.first_valid_index import first_valid_index


def _paretoplot_siblings(plot, df, x, y, ax):
    siblings = []
    if plot == 'paretoplot':
        if ((is_object_dtype(df[x]) == True) or (is_string_dtype(df[x]) == True) or (is_object_dtype(type(df[x][first_valid_index(df[x])])) == True) or (is_categorical_dtype(df[x]) == True) or (is_categorical_dtype(type(df[x][first_valid_index(df[x])])) == True)) and ((is_numeric_dtype(df[y]) == True) or (is_numeric_dtype(type(df[y][first_valid_index(df[y])])) == True)):
            try:
                siblings.append(ax.get_shared_x_axes().get_siblings(ax)[0])
            except:
                pass
        elif ((is_numeric_dtype(df[x]) == True) or (is_numeric_dtype(type(df[x][first_valid_index(df[x])])) == True)) and ((is_object_dtype(df[y]) == True) or (is_string_dtype(df[y]) == True) or (is_object_dtype(type(df[y][first_valid_index(df[y])])) == True) or (is_categorical_dtype(df[y]) == True) or (is_categorical_dtype(type(df[y][first_valid_index(df[y])])) == True)):
            try:
                siblings.append(ax.get_shared_y_axes().get_siblings(ax)[0])
            except:
                pass
        else:
            raise Exception('Either x or y must be numerical or object data type!')
    return siblings


def font_def(plot, df, x, y, ax, tick_fontsize, label_fontsize, tick_fontcolor=None, label_fontcolor=None):
    # axis tick font size
    if tick_fontsize is not None:
        try:
            ax.tick_params(axis='both', labelsize=tick_fontsize)
        except:
            raise Exception('Unknown tick fontsize argument!')
        if plot == 'paretoplot':
            if ((is_object_dtype(df[x]) == True) or (is_string_dtype(df[x]) == True) or (is_object_dtype(type(df[x][first_valid_index(df[x])])) == True) or (is_categorical_dtype(df[x]) == True) or (is_categorical_dtype(type(df[x][first_valid_index(df[x])])) == True)) and ((is_numeric_dtype(df[y]) == True) or (is_numeric_dtype(type(df[y][first_valid_index(df[y])])) == True)):
                try:
                    ax.get_shared_x_axes().get_siblings(ax)[0].tick_params(axis='both', labelsize=tick_fontsize)
                except:
                    raise Exception('Unknown tick fontsize argument!')
            elif ((is_numeric_dtype(df[x]) == True) or (is_numeric_dtype(type(df[x][first_valid_index(df[x])])) == True)) and ((is_object_dtype(df[y]) == True) or (is_string_dtype(df[y]) == True) or (is_object_dtype(type(df[y][first_valid_index(df[y])])) == True) or (is_categorical_dtype(df[y]) == True) or (is_categorical_dtype(type(df[y][first_valid_index(df[y])])) == True)):
                try:
                    ax.get_shared_y_axes().get_siblings(ax)[0].tick_params(axis='both', labelsize=tick_fontsize)
                except:
                    raise Exception('Unknown tick fontsize argument!')
            else:
                raise Exception('Either x or y must be numerical or object data type!')
        else:
            pass
    else:
        pass
    # axis label font size
    if label_fontsize is not None:
        try:
            ax.xaxis.get_label().set_fontsize(label_fontsize)
            ax.yaxis.get_label().set_fontsize(label_fontsize)
        except:
            raise Exception('Unknown label fontsize argument!')
        if plot == 'paretoplot':
            if ((is_object_dtype(df[x]) == True) or (is_string_dtype(df[x]) == True) or (is_object_dtype(type(df[x][first_valid_index(df[x])])) == True) or (is_categorical_dtype(df[x]) == True) or (is_categorical_dtype(type(df[x][first_valid_index(df[x])])) == True)) and ((is_numeric_dtype(df[y]) == True) or (is_numeric_dtype(type(df[y][first_valid_index(df[y])])) == True)):
                try:
                    ax.get_shared_x_axes().get_siblings(ax)[0].yaxis.get_label().set_fontsize(label_fontsize)
                except:
                    raise Exception('Unknown label fontsize argument!')
            elif ((is_numeric_dtype(df[x]) == True) or (is_numeric_dtype(type(df[x][first_valid_index(df[x])])) == True)) and ((is_object_dtype(df[y]) == True) or (is_string_dtype(df[y]) == True) or (is_object_dtype(type(df[y][first_valid_index(df[y])])) == True) or (is_categorical_dtype(df[y]) == True) or (is_categorical_dtype(type(df[y][first_valid_index(df[y])])) == True)):
                try:
                    ax.get_shared_y_axes().get_siblings(ax)[0].xaxis.get_label().set_fontsize(label_fontsize)
                except:
                    raise Exception('Unknown label fontsize argument!')
            else:
                raise Exception('Either x or y must be numerical or object data type!')
        else:
            pass
    else:
        pass
    # axis tick font color
    if tick_fontcolor is not None:
        try:
            ax.tick_params(axis='both', labelcolor=tick_fontcolor)
        except:
            raise Exception('Unknown tick fontcolor argument!')
        for sibling in _paretoplot_siblings(plot, df, x, y, ax):
            try:
                sibling.tick_params(axis='both', labelcolor=tick_fontcolor)
            except:
                raise Exception('Unknown tick fontcolor argument!')
    else:
        pass
    # axis label font color
    if label_fontcolor is not None:
        try:
            ax.xaxis.get_label().set_color(label_fontcolor)
            ax.yaxis.get_label().set_color(label_fontcolor)
        except:
            raise Exception('Unknown label fontcolor argument!')
        for sibling in _paretoplot_siblings(plot, df, x, y, ax):
            try:
                sibling.xaxis.get_label().set_color(label_fontcolor)
                sibling.yaxis.get_label().set_color(label_fontcolor)
            except:
                raise Exception('Unknown label fontcolor argument!')
    else:
        pass
    return ax

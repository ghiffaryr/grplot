import numpy
from grplot.features.plot.plot_single_def import plot_single_def
from grplot.theme import is_bw
from grplot.utils.arg_ax_type import arg_ax_type
from grplot.utils.arg_plot_ax_type import arg_plot_ax_type


def plot_multi_def(plot,
                   x,
                   y,
                   ax,
                   axes,
                   hue, 
                   size, 
                   style, 
                   data, 
                   palette, 
                   hue_order, 
                   hue_norm, 
                   sizes, 
                   size_order, 
                   size_norm, 
                   markers, 
                   dashes, 
                   style_order, 
                   legend, 
                   height, 
                   units, 
                   x_bins,
                   estimator, 
                   x_estimator,
                   ci,
                   n_boot,
                   alpha,
                   expand_margins,
                   jitter,
                   x_jitter,
                   y_jitter,
                   weights,
                   color,
                   seed,
                   sort,
                   err_style,
                   err_kws,
                   stat, 
                   bins,
                   binwidth,
                   binrange,
                   discrete,
                   cumulative,
                   common_bins,
                   common_norm,
                   common_grid,
                   multiple,
                   element,
                   fill, 
                   shrink,
                   kde,
                   kde_kws,
                   line_kws,
                   thresh, 
                   pthresh,
                   pmax,
                   cbar,
                   cbar_ax,
                   cbar_kws,
                   gridsize, 
                   cut, 
                   clip, 
                   levels,
                   bw_method,
                   bw_adjust,
                   warn_singular,
                   complementary,
                   order, 
                   orient,
                   edgecolor,
                   linewidth, 
                   saturation,
                   width,
                   dodge, 
                   fliersize,
                   whis,
                   inner,
                   split,
                   k_depth,
                   outlier_prop,
                   trust_alpha,
                   showfliers,
                   linestyles,
                   capsize,
                   x_ci,
                   scatter,
                   fit_reg,
                   logistic,
                   lowess,
                   robust,
                   regplot_logx,
                   x_partial,
                   y_partial,
                   truncate,
                   scatter_kws,
                   marker,
                   dropna, 
                   label,
                   zorder,
                   color2,
                   markersize,
                   alpha2,
                   explode, 
                   colors, 
                   hatch, 
                   autopct, 
                   pctdistance, 
                   shadow, 
                   labeldistance, 
                   startangle, 
                   radius, 
                   counterclock, 
                   wedgeprops, 
                   textprops, 
                   center, 
                   frame, 
                   rotatelabels, 
                   normalize, 
                   norm_x, 
                   norm_y, 
                   treemaps_pad, 
                   bar_kwargs, 
                   text_kwargs, 
                   bubble_spacing, 
                   showmeans, 
                   meanprops, 
                   errorbar, 
                   gap, 
                   log_scale, 
                   native_scale, 
                   formatter, 
                   linecolor, 
                   width_method, 
                   box_kws,  
                   flier_kws, 
                   density_norm, 
                   inner_kws, 
                   text):
    plot_, hue_, size_, style_, palette_, hue_order_, hue_norm_, sizes_, size_order_, size_norm_, markers_, dashes_, style_order_, legend_, height_, units_, x_bins_, estimator_, x_estimator_, ci_, n_boot_, alpha_, expand_margins_, jitter_, x_jitter_, y_jitter_, ax_, weights_, color_, seed_, sort_, err_style_, stat_, bins_, binwidth_, binrange_, discrete_, cumulative_, common_bins_, common_norm_, common_grid_, multiple_, element_, fill_, shrink_, kde_, thresh_, pthresh_, pmax_, cbar_, cbar_ax_, gridsize_, cut_, clip_, levels_, bw_method_, bw_adjust_, warn_singular_, complementary_, order_, orient_, edgecolor_, linewidth_, saturation_, width_, dodge_, fliersize_, whis_, inner_, split_, k_depth_, outlier_prop_, trust_alpha_, showfliers_, linestyles_, capsize_, x_ci_, scatter_, fit_reg_, logistic_, lowess_, robust_, regplot_logx_, x_partial_, y_partial_, truncate_, marker_, dropna_, label_, zorder_, color2_, markersize_, alpha2_, explode_, colors_, hatch_, autopct_, pctdistance_, shadow_, labeldistance_, startangle_, radius_, counterclock_, center_, frame_, rotatelabels_, normalize_, norm_x_, norm_y_, treemaps_pad_, bubble_spacing_, showmeans_, errorbar_, gap_, log_scale_, native_scale_, formatter_, linecolor_, width_method_, density_norm_, text_ = plot, hue, size, style, palette, hue_order, hue_norm, sizes, size_order, size_norm, markers, dashes, style_order, legend, height, units, x_bins, estimator, x_estimator, ci, n_boot, alpha, expand_margins, jitter, x_jitter, y_jitter, ax, weights, color, seed, sort, err_style, stat, bins, binwidth, binrange, discrete, cumulative, common_bins, common_norm, common_grid, multiple, element, fill, shrink, kde, thresh, pthresh, pmax, cbar, cbar_ax, gridsize, cut, clip, levels, bw_method, bw_adjust, warn_singular, complementary, order, orient, edgecolor, linewidth, saturation, width, dodge, fliersize, whis, inner, split, k_depth, outlier_prop, trust_alpha, showfliers, linestyles, capsize, x_ci, scatter, fit_reg, logistic, lowess, robust, regplot_logx, x_partial, y_partial, truncate, marker, dropna, label, zorder, color2, markersize, alpha2, explode, colors, hatch, autopct, pctdistance, shadow, labeldistance, startangle, radius, counterclock, center, frame, rotatelabels, normalize, norm_x, norm_y, treemaps_pad, bubble_spacing, showmeans, errorbar, gap, log_scale, native_scale, formatter, linecolor, width_method, density_norm, text
    # plotting
    for count, plot in enumerate(plot_.split('+')):
        # column name, data, and dictionary based on matplotlib, seaborn, and squarify skipped: x, y, data, err_kws, kde_kws, line_kws, cbar_kws, data2, scatter_kws, wedgeprops, textprops, bar_kwargs, text_kwargs, meanprops, box_kws, line_kws, flier_kws, inner_kws
        hue, size, style, palette, hue_order, hue_norm, sizes, size_order, size_norm, markers, dashes, style_order, legend, height, units, x_bins, estimator, x_estimator, ci, n_boot, alpha, expand_margins, jitter, x_jitter, y_jitter, ax, weights, color, seed, sort, err_style, stat, bins, binwidth, binrange, discrete, cumulative, common_bins, common_norm, common_grid, multiple, element, fill, shrink, kde, thresh, pthresh, pmax, cbar, cbar_ax, gridsize, cut, clip, levels, bw_method, bw_adjust, warn_singular, complementary, order, orient, edgecolor, linewidth, saturation, width, dodge, fliersize, whis, inner, split, k_depth, outlier_prop, trust_alpha, showfliers, linestyles, capsize, x_ci, scatter, fit_reg, logistic, lowess, robust, regplot_logx, x_partial, y_partial, truncate, marker, dropna, label, zorder, color2, markersize, alpha2, explode, colors, hatch, autopct, pctdistance, shadow, labeldistance, startangle, radius, counterclock, center, frame, rotatelabels, normalize, norm_x, norm_y, treemaps_pad, bubble_spacing, showmeans, errorbar, gap, log_scale, native_scale, formatter, linecolor, width_method, density_norm = map(arg_plot_ax_type, (hue_, size_, style_, palette_, hue_order_, hue_norm_, sizes_, size_order_, size_norm_, markers_, dashes_, style_order_, legend_, height_, units_, x_bins_, estimator_, x_estimator_, ci_, n_boot_, alpha_, expand_margins_, jitter_, x_jitter_, y_jitter_, ax_, weights_, color_, seed_, sort_, err_style_, stat_, bins_, binwidth_, binrange_, discrete_, cumulative_, common_bins_, common_norm_, common_grid_, multiple_, element_, fill_, shrink_, kde_, thresh_, pthresh_, pmax_, cbar_, cbar_ax_, gridsize_, cut_, clip_, levels_, bw_method_, bw_adjust_, warn_singular_, complementary_, order_, orient_, edgecolor_, linewidth_, saturation_, width_, dodge_, fliersize_, whis_, inner_, split_, k_depth_, outlier_prop_, trust_alpha_, showfliers_, linestyles_, capsize_, x_ci_, scatter_, fit_reg_, logistic_, lowess_, robust_, regplot_logx_, x_partial_, y_partial_, truncate_, marker_, dropna_, label_, zorder_, color2_, markersize_, alpha2_, explode_, colors_, hatch_, autopct_, pctdistance_, shadow_, labeldistance_, startangle_, radius_, counterclock_, center_, frame_, rotatelabels_, normalize_, norm_x_, norm_y_, treemaps_pad_, bubble_spacing_, showmeans_, errorbar_, gap_, log_scale_, native_scale_, formatter_, linecolor_, width_method_, density_norm_), numpy.hstack([plot]*119), numpy.hstack([axes]*119))
        # text for 'pieplot', 'treemapsplot', 'packedbubblesplot'
        if plot in ['pieplot', 'treemapsplot', 'packedbubblesplot']:
            text = arg_ax_type(arg=text_, axes=axes)
        else:
            text = None
        # automatic order for plot aggregation
        if zorder is None:
            zorder = count + 1
        else:
            pass
        # template value based on seaborn gallery
        if plot_ == 'boxplot+stripplot':
            if plot == 'boxplot':
                if whis is None:
                    whis = [0,100]
                else:
                    pass
                if width is None:
                    width = .6
                else:
                    pass
            else:
                pass
            if plot == 'stripplot':
                if size is None:
                    size = 4
                else:
                    pass
                if color is None and not is_bw():
                    color = '.2'
                else:
                    pass
                if linewidth is None:
                    linewidth = 0
                else:
                    pass
            else:
                pass
        else:
            pass
        if plot_ == 'violinplot+stripplot':
            if plot == 'stripplot':
                if color is None and not is_bw():
                    color = '.2'
                else:
                    pass
            else:
                pass
        else:
            pass
        if plot_ == 'boxplot+swarmplot':
            if plot == 'boxplot':
                if whis is None:
                    whis = [0,100]
                else:
                    pass
                if width is None:
                    width = .6
                else:
                    pass
            else:
                pass
            if plot == 'swarmplot':
                if size is None:
                    size = 4
                else:
                    pass
                if color is None and not is_bw():
                    color = '.2'
                else:
                    pass
                if linewidth is None:
                    linewidth = 0
                else:
                    pass
            else:
                pass
        else:
            pass
        if plot_ == 'violinplot+swarmplot':
            if plot == 'swarmplot':
                if color is None and not is_bw():
                    color = '.2'
                else:
                    pass
            else:
                pass
        else:
            pass
        if plot_ == 'stripplot+pointplot':
            if plot == 'stripplot':
                if hue is not None:
                    if dodge is None:
                        dodge = True
                    else:
                        pass
                else:
                    pass
                if alpha is None:
                    if is_bw():
                        alpha = .15
                    else:
                        alpha = .25
                else:
                    pass
                if size is None:
                    if is_bw():
                        size = 4
                    else:
                        pass
                else:
                    pass
            else:
                pass
            if plot == 'pointplot':
                if hue is not None:
                    if dodge is None:
                        # check data type
                        if type(data[hue]) == list:
                            data_hue = numpy.array(data[hue])
                        elif numpy.issubdtype(type(data[hue]), numpy.ndarray) == True:
                            data_hue = data[hue]
                        else:
                            raise Exception('Unsupported dtype')
                        # drop numpy.nan
                        unique_data_hue = numpy.unique(data_hue)
                        unique_data_hue_not_nan = unique_data_hue[unique_data_hue != 'nan']
                        # set dodge
                        dodge = .8 - .8 / len(unique_data_hue_not_nan)
                    else:
                        pass
                else:
                    pass
                if linestyles is None:
                    linestyles = "none"
                else:
                    pass
                if palette is None and not is_bw():
                    palette = 'dark'
                else:
                    pass
                if markers is None and not is_bw():
                    markers = 'd' 
                else:
                    pass
            else:
                pass
        else:
            pass
        # plot each
        plot_single_def(plot=plot, 
                        data=data, 
                        x=x,
                        y=y, 
                        ax=ax, 
                        hue=hue, 
                        size=size, 
                        style=style,                         
                        palette=palette, 
                        hue_order=hue_order, 
                        hue_norm=hue_norm, 
                        sizes=sizes, 
                        size_order=size_order, 
                        size_norm=size_norm, 
                        markers=markers, 
                        dashes=dashes, 
                        style_order=style_order, 
                        legend=legend, 
                        height=height, 
                        units=units, 
                        x_bins=x_bins,
                        estimator=estimator, 
                        x_estimator=x_estimator,
                        ci=ci,
                        n_boot=n_boot,
                        alpha=alpha,
                        expand_margins=expand_margins,
                        jitter=jitter,
                        x_jitter=x_jitter,
                        y_jitter=y_jitter, 
                        weights=weights,
                        color=color,
                        seed=seed,
                        sort=sort,
                        err_style=err_style,
                        err_kws=err_kws,
                        stat=stat, 
                        bins=bins,
                        binwidth=binwidth,
                        binrange=binrange,
                        discrete=discrete,
                        cumulative=cumulative,
                        common_bins=common_bins,
                        common_norm=common_norm,
                        common_grid=common_grid,
                        multiple=multiple,
                        element=element,
                        fill=fill, 
                        shrink=shrink,
                        kde=kde,
                        kde_kws=kde_kws,
                        line_kws=line_kws,
                        thresh=thresh, 
                        pthresh=pthresh,
                        pmax=pmax,
                        cbar=cbar,
                        cbar_ax=cbar_ax,
                        cbar_kws=cbar_kws,
                        gridsize=gridsize, 
                        cut=cut, 
                        clip=clip, 
                        levels=levels,
                        bw_method=bw_method,
                        bw_adjust=bw_adjust,
                        warn_singular=warn_singular,
                        complementary=complementary,
                        order=order, 
                        orient=orient,
                        edgecolor=edgecolor,
                        linewidth=linewidth, 
                        saturation=saturation,
                        width=width,
                        dodge=dodge, 
                        fliersize=fliersize,
                        whis=whis,
                        inner=inner,
                        split=split,
                        k_depth=k_depth,
                        outlier_prop=outlier_prop,
                        trust_alpha=trust_alpha,
                        showfliers=showfliers,
                        linestyles=linestyles,
                        capsize=capsize,
                        x_ci=x_ci,
                        scatter=scatter,
                        fit_reg=fit_reg,
                        logistic=logistic,
                        lowess=lowess,
                        robust=robust,
                        regplot_logx=regplot_logx,
                        x_partial=x_partial,
                        y_partial=y_partial,
                        truncate=truncate,
                        scatter_kws=scatter_kws,
                        marker=marker,
                        dropna=dropna, 
                        label=label,
                        zorder=zorder,
                        color2=color2,
                        markersize=markersize, 
                        alpha2=alpha2, 
                        explode=explode, 
                        colors=colors, 
                        hatch=hatch,
                        autopct=autopct, 
                        pctdistance=pctdistance, 
                        shadow=shadow, 
                        labeldistance=labeldistance, 
                        startangle=startangle, 
                        radius=radius, 
                        counterclock=counterclock, 
                        wedgeprops=wedgeprops, 
                        textprops=textprops, 
                        center=center, 
                        frame=frame, 
                        rotatelabels=rotatelabels, 
                        normalize=normalize, 
                        norm_x=norm_x, 
                        norm_y=norm_y, 
                        treemaps_pad=treemaps_pad, 
                        bar_kwargs=bar_kwargs, 
                        text_kwargs=text_kwargs, 
                        bubble_spacing=bubble_spacing, 
                        showmeans=showmeans, 
                        meanprops=meanprops, 
                        errorbar=errorbar, 
                        gap=gap, 
                        log_scale=log_scale, 
                        native_scale=native_scale, 
                        formatter=formatter, 
                        linecolor=linecolor, 
                        width_method=width_method, 
                        box_kws=box_kws, 
                        flier_kws=flier_kws, 
                        density_norm=density_norm, 
                        inner_kws=inner_kws, 
                        text=text,
                        plot_group=plot_)
    return ax
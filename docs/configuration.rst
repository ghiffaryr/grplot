Configuration
=============

The following configurations help you optimize grplot for your specific environment.

Image Quality (Dots per Inch)
-----------------------------

By default, `grplot` ensures figures use a high-resolution DPI of 300. This
happens automatically when you import the library, so you normally don't need
any additional configuration. If you override the value yourself, make sure to
set it before creating any plots, for example:

.. code-block:: python

   import matplotlib as mpl
   mpl.rcParams['figure.dpi'] = 150

Unsupported de Python Locale Solution
-------------------------------------

Not all environments support the `de` Python locale, which can break the matplotlib axis formatter for thousand separators. The alternative implementation (directly drawing the string) will always work. To use it, pass the following argument before plotting:

.. code-block:: python

   low = -5  # set lower than the lowest number order in your dataframe
   hi = 18   # set bigger than the biggest number order in your dataframe
   mpl.rcParams['axes.formatter.limits'] = [low, hi]

Localized Seaborn Dependency
----------------------------

As major updates of seaborn are released, grplot ships with ``grplot_seaborn``, a localized version of seaborn that keeps your production software working regardless of upstream seaborn changes.

.. code-block:: python

   import grplot_seaborn as gs

   tips = gs.load_dataset('tips')

The active plot theme is controlled through ``grplot.set_theme`` and
``grplot.reset_theme``.

Black-and-White Theme
---------------------

grplot uses a black-and-white theme by default. If a Matplotlib or Seaborn
theme is configured before importing grplot, those settings are preserved;
call ``grplot.set_theme('bw')`` to apply the black-and-white theme explicitly.

The theme can be changed globally with ``set_theme`` and restored with
``reset_theme``. ``set_theme`` accepts ``'bw'``, ``'default'``, or a dictionary
of Matplotlib rcParams.

.. code-block:: python

   import grplot

   grplot.set_theme('bw')
   grplot.set_theme('default')
   grplot.reset_theme()

Font Colors
-----------

Font colors are configured globally with ``fontcolor`` and overridden per
element with ``tick_fontcolor``, ``label_fontcolor``, ``title_fontcolor``,
``legend_fontcolor``, and ``text_fontcolor``.

.. code-block:: python

   ax = plot2d(
       plot='barplot',
       df=df,
       x='group',
       y='value',
       fontcolor='black',
       title_fontcolor='black',
   )

The same arguments accept per-axes dictionaries for multi-panel figures:

.. code-block:: python

   ax = plot2d(..., tick_fontcolor={'[1]': 'black', '[2]': '0.4'})

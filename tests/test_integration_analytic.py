"""
Integration tests for the analytic helpers under the black-and-white theme.

Covers the cohort retention heatmap's grayscale rendering and adaptive
annotation colors, plus the colorful opt-out.
"""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import pandas as pd
import pytest

import grplot
from grplot.analytic import cohort


@pytest.fixture(autouse=True)
def restore_bw_theme():
    grplot.set_theme('bw')
    yield
    grplot.set_theme('bw')
    plt.close('all')


@pytest.fixture
def cohort_frame():
    return pd.DataFrame({
        'customer_id': [1, 2, 3, 4, 5, 6],
        'signup_date': [
            '2020-01-01', '2020-01-01',
            '2020-02-01', '2020-02-01',
            '2020-03-01', '2020-03-01',
        ],
        'last_active_date': [
            '2020-01-01', '2020-04-01',
            '2020-02-01', '2020-05-01',
            '2020-03-01', '2020-06-01',
        ],
    })


def _annotation_colors(ax):
    return {text.get_color() for text in ax.texts if '%' in text.get_text()}


@pytest.mark.integration
class TestCohortTheme:
    def test_bw_cohort_is_grayscale_with_adaptive_text(self, cohort_frame):
        ax = cohort(df=cohort_frame,
                    customer_id='customer_id',
                    signup_date='signup_date',
                    last_active_date='last_active_date')

        assert ax.collections[0].get_cmap().name.lower() == 'greys'
        assert len(ax.collections[0].get_linewidths()) > 0
        assert max(ax.collections[0].get_linewidths()) > 0

        colors = _annotation_colors(ax)
        assert 'black' in colors
        assert 'white' in colors

    def test_color_cohort_keeps_rdylgn(self, cohort_frame):
        grplot.set_theme('default')
        ax = cohort(df=cohort_frame,
                    customer_id='customer_id',
                    signup_date='signup_date',
                    last_active_date='last_active_date')

        assert ax.collections[0].get_cmap().name == 'RdYlGn'
        assert len(ax.texts) > 0

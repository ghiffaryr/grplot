import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import pytest

import grplot
from grplot.analytic import cohort, rank_order


@pytest.fixture(autouse=True)
def cleanup():
    grplot.set_theme("bw")
    yield
    plt.close("all")
    grplot.set_theme("bw")


@pytest.fixture
def cohort_frame():
    return pd.DataFrame(
        {
            "customer_id": [1, 2, 3, 4, 5, 6],
            "signup_date": [
                "2020-01-01",
                "2020-01-01",
                "2020-02-01",
                "2020-02-01",
                "2020-03-01",
                "2020-03-01",
            ],
            "last_active_date": [
                "2020-01-01",
                "2020-04-01",
                "2020-02-01",
                "2020-05-01",
                "2020-03-01",
                "2020-06-01",
            ],
        }
    )


@pytest.fixture
def rank_data():
    probabilities = np.linspace(0.01, 0.99, 100)
    labels = [0, 1] * 50
    return probabilities, labels


@pytest.mark.unit
def test_rank_order_ndarray_and_display(monkeypatch, rank_data):
    probabilities, labels = rank_data
    calls = []
    monkeypatch.setattr("grplot.analytic.display", lambda frame: calls.append(frame))
    matrix = np.column_stack([1 - probabilities, probabilities])
    result = rank_order(matrix, np.array(labels), class_non_event=1, display_table=False)
    assert isinstance(result, pd.DataFrame)
    assert result.index.name == "Decile"
    assert len(result) == 10
    assert calls == []
    assert set(result.columns) >= {"Non-event Rate", "Cummulative Count Customer", "KS", "Lift"}
    assert result["Cummulative Count Customer"].iloc[-1] == 100


@pytest.mark.unit
def test_rank_order_dataframe_and_display(monkeypatch, rank_data):
    probabilities, labels = rank_data
    calls = []
    monkeypatch.setattr("grplot.analytic.display", lambda frame: calls.append(frame))
    frame = pd.DataFrame({0: 1 - probabilities, 1: probabilities})
    result = rank_order(frame, pd.Series(labels), class_non_event=0, display_table=True)
    assert isinstance(result, pd.DataFrame)
    assert len(calls) == 1
    assert len(result) == 10
    assert result.index.tolist() == list(range(9, -1, -1))


@pytest.mark.unit
@pytest.mark.parametrize("class_non_event", [-1, 2, "1"])
def test_rank_order_rejects_invalid_class_non_event(rank_data, class_non_event):
    probabilities, labels = rank_data
    matrix = np.column_stack([1 - probabilities, probabilities])
    with pytest.raises(Exception, match="class_non_event must be integer"):
        rank_order(matrix, labels, class_non_event=class_non_event)


@pytest.mark.unit
def test_rank_order_rejects_invalid_probability_shapes(rank_data):
    probabilities, labels = rank_data
    with pytest.raises(Exception, match="2 or more dimensional numpy.ndarray"):
        rank_order(np.array(probabilities), labels)
    with pytest.raises(Exception, match="2 or more dimensional pandas.core.frame.DataFrame"):
        rank_order(pd.DataFrame({1: probabilities}), labels)
    with pytest.raises(Exception, match="Wrong data type of predict_proba or true_label!"):
        rank_order(probabilities.tolist(), labels)
    matrix = np.column_stack([1 - probabilities, probabilities])
    with pytest.raises(Exception, match="Wrong data type of predict_proba or true_label!"):
        rank_order(matrix, "not-labels")


@pytest.mark.unit
def test_cohort_display_summary_and_custom_sizes(monkeypatch, tmp_path, cohort_frame):
    displayed = []
    monkeypatch.setattr("grplot.analytic.display", lambda frame: displayed.append(frame))
    ax = cohort(
        df=cohort_frame,
        customer_id="customer_id",
        signup_date="signup_date",
        last_active_date="last_active_date",
        display_summary=True,
    )
    assert len(displayed) == 1
    assert isinstance(displayed[0], pd.DataFrame)
    assert ax.get_title() == "Monthly Retention Rate"

    output = tmp_path / "cohort.png"
    ax = cohort(
        df=cohort_frame,
        customer_id="customer_id",
        signup_date="signup_date",
        last_active_date="last_active_date",
        figsize=[6, 4],
        fontsize=9,
        tick_fontsize=8,
        legend_fontsize=10,
        text_fontsize=11,
        label_fontsize=12,
        title_fontsize=13,
        sep=".c",
        saveas=str(output),
        display_summary=False,
    )
    assert output.exists()
    assert ax.title.get_fontsize() == 13
    assert ax.xaxis.get_label().get_fontsize() == 12
    assert ax.yaxis.get_label().get_fontsize() == 12
    cbar = ax.collections[0].colorbar
    cbar_labels = [label.get_text() for label in cbar.ax.get_yticklabels()]
    assert cbar_labels
    assert all(label.endswith("%") for label in cbar_labels)
    assert any("," in label for label in cbar_labels)


@pytest.mark.unit
def test_cohort_rejects_invalid_ids(cohort_frame):
    with pytest.raises(Exception, match="Wrong data type of customer_id, signup_date, or last_active_date!"):
        cohort(cohort_frame, 1, "signup_date", "last_active_date")
    with pytest.raises(Exception, match="Wrong data type of customer_id, signup_date, or last_active_date!"):
        cohort(cohort_frame, "customer_id", 1, "last_active_date")

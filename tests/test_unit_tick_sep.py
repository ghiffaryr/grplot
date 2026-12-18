import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import ticker
import pytest

from grplot.features.sep.tick_sep import tick_sep_def as tick_sep_module
from grplot.features.sep.tick_sep.tick_sep_def import tick_sep_def


def _apply_tick_sep(monkeypatch, axis, sep, ticks):
    locale_calls = []

    def record_locale(*args):
        locale_calls.append(args)
        return "de_DE"

    monkeypatch.setattr(tick_sep_module.locale, "setlocale", record_locale)
    with matplotlib.rc_context(
        {"axes.formatter.use_locale": False, "axes.formatter.limits": (-5, 6)}
    ):
        fig, ax = plt.subplots()
        try:
            if axis == "x":
                ax.set_xticks(ticks)
            else:
                ax.set_yticks(ticks)
            tick_sep_def(ax, axis, sep)
            if axis == "x":
                labels = [text.get_text() for text in ax.get_xticklabels()]
                formatter = ax.xaxis.get_major_formatter()
            else:
                labels = [text.get_text() for text in ax.get_yticklabels()]
                formatter = ax.yaxis.get_major_formatter()
            return {
                "labels": labels,
                "use_locale": formatter.get_useLocale()
                if isinstance(formatter, ticker.ScalarFormatter)
                else None,
                "locale_calls": locale_calls,
                "locale_flag_after": matplotlib.rcParams[
                    "axes.formatter.use_locale"
                ],
            }
        finally:
            plt.close(fig)


@pytest.mark.unit
@pytest.mark.parametrize("axis", ["x", "y"])
@pytest.mark.parametrize(
    "sep, ticks, expected",
    [
        (",", [0.5, -0.25], ["0.5", "-0.25"]),
        (",", [0.0, 1000.0, 1234.5], ["0", "1,000", "1,234.5"]),
        (",", [1000, 1234], ["1,000", "1,234"]),
        (",c", [0.0, 0.005, 0.01, 0.5, -0.25], ["0.00", "0.005", "0.01", "0.50", "-0.25"]),
        (",c", [1.0, 1234.567, -2.0], ["1.00", "1,234.57", "-2.00"]),
        (",c", [1e7], ["10,000,000.00"]),
        (",L", [0.0, 0.5, 0.005, -0.25], ["0.0", "0.5", "0.005", "-0.25"]),
        (",L", [100.0, 123.45, 999.0], ["100", "123.5", "999"]),
        (",L", [100, 123], ["100", "123"]),
        (",L", [2000.0, 2500.0, 123456.0], ["2K", "2.5K", "123.5K"]),
        (",L", [2000], ["2.0K"]),
        (",L", [2_000_000.0, 2_500_000.0], ["2M", "2.5M"]),
        (",L", [2_000_000], ["2.0M"]),
        (",L", [2e9, 2.5e9], ["2B", "2.5B"]),
        (",L", [2_000_000_000], ["2.0B"]),
        (",L", [2e12, 2.5e12], ["2T", "2.5T"]),
        (",L", [2_000_000_000_000], ["2.0T"]),
        (",L", [2e15, 2.5e15], ["2Q", "2.5Q"]),
        (",L", [2_000_000_000_000_000], ["2.0Q"]),
        (",cL", [0.0, 0.5, 0.005, -0.25], ["0.00", "0.50", "0.005", "-0.25"]),
        (",cL", [100.0, 123.45], ["100.00", "123.45"]),
        (",cL", [2000.0, 2500.0], ["2K", "2.5K"]),
        (",cL", [2e6], ["2M"]),
        (",cL", [2.5e9], ["2.5B"]),
        (",cL", [2e12], ["2T"]),
        (",cL", [2.5e15], ["2.5Q"]),
        (".", [0.0, 0.5, 0.005, -0.25], ["0", "0,5", "0,005", "-0,25"]),
        (".", [100.0, 123.45, 999.0], ["100", "123,5", "999"]),
        (".", [100, 123], ["100", "123"]),
        (".", [2000.0, 2500.0, 123456.0], ["2.000", "2.500", "123.456"]),
        (".", [1234], ["1.234"]),
        (".", [1234.5], ["1.234,5"]),
        (".c", [0.0, 0.5, 0.005, -0.25], ["0,00", "0,50", "0,005", "-0,25"]),
        (".c", [1.0, 1234.567, -2.0], ["1,00", "1.234,57", "-2,00"]),
        (".c", [1e7], ["10.000.000,00"]),
        (".L", [0.0, 0.5, 0.005, -0.25], ["0,0", "0,5", "0,005", "-0,25"]),
        (".L", [100.0, 123.45], ["100", "123,5"]),
        (".L", [100, 123], ["100", "123"]),
        (".L", [2000.0, 2500.0, 123456.0], ["2K", "2,5K", "123,5K"]),
        (".L", [2000], ["2,0K"]),
        (".L", [2e6, 2.5e6], ["2M", "2,5M"]),
        (".L", [2_000_000], ["2,0M"]),
        (".L", [2e9, 2.5e9], ["2B", "2,5B"]),
        (".L", [2_000_000_000], ["2,0B"]),
        (".L", [2e12, 2.5e12], ["2T", "2,5T"]),
        (".L", [2_000_000_000_000], ["2,0T"]),
        (".L", [2e15, 2.5e15], ["2Q", "2,5Q"]),
        (".L", [2_000_000_000_000_000], ["2,0Q"]),
        (".cL", [0.0, 0.5, 0.005, -0.25], ["0,00", "0,50", "0,005", "-0,25"]),
        (".cL", [100.0, 123.45], ["100,00", "123,45"]),
        (".cL", [2000.0, 2500.0], ["2K", "2,5K"]),
        (".cL", [2e6], ["2M"]),
        (".cL", [2.5e9], ["2,5B"]),
        (".cL", [2e12], ["2T"]),
        (".cL", [2.5e15], ["2,5Q"]),
    ],
)
def test_tick_sep_def_formats_ticks_by_axis(monkeypatch, axis, sep, ticks, expected):
    result = _apply_tick_sep(monkeypatch, axis, sep, ticks)
    assert result["labels"] == expected
    assert result["locale_flag_after"] is False


@pytest.mark.unit
@pytest.mark.parametrize("axis", ["x", "y"])
@pytest.mark.parametrize(
    "sep, ticks, expected_use_locale, expected_locale_calls",
    [
        (",", [1e-6], False, 0),
        (",", [1e7], False, 0),
        (",c", [1e-6], False, 0),
        (",L", [1e-6], False, 0),
        (",cL", [1e-6], False, 0),
        (".", [1e-6], True, 1),
        (".", [1e7], True, 1),
        (".c", [1e-6], True, 1),
        (".L", [1e-6], True, 1),
        (".cL", [1e-6], True, 1),
    ],
)
def test_tick_sep_def_scalar_formatter_and_locale_paths(
    monkeypatch, axis, sep, ticks, expected_use_locale, expected_locale_calls
):
    result = _apply_tick_sep(monkeypatch, axis, sep, ticks)
    assert result["use_locale"] is expected_use_locale
    assert len(result["locale_calls"]) == expected_locale_calls
    assert result["locale_flag_after"] is False


@pytest.mark.unit
@pytest.mark.parametrize("axis", ["x", "y"])
def test_tick_sep_def_rejects_unknown_arguments(monkeypatch, axis):
    with pytest.raises(Exception, match="Unknown sep argument!"):
        _apply_tick_sep(monkeypatch, axis, ";", [1.0])
    with pytest.raises(Exception, match="Unsupported axis!"):
        _apply_tick_sep(monkeypatch, "z", ",", [1.0])

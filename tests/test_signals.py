"""Tests for overnight/signals.py, on small hand-made data so every number can be checked by eye."""

import pandas as pd
import pytest

from overnight.signals import daily_change


def make_bars(rows):
    """rows: list of (time_ny, close). Builds a minimal bars table like load_bars() returns."""
    bars = pd.DataFrame(rows, columns=["time_ny", "close"])
    bars["date"] = bars["time_ny"].str[:10]
    bars["clock"] = bars["time_ny"].str[11:]
    return bars


@pytest.fixture
def two_days():
    return make_bars([
        ("2026-01-05 15:45", 101.0),
        ("2026-01-05 16:00", 100.0),   # day 1 closes at 100
        ("2026-01-06 10:00", 105.0),   # intraday bar, must be ignored
        ("2026-01-06 15:45", 99.0),    # day 2 at 15:45: 1% below yesterday's close
        ("2026-01-06 16:00", 98.0),
    ])


def test_one_row_per_day(two_days):
    days = daily_change(two_days)
    assert list(days["date"]) == ["2026-01-05", "2026-01-06"]


def test_first_day_has_no_previous_close(two_days):
    days = daily_change(two_days)
    assert pd.isna(days.loc[0, "change_pct"])
    assert not days.loc[0, "is_down_day"]


def test_change_is_measured_at_1545_against_previous_close(two_days):
    days = daily_change(two_days)
    assert days.loc[1, "prev_close"] == 100.0
    assert days.loc[1, "change_pct"] == pytest.approx(-1.0)
    assert days.loc[1, "is_down_day"]


def test_unchanged_price_is_not_a_down_day():
    bars = make_bars([
        ("2026-01-05 15:45", 100.0),
        ("2026-01-05 16:00", 100.0),
        ("2026-01-06 15:45", 100.0),
        ("2026-01-06 16:00", 100.0),
    ])
    days = daily_change(bars)
    assert not days.loc[1, "is_down_day"]

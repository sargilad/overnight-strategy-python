"""Signals for the overnight dip strategy.

The strategy asks one question every trading day at 15:45 New York time:
"Is QQQ below yesterday's close right now?"  If so, it buys into the close.
"""

import pandas as pd

DECISION_TIME = "15:45"  # the bar that closes at 15:45 New York time
CLOSE_TIME = "16:00"     # the last regular-session bar of the day


def load_bars(path: str) -> pd.DataFrame:
    """Load 15-minute bars from a CSV with a `time_ny` column ("YYYY-MM-DD HH:MM")."""
    bars = pd.read_csv(path)
    bars["date"] = bars["time_ny"].str[:10]
    bars["clock"] = bars["time_ny"].str[11:]
    return bars


def daily_change(bars: pd.DataFrame) -> pd.DataFrame:
    """One row per trading day: the price at 15:45 and its % change from the previous close.

    Same formula as the RaamCode strategy:
        change_pct = (self.trade.close - self.daily.close) / self.daily.close * 100
    """
    at_decision = bars[bars["clock"] == DECISION_TIME][["date", "close"]]
    at_decision = at_decision.rename(columns={"close": "price_1545"})

    day_close = bars[bars["clock"] == CLOSE_TIME][["date", "close"]]
    day_close = day_close.rename(columns={"close": "day_close"})

    days = at_decision.merge(day_close, on="date").sort_values("date").reset_index(drop=True)
    days["prev_close"] = days["day_close"].shift(1)
    days["change_pct"] = (days["price_1545"] - days["prev_close"]) / days["prev_close"] * 100
    days["is_down_day"] = days["change_pct"] < 0
    return days

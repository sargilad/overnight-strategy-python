# overnight-strategy-python

Overnight dip strategy for QQQ and SPY, rebuilt from scratch in Python: data loading, signals, backtesting and pytest tests, compared against the original platform results.

## The strategy

On every trading day that QQQ is below the previous day's close at 15:45 New York time, buy at the close. Sell the next trading day at 15:00. A 4% stop loss protects every trade.

The original version runs on [RaamTrade](https://raamtrade.com), written in RaamCode. Over 2018–2026 it made about +88% on QQQ with roughly 1,000 trades and a 55% win rate (fixed $100,000 per trade, no compounding). This project rebuilds it step by step and checks that the Python results match.

## Roadmap

- [x] Lesson 1: load 15-minute bars and find the down days at 15:45
- [ ] Lesson 2: enter at 15:45, exit next day at 15:00, P&L per trade
- [ ] Lesson 3: stop loss
- [ ] Lesson 4: results (return, win rate, drawdown, yearly P&L) and comparison with RaamTrade
- [ ] Lesson 5: the same strategy with backtesting.py

## Project layout

```
overnight/        strategy code (signals, later the backtest)
lessons/          one script per lesson, with notes in Hebrew
tests/            pytest tests, on small hand-made data
data/             price data (not committed, see data/README.md)
```

## Running

```bash
pip install -r requirements.txt
pytest
python -m lessons.lesson1_down_days
```

## Disclaimer

Educational project. Backtest results are hypothetical and are not investment advice.

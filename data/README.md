# Data

Price data is not committed to this repository, because it comes from a broker's feed.

The lessons expect a CSV of 15-minute QQQ bars at `data/qqq_15min_2026.csv`:

| column | meaning |
|---|---|
| `time_ny` | the time the bar closed, New York time, `YYYY-MM-DD HH:MM` |
| `open`, `high`, `low`, `close` | prices |
| `volume` | shares traded |

Regular session only: 26 bars a day, from 09:45 to 16:00. The file used here was exported from TradeStation's feed through RaamTrade (session `USEquity15Min`).

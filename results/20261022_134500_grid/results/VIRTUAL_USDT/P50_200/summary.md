# EMA Hourly Continuation — VIRTUAL/USDT P50_200

**Symbol:** VIRTUAL/USDT  |  **P_fast:** 50  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 177 |
| net_profit_factor | 1.0082 |
| net_win_rate | 0.5819 |
| gross_profit_factor | 1.3668 |
| gross_win_rate | 0.5819 |
| sharpe_ratio | 0.0994 |
| sortino_ratio | 0.0257 |
| max_drawdown | 0.1446 |
| cagr | 0.0048 |
| net_avg_win | 79.5634 |
| net_avg_loss | -109.8380 |
| avg_hold_time_bars | 28.6780 |
| exposure | 0.4195 |

Decision label: exploratory signal


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

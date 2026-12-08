# EMA Hourly Continuation — COOKIE/USDT P26_89

**Symbol:** COOKIE/USDT  |  **P_fast:** 26  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 397 |
| net_profit_factor | 0.5777 |
| net_win_rate | 0.4559 |
| gross_profit_factor | 0.8674 |
| gross_win_rate | 0.4584 |
| sharpe_ratio | -4.8840 |
| sortino_ratio | -1.8616 |
| max_drawdown | 0.7098 |
| cagr | -0.5856 |
| net_avg_win | 52.9679 |
| net_avg_loss | -76.8287 |
| avg_hold_time_bars | 9.1134 |
| exposure | 0.3015 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

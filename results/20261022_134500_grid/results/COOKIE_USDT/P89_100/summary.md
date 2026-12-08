# EMA Hourly Continuation — COOKIE/USDT P89_100

**Symbol:** COOKIE/USDT  |  **P_fast:** 89  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 342 |
| net_profit_factor | 0.3960 |
| net_win_rate | 0.4444 |
| gross_profit_factor | 0.9631 |
| gross_win_rate | 0.4708 |
| sharpe_ratio | -7.3984 |
| sortino_ratio | -2.6393 |
| max_drawdown | 0.8417 |
| cagr | -0.7354 |
| net_avg_win | 36.1489 |
| net_avg_loss | -73.0311 |
| avg_hold_time_bars | 3.0497 |
| exposure | 0.0869 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

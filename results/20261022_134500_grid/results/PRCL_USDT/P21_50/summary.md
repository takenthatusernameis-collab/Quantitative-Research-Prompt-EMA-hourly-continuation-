# EMA Hourly Continuation — PRCL/USDT P21_50

**Symbol:** PRCL/USDT  |  **P_fast:** 21  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 620 |
| net_profit_factor | 0.5335 |
| net_win_rate | 0.4290 |
| gross_profit_factor | 0.8770 |
| gross_win_rate | 0.4452 |
| sharpe_ratio | -8.1299 |
| sortino_ratio | -3.8218 |
| max_drawdown | 0.9274 |
| cagr | -0.8486 |
| net_avg_win | 39.8303 |
| net_avg_loss | -56.0941 |
| avg_hold_time_bars | 3.8032 |
| exposure | 0.1949 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

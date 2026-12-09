# EMA Hourly Continuation — LMWR/USDT P21_100

**Symbol:** LMWR/USDT  |  **P_fast:** 21  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 459 |
| net_profit_factor | 0.4585 |
| net_win_rate | 0.4357 |
| gross_profit_factor | 0.7884 |
| gross_win_rate | 0.4532 |
| sharpe_ratio | -6.4811 |
| sortino_ratio | -2.6320 |
| max_drawdown | 0.8364 |
| cagr | -0.7216 |
| net_avg_win | 34.9871 |
| net_avg_loss | -58.9279 |
| avg_hold_time_bars | 11.7691 |
| exposure | 0.4502 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

# EMA Hourly Continuation — PEAQ/USDT P50_100

**Symbol:** PEAQ/USDT  |  **P_fast:** 50  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 309 |
| net_profit_factor | 0.5607 |
| net_win_rate | 0.4628 |
| gross_profit_factor | 0.8953 |
| gross_win_rate | 0.4887 |
| sharpe_ratio | -3.9930 |
| sortino_ratio | -1.3414 |
| max_drawdown | 0.6099 |
| cagr | -0.4743 |
| net_avg_win | 52.2686 |
| net_avg_loss | -80.3032 |
| avg_hold_time_bars | 6.2395 |
| exposure | 0.1607 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

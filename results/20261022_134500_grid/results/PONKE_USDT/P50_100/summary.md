# EMA Hourly Continuation — PONKE/USDT P50_100

**Symbol:** PONKE/USDT  |  **P_fast:** 50  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 448 |
| net_profit_factor | 0.4768 |
| net_win_rate | 0.3973 |
| gross_profit_factor | 0.7828 |
| gross_win_rate | 0.4085 |
| sharpe_ratio | -7.5477 |
| sortino_ratio | -3.0333 |
| max_drawdown | 0.8681 |
| cagr | -0.7693 |
| net_avg_win | 44.4454 |
| net_avg_loss | -61.4519 |
| avg_hold_time_bars | 5.1540 |
| exposure | 0.1909 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

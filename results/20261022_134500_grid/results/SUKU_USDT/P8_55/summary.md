# EMA Hourly Continuation — SUKU/USDT P8_55

**Symbol:** SUKU/USDT  |  **P_fast:** 8  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 939 |
| net_profit_factor | 0.5496 |
| net_win_rate | 0.4366 |
| gross_profit_factor | 0.9016 |
| gross_win_rate | 0.4494 |
| sharpe_ratio | -6.4190 |
| sortino_ratio | -2.7644 |
| max_drawdown | 0.9652 |
| cagr | -0.7349 |
| net_avg_win | 28.6991 |
| net_avg_loss | -40.4727 |
| avg_hold_time_bars | 10.4569 |
| exposure | 0.4463 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

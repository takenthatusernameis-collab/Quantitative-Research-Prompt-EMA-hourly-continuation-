# EMA Hourly Continuation — PORTAL/USDT P8_50

**Symbol:** PORTAL/USDT  |  **P_fast:** 8  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 650 |
| net_profit_factor | 0.4667 |
| net_win_rate | 0.4200 |
| gross_profit_factor | 0.7526 |
| gross_win_rate | 0.4308 |
| sharpe_ratio | -7.9353 |
| sortino_ratio | -3.8498 |
| max_drawdown | 0.9229 |
| cagr | -0.8443 |
| net_avg_win | 29.5450 |
| net_avg_loss | -45.8441 |
| avg_hold_time_bars | 8.4569 |
| exposure | 0.4581 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

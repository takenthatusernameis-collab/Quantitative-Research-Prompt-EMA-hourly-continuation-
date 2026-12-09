# EMA Hourly Continuation — LMWR/USDT P26_55

**Symbol:** LMWR/USDT  |  **P_fast:** 26  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 583 |
| net_profit_factor | 0.3497 |
| net_win_rate | 0.4322 |
| gross_profit_factor | 0.7480 |
| gross_win_rate | 0.4545 |
| sharpe_ratio | -8.9820 |
| sortino_ratio | -4.1484 |
| max_drawdown | 0.9413 |
| cagr | -0.8713 |
| net_avg_win | 20.0542 |
| net_avg_loss | -43.6574 |
| avg_hold_time_bars | 4.7907 |
| exposure | 0.2328 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

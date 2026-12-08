# EMA Hourly Continuation — ALICE/USDT P8_50

**Symbol:** ALICE/USDT  |  **P_fast:** 8  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 629 |
| net_profit_factor | 0.5377 |
| net_win_rate | 0.4499 |
| gross_profit_factor | 0.8422 |
| gross_win_rate | 0.4610 |
| sharpe_ratio | -6.7201 |
| sortino_ratio | -3.2166 |
| max_drawdown | 0.8813 |
| cagr | -0.7868 |
| net_avg_win | 36.1430 |
| net_avg_loss | -54.9835 |
| avg_hold_time_bars | 8.4626 |
| exposure | 0.4436 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

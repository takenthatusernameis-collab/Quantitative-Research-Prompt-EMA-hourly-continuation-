# EMA Hourly Continuation — GLMR/USDT P50_55

**Symbol:** GLMR/USDT  |  **P_fast:** 50  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 534 |
| net_profit_factor | 0.1473 |
| net_win_rate | 0.3315 |
| gross_profit_factor | 0.5945 |
| gross_win_rate | 0.3820 |
| sharpe_ratio | -13.7674 |
| sortino_ratio | -6.2799 |
| max_drawdown | 0.9901 |
| cagr | -0.9651 |
| net_avg_win | 9.6625 |
| net_avg_loss | -32.5196 |
| avg_hold_time_bars | 2.3277 |
| exposure | 0.1036 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

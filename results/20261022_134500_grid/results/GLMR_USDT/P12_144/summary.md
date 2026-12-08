# EMA Hourly Continuation — GLMR/USDT P12_144

**Symbol:** GLMR/USDT  |  **P_fast:** 12  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 309 |
| net_profit_factor | 0.6508 |
| net_win_rate | 0.4628 |
| gross_profit_factor | 0.8782 |
| gross_win_rate | 0.4660 |
| sharpe_ratio | -3.2393 |
| sortino_ratio | -1.0856 |
| max_drawdown | 0.5249 |
| cagr | -0.3996 |
| net_avg_win | 65.5228 |
| net_avg_loss | -86.7322 |
| avg_hold_time_bars | 26.2524 |
| exposure | 0.6760 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

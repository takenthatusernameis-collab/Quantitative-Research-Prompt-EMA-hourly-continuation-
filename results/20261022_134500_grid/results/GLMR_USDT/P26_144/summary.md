# EMA Hourly Continuation — GLMR/USDT P26_144

**Symbol:** GLMR/USDT  |  **P_fast:** 26  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 320 |
| net_profit_factor | 0.6153 |
| net_win_rate | 0.4531 |
| gross_profit_factor | 0.8435 |
| gross_win_rate | 0.4562 |
| sharpe_ratio | -3.5915 |
| sortino_ratio | -1.2340 |
| max_drawdown | 0.5566 |
| cagr | -0.4335 |
| net_avg_win | 59.6558 |
| net_avg_loss | -80.3348 |
| avg_hold_time_bars | 19.2750 |
| exposure | 0.5140 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

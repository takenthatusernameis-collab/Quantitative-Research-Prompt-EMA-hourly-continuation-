# EMA Hourly Continuation — GLMR/USDT P50_144

**Symbol:** GLMR/USDT  |  **P_fast:** 50  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 352 |
| net_profit_factor | 0.4531 |
| net_win_rate | 0.3949 |
| gross_profit_factor | 0.6981 |
| gross_win_rate | 0.4034 |
| sharpe_ratio | -6.2603 |
| sortino_ratio | -2.2373 |
| max_drawdown | 0.7713 |
| cagr | -0.6570 |
| net_avg_win | 45.8396 |
| net_avg_loss | -66.0202 |
| avg_hold_time_bars | 11.7301 |
| exposure | 0.3441 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

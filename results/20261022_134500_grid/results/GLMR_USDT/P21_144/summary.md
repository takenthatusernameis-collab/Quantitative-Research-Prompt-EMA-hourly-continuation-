# EMA Hourly Continuation — GLMR/USDT P21_144

**Symbol:** GLMR/USDT  |  **P_fast:** 21  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 311 |
| net_profit_factor | 0.6458 |
| net_win_rate | 0.4727 |
| gross_profit_factor | 0.8949 |
| gross_win_rate | 0.4759 |
| sharpe_ratio | -3.0956 |
| sortino_ratio | -1.0445 |
| max_drawdown | 0.4936 |
| cagr | -0.3871 |
| net_avg_win | 60.5981 |
| net_avg_loss | -84.1114 |
| avg_hold_time_bars | 21.9293 |
| exposure | 0.5683 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

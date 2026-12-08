# EMA Hourly Continuation — PORTAL/USDT P50_144

**Symbol:** PORTAL/USDT  |  **P_fast:** 50  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 339 |
| net_profit_factor | 0.5548 |
| net_win_rate | 0.4454 |
| gross_profit_factor | 0.8175 |
| gross_win_rate | 0.4484 |
| sharpe_ratio | -4.5084 |
| sortino_ratio | -1.5868 |
| max_drawdown | 0.6483 |
| cagr | -0.5292 |
| net_avg_win | 53.1245 |
| net_avg_loss | -76.9056 |
| avg_hold_time_bars | 10.5133 |
| exposure | 0.2970 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

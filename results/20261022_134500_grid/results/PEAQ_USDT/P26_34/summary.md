# EMA Hourly Continuation — PEAQ/USDT P26_34

**Symbol:** PEAQ/USDT  |  **P_fast:** 26  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 510 |
| net_profit_factor | 0.3302 |
| net_win_rate | 0.4176 |
| gross_profit_factor | 0.7055 |
| gross_win_rate | 0.4294 |
| sharpe_ratio | -9.6981 |
| sortino_ratio | -4.1951 |
| max_drawdown | 0.9481 |
| cagr | -0.8847 |
| net_avg_win | 21.9396 |
| net_avg_loss | -47.6571 |
| avg_hold_time_bars | 2.9235 |
| exposure | 0.1242 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

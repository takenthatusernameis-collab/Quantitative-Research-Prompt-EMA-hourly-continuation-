# EMA Hourly Continuation — MAPO/USDT P21_200

**Symbol:** MAPO/USDT  |  **P_fast:** 21  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 220 |
| net_profit_factor | 0.4867 |
| net_win_rate | 0.4364 |
| gross_profit_factor | 0.8024 |
| gross_win_rate | 0.4500 |
| sharpe_ratio | -4.1890 |
| sortino_ratio | -1.1792 |
| max_drawdown | 0.5705 |
| cagr | -0.4315 |
| net_avg_win | 53.2064 |
| net_avg_loss | -84.6341 |
| avg_hold_time_bars | 29.2409 |
| exposure | 0.5361 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

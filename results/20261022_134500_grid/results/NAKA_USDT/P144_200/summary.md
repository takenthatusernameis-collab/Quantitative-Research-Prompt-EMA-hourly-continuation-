# EMA Hourly Continuation — NAKA/USDT P144_200

**Symbol:** NAKA/USDT  |  **P_fast:** 144  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 179 |
| net_profit_factor | 0.4399 |
| net_win_rate | 0.4413 |
| gross_profit_factor | 0.8341 |
| gross_win_rate | 0.4525 |
| sharpe_ratio | -4.4724 |
| sortino_ratio | -1.1396 |
| max_drawdown | 0.5442 |
| cagr | -0.4264 |
| net_avg_win | 52.9743 |
| net_avg_loss | -95.1444 |
| avg_hold_time_bars | 5.5251 |
| exposure | 0.0824 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

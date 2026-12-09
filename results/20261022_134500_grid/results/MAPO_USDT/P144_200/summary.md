# EMA Hourly Continuation — MAPO/USDT P144_200

**Symbol:** MAPO/USDT  |  **P_fast:** 144  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 161 |
| net_profit_factor | 0.2596 |
| net_win_rate | 0.3416 |
| gross_profit_factor | 0.6453 |
| gross_win_rate | 0.3727 |
| sharpe_ratio | -6.6933 |
| sortino_ratio | -1.6530 |
| max_drawdown | 0.6972 |
| cagr | -0.5772 |
| net_avg_win | 44.1387 |
| net_avg_loss | -88.2263 |
| avg_hold_time_bars | 8.4348 |
| exposure | 0.1132 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

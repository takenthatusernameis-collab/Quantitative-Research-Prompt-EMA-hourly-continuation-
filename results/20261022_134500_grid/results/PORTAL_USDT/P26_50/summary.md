# EMA Hourly Continuation — PORTAL/USDT P26_50

**Symbol:** PORTAL/USDT  |  **P_fast:** 26  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 563 |
| net_profit_factor | 0.5020 |
| net_win_rate | 0.4813 |
| gross_profit_factor | 0.9141 |
| gross_win_rate | 0.4938 |
| sharpe_ratio | -6.3480 |
| sortino_ratio | -2.9041 |
| max_drawdown | 0.8528 |
| cagr | -0.7498 |
| net_avg_win | 31.6240 |
| net_avg_loss | -58.4615 |
| avg_hold_time_bars | 4.1155 |
| exposure | 0.1931 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

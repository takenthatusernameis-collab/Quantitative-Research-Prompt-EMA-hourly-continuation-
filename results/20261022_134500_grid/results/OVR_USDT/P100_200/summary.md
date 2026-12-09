# EMA Hourly Continuation — OVR/USDT P100_200

**Symbol:** OVR/USDT  |  **P_fast:** 100  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 146 |
| net_profit_factor | 0.4557 |
| net_win_rate | 0.4315 |
| gross_profit_factor | 0.8766 |
| gross_win_rate | 0.4726 |
| sharpe_ratio | -3.7503 |
| sortino_ratio | -0.8602 |
| max_drawdown | 0.4413 |
| cagr | -0.3450 |
| net_avg_win | 58.4610 |
| net_avg_loss | -97.3668 |
| avg_hold_time_bars | 13.4932 |
| exposure | 0.1642 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

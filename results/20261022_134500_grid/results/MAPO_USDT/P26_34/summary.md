# EMA Hourly Continuation — MAPO/USDT P26_34

**Symbol:** MAPO/USDT  |  **P_fast:** 26  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 513 |
| net_profit_factor | 0.0617 |
| net_win_rate | 0.1754 |
| gross_profit_factor | 0.5389 |
| gross_win_rate | 0.2612 |
| sharpe_ratio | -19.7253 |
| sortino_ratio | -10.1528 |
| max_drawdown | 0.9996 |
| cagr | -0.9970 |
| net_avg_win | 7.2984 |
| net_avg_loss | -25.1851 |
| avg_hold_time_bars | 4.2261 |
| exposure | 0.1807 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

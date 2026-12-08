# EMA Hourly Continuation — ORAI/USDT P26_50

**Symbol:** ORAI/USDT  |  **P_fast:** 26  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 546 |
| net_profit_factor | 0.5352 |
| net_win_rate | 0.4341 |
| gross_profit_factor | 0.8880 |
| gross_win_rate | 0.4396 |
| sharpe_ratio | -6.9849 |
| sortino_ratio | -3.1217 |
| max_drawdown | 0.8785 |
| cagr | -0.7749 |
| net_avg_win | 42.2817 |
| net_avg_loss | -60.5952 |
| avg_hold_time_bars | 4.1026 |
| exposure | 0.1867 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

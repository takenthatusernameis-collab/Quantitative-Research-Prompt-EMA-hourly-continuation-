# EMA Hourly Continuation — MAPO/USDT P20_34

**Symbol:** MAPO/USDT  |  **P_fast:** 20  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 541 |
| net_profit_factor | 0.0967 |
| net_win_rate | 0.2218 |
| gross_profit_factor | 0.6148 |
| gross_win_rate | 0.2939 |
| sharpe_ratio | -18.7196 |
| sortino_ratio | -9.4544 |
| max_drawdown | 0.9994 |
| cagr | -0.9953 |
| net_avg_win | 8.9112 |
| net_avg_loss | -26.2777 |
| avg_hold_time_bars | 4.7893 |
| exposure | 0.2159 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

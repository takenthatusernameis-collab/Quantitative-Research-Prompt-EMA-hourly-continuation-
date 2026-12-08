# EMA Hourly Continuation — DMTR/USDT P8_34

**Symbol:** DMTR/USDT  |  **P_fast:** 8  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 643 |
| net_profit_factor | 0.4843 |
| net_win_rate | 0.4510 |
| gross_profit_factor | 0.8296 |
| gross_win_rate | 0.4557 |
| sharpe_ratio | -7.5062 |
| sortino_ratio | -3.6171 |
| max_drawdown | 0.9157 |
| cagr | -0.8310 |
| net_avg_win | 29.5414 |
| net_avg_loss | -50.1161 |
| avg_hold_time_bars | 6.3593 |
| exposure | 0.3407 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

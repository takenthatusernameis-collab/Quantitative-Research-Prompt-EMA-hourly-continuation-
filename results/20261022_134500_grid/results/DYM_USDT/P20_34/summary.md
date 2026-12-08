# EMA Hourly Continuation — DYM/USDT P20_34

**Symbol:** DYM/USDT  |  **P_fast:** 20  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 548 |
| net_profit_factor | 0.4321 |
| net_win_rate | 0.4726 |
| gross_profit_factor | 0.9755 |
| gross_win_rate | 0.5018 |
| sharpe_ratio | -7.4630 |
| sortino_ratio | -3.3232 |
| max_drawdown | 0.8994 |
| cagr | -0.8092 |
| net_avg_win | 26.3413 |
| net_avg_loss | -54.6317 |
| avg_hold_time_bars | 3.6314 |
| exposure | 0.1658 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

# EMA Hourly Continuation — SCR/USDT P89_100

**Symbol:** SCR/USDT  |  **P_fast:** 89  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 363 |
| net_profit_factor | 0.3432 |
| net_win_rate | 0.4518 |
| gross_profit_factor | 0.9604 |
| gross_win_rate | 0.4793 |
| sharpe_ratio | -8.1487 |
| sortino_ratio | -2.9995 |
| max_drawdown | 0.8808 |
| cagr | -0.7880 |
| net_avg_win | 28.0525 |
| net_avg_loss | -67.3683 |
| avg_hold_time_bars | 2.4160 |
| exposure | 0.0731 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

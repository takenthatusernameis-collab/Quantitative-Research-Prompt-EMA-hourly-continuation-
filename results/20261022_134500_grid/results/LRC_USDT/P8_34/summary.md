# EMA Hourly Continuation — LRC/USDT P8_34

**Symbol:** LRC/USDT  |  **P_fast:** 8  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 900 |
| net_profit_factor | 0.3887 |
| net_win_rate | 0.3611 |
| gross_profit_factor | 0.7127 |
| gross_win_rate | 0.3856 |
| sharpe_ratio | -13.7933 |
| sortino_ratio | -7.9114 |
| max_drawdown | 0.9958 |
| cagr | -0.9809 |
| net_avg_win | 19.4810 |
| net_avg_loss | -28.3253 |
| avg_hold_time_bars | 4.7478 |
| exposure | 0.3561 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

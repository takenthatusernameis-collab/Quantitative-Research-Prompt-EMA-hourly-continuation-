# EMA Hourly Continuation — CCD/USDT P55_100

**Symbol:** CCD/USDT  |  **P_fast:** 55  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 482 |
| net_profit_factor | 0.3161 |
| net_win_rate | 0.3942 |
| gross_profit_factor | 0.7251 |
| gross_win_rate | 0.4129 |
| sharpe_ratio | -6.5377 |
| sortino_ratio | -2.0049 |
| max_drawdown | 0.9270 |
| cagr | -0.6435 |
| net_avg_win | 22.5250 |
| net_avg_loss | -46.3650 |
| avg_hold_time_bars | 7.0436 |
| exposure | 0.1536 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

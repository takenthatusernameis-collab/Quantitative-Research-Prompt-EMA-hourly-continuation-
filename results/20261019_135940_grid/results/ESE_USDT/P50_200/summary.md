# EMA Hourly Continuation — ESE/USDT P50_200

**Symbol:** ESE/USDT  |  **P_fast:** 50  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 334 |
| net_profit_factor | 0.5588 |
| net_win_rate | 0.4251 |
| gross_profit_factor | 0.7391 |
| gross_win_rate | 0.4311 |
| sharpe_ratio | -3.1194 |
| sortino_ratio | -0.7991 |
| max_drawdown | 0.6665 |
| cagr | -0.3160 |
| net_avg_win | 54.8220 |
| net_avg_loss | -72.5604 |
| avg_hold_time_bars | 27.9850 |
| exposure | 0.4249 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

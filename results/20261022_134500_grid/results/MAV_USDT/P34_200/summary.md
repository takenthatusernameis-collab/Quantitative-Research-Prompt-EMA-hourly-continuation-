# EMA Hourly Continuation — MAV/USDT P34_200

**Symbol:** MAV/USDT  |  **P_fast:** 34  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 221 |
| net_profit_factor | 0.8418 |
| net_win_rate | 0.5339 |
| gross_profit_factor | 1.1491 |
| gross_win_rate | 0.5339 |
| sharpe_ratio | -1.0796 |
| sortino_ratio | -0.3081 |
| max_drawdown | 0.2912 |
| cagr | -0.1368 |
| net_avg_win | 82.8814 |
| net_avg_loss | -112.8012 |
| avg_hold_time_bars | 27.6199 |
| exposure | 0.5045 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

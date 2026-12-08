# EMA Hourly Continuation — MAV/USDT P21_34

**Symbol:** MAV/USDT  |  **P_fast:** 21  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 470 |
| net_profit_factor | 0.4468 |
| net_win_rate | 0.4149 |
| gross_profit_factor | 0.8834 |
| gross_win_rate | 0.4468 |
| sharpe_ratio | -8.1950 |
| sortino_ratio | -3.4033 |
| max_drawdown | 0.9025 |
| cagr | -0.8093 |
| net_avg_win | 37.2123 |
| net_avg_loss | -59.0622 |
| avg_hold_time_bars | 4.5383 |
| exposure | 0.1763 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

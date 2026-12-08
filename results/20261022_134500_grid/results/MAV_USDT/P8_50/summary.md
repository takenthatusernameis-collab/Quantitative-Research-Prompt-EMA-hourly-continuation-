# EMA Hourly Continuation — MAV/USDT P8_50

**Symbol:** MAV/USDT  |  **P_fast:** 8  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 467 |
| net_profit_factor | 0.5414 |
| net_win_rate | 0.4218 |
| gross_profit_factor | 0.8013 |
| gross_win_rate | 0.4283 |
| sharpe_ratio | -6.2386 |
| sortino_ratio | -2.5634 |
| max_drawdown | 0.8196 |
| cagr | -0.7037 |
| net_avg_win | 48.7495 |
| net_avg_loss | -65.7024 |
| avg_hold_time_bars | 11.9315 |
| exposure | 0.4606 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

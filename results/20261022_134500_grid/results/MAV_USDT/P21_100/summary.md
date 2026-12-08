# EMA Hourly Continuation — MAV/USDT P21_100

**Symbol:** MAV/USDT  |  **P_fast:** 21  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 335 |
| net_profit_factor | 0.5532 |
| net_win_rate | 0.4269 |
| gross_profit_factor | 0.8059 |
| gross_win_rate | 0.4388 |
| sharpe_ratio | -4.7543 |
| sortino_ratio | -1.6563 |
| max_drawdown | 0.6604 |
| cagr | -0.5425 |
| net_avg_win | 57.1834 |
| net_avg_loss | -76.9849 |
| avg_hold_time_bars | 14.5731 |
| exposure | 0.4035 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

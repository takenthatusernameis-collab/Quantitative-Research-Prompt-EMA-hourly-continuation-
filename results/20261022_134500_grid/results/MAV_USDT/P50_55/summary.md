# EMA Hourly Continuation — MAV/USDT P50_55

**Symbol:** MAV/USDT  |  **P_fast:** 50  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 364 |
| net_profit_factor | 0.2856 |
| net_win_rate | 0.3764 |
| gross_profit_factor | 0.8400 |
| gross_win_rate | 0.4533 |
| sharpe_ratio | -9.2625 |
| sortino_ratio | -3.3977 |
| max_drawdown | 0.9132 |
| cagr | -0.8276 |
| net_avg_win | 26.6105 |
| net_avg_loss | -56.2246 |
| avg_hold_time_bars | 4.3516 |
| exposure | 0.1309 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

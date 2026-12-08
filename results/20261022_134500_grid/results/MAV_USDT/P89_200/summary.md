# EMA Hourly Continuation — MAV/USDT P89_200

**Symbol:** MAV/USDT  |  **P_fast:** 89  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 215 |
| net_profit_factor | 0.8263 |
| net_win_rate | 0.5349 |
| gross_profit_factor | 1.1548 |
| gross_win_rate | 0.5395 |
| sharpe_ratio | -1.1240 |
| sortino_ratio | -0.3208 |
| max_drawdown | 0.2405 |
| cagr | -0.1387 |
| net_avg_win | 77.0286 |
| net_avg_loss | -107.2105 |
| avg_hold_time_bars | 15.4000 |
| exposure | 0.2737 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

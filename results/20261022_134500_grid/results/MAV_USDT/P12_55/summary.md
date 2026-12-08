# EMA Hourly Continuation — MAV/USDT P12_55

**Symbol:** MAV/USDT  |  **P_fast:** 12  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 415 |
| net_profit_factor | 0.5379 |
| net_win_rate | 0.4410 |
| gross_profit_factor | 0.8580 |
| gross_win_rate | 0.4530 |
| sharpe_ratio | -5.5566 |
| sortino_ratio | -2.1465 |
| max_drawdown | 0.7633 |
| cagr | -0.6409 |
| net_avg_win | 48.1505 |
| net_avg_loss | -70.6060 |
| avg_hold_time_bars | 12.2988 |
| exposure | 0.4219 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

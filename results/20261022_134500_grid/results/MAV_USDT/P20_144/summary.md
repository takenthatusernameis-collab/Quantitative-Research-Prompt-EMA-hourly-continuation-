# EMA Hourly Continuation — MAV/USDT P20_144

**Symbol:** MAV/USDT  |  **P_fast:** 20  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 259 |
| net_profit_factor | 0.6473 |
| net_win_rate | 0.4595 |
| gross_profit_factor | 0.9035 |
| gross_win_rate | 0.4710 |
| sharpe_ratio | -2.9907 |
| sortino_ratio | -0.9130 |
| max_drawdown | 0.4568 |
| cagr | -0.3508 |
| net_avg_win | 69.2916 |
| net_avg_loss | -90.9881 |
| avg_hold_time_bars | 25.5290 |
| exposure | 0.5465 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

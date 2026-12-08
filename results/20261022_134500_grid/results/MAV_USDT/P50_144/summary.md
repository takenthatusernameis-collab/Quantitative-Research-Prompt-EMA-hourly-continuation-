# EMA Hourly Continuation — MAV/USDT P50_144

**Symbol:** MAV/USDT  |  **P_fast:** 50  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 251 |
| net_profit_factor | 0.5958 |
| net_win_rate | 0.4542 |
| gross_profit_factor | 0.8648 |
| gross_win_rate | 0.4582 |
| sharpe_ratio | -3.5116 |
| sortino_ratio | -1.0589 |
| max_drawdown | 0.5091 |
| cagr | -0.3928 |
| net_avg_win | 64.3833 |
| net_avg_loss | -89.9146 |
| avg_hold_time_bars | 15.9602 |
| exposure | 0.3311 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

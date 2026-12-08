# EMA Hourly Continuation — MAV/USDT P8_55

**Symbol:** MAV/USDT  |  **P_fast:** 8  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 463 |
| net_profit_factor | 0.5474 |
| net_win_rate | 0.4212 |
| gross_profit_factor | 0.8124 |
| gross_win_rate | 0.4298 |
| sharpe_ratio | -6.1752 |
| sortino_ratio | -2.5206 |
| max_drawdown | 0.8130 |
| cagr | -0.6971 |
| net_avg_win | 50.1109 |
| net_avg_loss | -66.6049 |
| avg_hold_time_bars | 12.4428 |
| exposure | 0.4762 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

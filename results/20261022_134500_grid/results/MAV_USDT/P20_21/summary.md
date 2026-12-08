# EMA Hourly Continuation — MAV/USDT P20_21

**Symbol:** MAV/USDT  |  **P_fast:** 20  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 514 |
| net_profit_factor | 0.2436 |
| net_win_rate | 0.3074 |
| gross_profit_factor | 0.7620 |
| gross_win_rate | 0.4086 |
| sharpe_ratio | -13.5253 |
| sortino_ratio | -6.0402 |
| max_drawdown | 0.9886 |
| cagr | -0.9602 |
| net_avg_win | 20.1403 |
| net_avg_loss | -36.7006 |
| avg_hold_time_bars | 3.7121 |
| exposure | 0.1577 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

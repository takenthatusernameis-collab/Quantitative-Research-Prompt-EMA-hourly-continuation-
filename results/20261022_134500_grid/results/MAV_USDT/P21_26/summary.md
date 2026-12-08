# EMA Hourly Continuation — MAV/USDT P21_26

**Symbol:** MAV/USDT  |  **P_fast:** 21  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 490 |
| net_profit_factor | 0.3485 |
| net_win_rate | 0.3714 |
| gross_profit_factor | 0.8536 |
| gross_win_rate | 0.4286 |
| sharpe_ratio | -10.8426 |
| sortino_ratio | -4.6400 |
| max_drawdown | 0.9630 |
| cagr | -0.9039 |
| net_avg_win | 28.2307 |
| net_avg_loss | -47.8714 |
| avg_hold_time_bars | 3.6571 |
| exposure | 0.1481 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

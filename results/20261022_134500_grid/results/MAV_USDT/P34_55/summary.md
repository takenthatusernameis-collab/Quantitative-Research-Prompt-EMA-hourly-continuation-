# EMA Hourly Continuation — MAV/USDT P34_55

**Symbol:** MAV/USDT  |  **P_fast:** 34  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 380 |
| net_profit_factor | 0.4554 |
| net_win_rate | 0.4237 |
| gross_profit_factor | 0.8778 |
| gross_win_rate | 0.4526 |
| sharpe_ratio | -6.9075 |
| sortino_ratio | -2.5703 |
| max_drawdown | 0.8250 |
| cagr | -0.7149 |
| net_avg_win | 42.7652 |
| net_avg_loss | -69.0303 |
| avg_hold_time_bars | 5.5053 |
| exposure | 0.1729 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

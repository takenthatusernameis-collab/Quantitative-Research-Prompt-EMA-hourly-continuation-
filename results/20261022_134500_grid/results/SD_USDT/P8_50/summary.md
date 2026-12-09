# EMA Hourly Continuation — SD/USDT P8_50

**Symbol:** SD/USDT  |  **P_fast:** 8  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 593 |
| net_profit_factor | 0.4398 |
| net_win_rate | 0.4081 |
| gross_profit_factor | 0.7313 |
| gross_win_rate | 0.4182 |
| sharpe_ratio | -8.4405 |
| sortino_ratio | -3.9002 |
| max_drawdown | 0.9334 |
| cagr | -0.8516 |
| net_avg_win | 30.1087 |
| net_avg_loss | -47.2037 |
| avg_hold_time_bars | 9.0624 |
| exposure | 0.4442 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

# EMA Hourly Continuation — GAS/USDT P34_100

**Symbol:** GAS/USDT  |  **P_fast:** 34  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 360 |
| net_profit_factor | 0.4489 |
| net_win_rate | 0.4139 |
| gross_profit_factor | 0.8239 |
| gross_win_rate | 0.4306 |
| sharpe_ratio | -6.8363 |
| sortino_ratio | -2.4836 |
| max_drawdown | 0.8121 |
| cagr | -0.6973 |
| net_avg_win | 44.0285 |
| net_avg_loss | -69.2603 |
| avg_hold_time_bars | 10.9222 |
| exposure | 0.3277 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

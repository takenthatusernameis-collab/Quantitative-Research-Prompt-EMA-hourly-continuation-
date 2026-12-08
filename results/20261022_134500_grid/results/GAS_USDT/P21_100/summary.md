# EMA Hourly Continuation — GAS/USDT P21_100

**Symbol:** GAS/USDT  |  **P_fast:** 21  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 360 |
| net_profit_factor | 0.5193 |
| net_win_rate | 0.4667 |
| gross_profit_factor | 0.9068 |
| gross_win_rate | 0.4750 |
| sharpe_ratio | -5.2426 |
| sortino_ratio | -1.8889 |
| max_drawdown | 0.7302 |
| cagr | -0.6016 |
| net_avg_win | 46.0701 |
| net_avg_loss | -77.6296 |
| avg_hold_time_bars | 14.4417 |
| exposure | 0.4333 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

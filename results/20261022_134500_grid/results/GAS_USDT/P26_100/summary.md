# EMA Hourly Continuation — GAS/USDT P26_100

**Symbol:** GAS/USDT  |  **P_fast:** 26  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 366 |
| net_profit_factor | 0.4581 |
| net_win_rate | 0.4290 |
| gross_profit_factor | 0.8145 |
| gross_win_rate | 0.4399 |
| sharpe_ratio | -6.4778 |
| sortino_ratio | -2.3477 |
| max_drawdown | 0.8073 |
| cagr | -0.6870 |
| net_avg_win | 42.8716 |
| net_avg_loss | -70.3038 |
| avg_hold_time_bars | 12.0082 |
| exposure | 0.3663 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

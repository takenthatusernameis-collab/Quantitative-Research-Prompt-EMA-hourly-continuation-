# EMA Hourly Continuation — KLV/USDT P100_200

**Symbol:** KLV/USDT  |  **P_fast:** 100  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 160 |
| net_profit_factor | 0.4375 |
| net_win_rate | 0.4062 |
| gross_profit_factor | 0.7530 |
| gross_win_rate | 0.4125 |
| sharpe_ratio | -4.4386 |
| sortino_ratio | -1.0648 |
| max_drawdown | 0.5215 |
| cagr | -0.4098 |
| net_avg_win | 61.5593 |
| net_avg_loss | -96.2649 |
| avg_hold_time_bars | 18.6938 |
| exposure | 0.2492 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

# EMA Hourly Continuation — MBL/USDT P21_50

**Symbol:** MBL/USDT  |  **P_fast:** 21  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 589 |
| net_profit_factor | 0.1380 |
| net_win_rate | 0.3090 |
| gross_profit_factor | 0.3985 |
| gross_win_rate | 0.3463 |
| sharpe_ratio | -13.9511 |
| sortino_ratio | -6.6336 |
| max_drawdown | 0.9905 |
| cagr | -0.9654 |
| net_avg_win | 8.7086 |
| net_avg_loss | -28.2284 |
| avg_hold_time_bars | 6.4143 |
| exposure | 0.3123 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

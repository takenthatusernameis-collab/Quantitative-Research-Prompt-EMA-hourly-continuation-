# EMA Hourly Continuation — TOKEN/USDT P26_89

**Symbol:** TOKEN/USDT  |  **P_fast:** 26  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 396 |
| net_profit_factor | 0.5661 |
| net_win_rate | 0.4697 |
| gross_profit_factor | 0.9259 |
| gross_win_rate | 0.4773 |
| sharpe_ratio | -4.9978 |
| sortino_ratio | -1.9005 |
| max_drawdown | 0.7171 |
| cagr | -0.5988 |
| net_avg_win | 50.0685 |
| net_avg_loss | -78.3374 |
| avg_hold_time_bars | 9.1465 |
| exposure | 0.3018 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

# EMA Hourly Continuation — SCR/USDT P34_55

**Symbol:** SCR/USDT  |  **P_fast:** 34  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 486 |
| net_profit_factor | 0.5288 |
| net_win_rate | 0.4774 |
| gross_profit_factor | 1.0591 |
| gross_win_rate | 0.4979 |
| sharpe_ratio | -6.4933 |
| sortino_ratio | -2.7482 |
| max_drawdown | 0.8508 |
| cagr | -0.7369 |
| net_avg_win | 40.6109 |
| net_avg_loss | -70.1418 |
| avg_hold_time_bars | 3.4465 |
| exposure | 0.1396 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

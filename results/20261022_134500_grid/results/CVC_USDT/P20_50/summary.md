# EMA Hourly Continuation — CVC/USDT P20_50

**Symbol:** CVC/USDT  |  **P_fast:** 20  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 385 |
| net_profit_factor | 0.4469 |
| net_win_rate | 0.4571 |
| gross_profit_factor | 0.8736 |
| gross_win_rate | 0.4597 |
| sharpe_ratio | -6.4533 |
| sortino_ratio | -2.3954 |
| max_drawdown | 0.8143 |
| cagr | -0.7028 |
| net_avg_win | 37.2009 |
| net_avg_loss | -70.0938 |
| avg_hold_time_bars | 8.9429 |
| exposure | 0.2869 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

# EMA Hourly Continuation — HEART/USDT P55_89

**Symbol:** HEART/USDT  |  **P_fast:** 55  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 489 |
| net_profit_factor | 0.4105 |
| net_win_rate | 0.4151 |
| gross_profit_factor | 0.7379 |
| gross_win_rate | 0.4254 |
| sharpe_ratio | -5.9982 |
| sortino_ratio | -1.8621 |
| max_drawdown | 0.9098 |
| cagr | -0.6112 |
| net_avg_win | 31.1068 |
| net_avg_loss | -53.7835 |
| avg_hold_time_bars | 6.0675 |
| exposure | 0.1349 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

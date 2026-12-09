# EMA Hourly Continuation — SD/USDT P26_34

**Symbol:** SD/USDT  |  **P_fast:** 26  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 543 |
| net_profit_factor | 0.2401 |
| net_win_rate | 0.3297 |
| gross_profit_factor | 0.6354 |
| gross_win_rate | 0.3720 |
| sharpe_ratio | -13.4113 |
| sortino_ratio | -6.0947 |
| max_drawdown | 0.9889 |
| cagr | -0.9610 |
| net_avg_win | 17.4483 |
| net_avg_loss | -35.7413 |
| avg_hold_time_bars | 3.3757 |
| exposure | 0.1515 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

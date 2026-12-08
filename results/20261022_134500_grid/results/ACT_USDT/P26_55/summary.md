# EMA Hourly Continuation — ACT/USDT P26_55

**Symbol:** ACT/USDT  |  **P_fast:** 26  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 384 |
| net_profit_factor | 0.5137 |
| net_win_rate | 0.4245 |
| gross_profit_factor | 0.7769 |
| gross_win_rate | 0.4271 |
| sharpe_ratio | -5.8458 |
| sortino_ratio | -2.1877 |
| max_drawdown | 0.7690 |
| cagr | -0.6456 |
| net_avg_win | 49.1617 |
| net_avg_loss | -70.5791 |
| avg_hold_time_bars | 7.9688 |
| exposure | 0.2550 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

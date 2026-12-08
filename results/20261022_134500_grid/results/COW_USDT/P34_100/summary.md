# EMA Hourly Continuation — COW/USDT P34_100

**Symbol:** COW/USDT  |  **P_fast:** 34  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 324 |
| net_profit_factor | 0.5970 |
| net_win_rate | 0.4691 |
| gross_profit_factor | 0.9464 |
| gross_win_rate | 0.4846 |
| sharpe_ratio | -3.8868 |
| sortino_ratio | -1.3351 |
| max_drawdown | 0.5834 |
| cagr | -0.4672 |
| net_avg_win | 56.6105 |
| net_avg_loss | -83.7971 |
| avg_hold_time_bars | 11.0000 |
| exposure | 0.2946 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

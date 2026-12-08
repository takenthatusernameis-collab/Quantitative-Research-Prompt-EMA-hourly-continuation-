# EMA Hourly Continuation — COW/USDT P26_55

**Symbol:** COW/USDT  |  **P_fast:** 26  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 453 |
| net_profit_factor | 0.4494 |
| net_win_rate | 0.4437 |
| gross_profit_factor | 0.8538 |
| gross_win_rate | 0.4592 |
| sharpe_ratio | -6.8359 |
| sortino_ratio | -2.7674 |
| max_drawdown | 0.8513 |
| cagr | -0.7422 |
| net_avg_win | 34.3602 |
| net_avg_loss | -60.9842 |
| avg_hold_time_bars | 6.1038 |
| exposure | 0.2286 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

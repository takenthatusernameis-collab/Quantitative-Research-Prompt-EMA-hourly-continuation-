# EMA Hourly Continuation — ADX/USDT P34_100

**Symbol:** ADX/USDT  |  **P_fast:** 34  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 287 |
| net_profit_factor | 0.6721 |
| net_win_rate | 0.5575 |
| gross_profit_factor | 1.3103 |
| gross_win_rate | 0.5645 |
| sharpe_ratio | -2.7765 |
| sortino_ratio | -0.8833 |
| max_drawdown | 0.4723 |
| cagr | -0.3580 |
| net_avg_win | 58.2784 |
| net_avg_loss | -109.2499 |
| avg_hold_time_bars | 10.8049 |
| exposure | 0.2584 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

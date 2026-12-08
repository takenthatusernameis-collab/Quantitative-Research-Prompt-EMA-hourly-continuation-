# EMA Hourly Continuation — COW/USDT P34_50

**Symbol:** COW/USDT  |  **P_fast:** 34  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 455 |
| net_profit_factor | 0.3556 |
| net_win_rate | 0.4286 |
| gross_profit_factor | 0.8617 |
| gross_win_rate | 0.4659 |
| sharpe_ratio | -8.3955 |
| sortino_ratio | -3.4349 |
| max_drawdown | 0.9106 |
| cagr | -0.8231 |
| net_avg_win | 25.7066 |
| net_avg_loss | -54.2243 |
| avg_hold_time_bars | 4.0308 |
| exposure | 0.1516 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

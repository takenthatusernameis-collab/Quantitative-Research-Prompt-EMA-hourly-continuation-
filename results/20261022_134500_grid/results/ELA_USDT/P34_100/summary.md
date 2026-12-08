# EMA Hourly Continuation — ELA/USDT P34_100

**Symbol:** ELA/USDT  |  **P_fast:** 34  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 431 |
| net_profit_factor | 0.3630 |
| net_win_rate | 0.3852 |
| gross_profit_factor | 0.6545 |
| gross_win_rate | 0.4014 |
| sharpe_ratio | -7.6559 |
| sortino_ratio | -3.0341 |
| max_drawdown | 0.8682 |
| cagr | -0.7691 |
| net_avg_win | 29.7240 |
| net_avg_loss | -51.2882 |
| avg_hold_time_bars | 7.9582 |
| exposure | 0.2858 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

# EMA Hourly Continuation — SPX/USDT P26_50

**Symbol:** SPX/USDT  |  **P_fast:** 26  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 539 |
| net_profit_factor | 0.5394 |
| net_win_rate | 0.4545 |
| gross_profit_factor | 0.8894 |
| gross_win_rate | 0.4620 |
| sharpe_ratio | -6.6868 |
| sortino_ratio | -2.9246 |
| max_drawdown | 0.8669 |
| cagr | -0.7649 |
| net_avg_win | 41.3272 |
| net_avg_loss | -63.8482 |
| avg_hold_time_bars | 3.3859 |
| exposure | 0.1508 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

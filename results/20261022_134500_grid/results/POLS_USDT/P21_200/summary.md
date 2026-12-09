# EMA Hourly Continuation — POLS/USDT P21_200

**Symbol:** POLS/USDT  |  **P_fast:** 21  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 367 |
| net_profit_factor | 0.3784 |
| net_win_rate | 0.3488 |
| gross_profit_factor | 0.5723 |
| gross_win_rate | 0.3569 |
| sharpe_ratio | -7.6440 |
| sortino_ratio | -2.7895 |
| max_drawdown | 0.8436 |
| cagr | -0.7381 |
| net_avg_win | 39.9622 |
| net_avg_loss | -56.5665 |
| avg_hold_time_bars | 19.5668 |
| exposure | 0.5984 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

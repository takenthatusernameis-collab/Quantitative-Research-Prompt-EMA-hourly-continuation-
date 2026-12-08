# EMA Hourly Continuation — ALICE/USDT P21_55

**Symbol:** ALICE/USDT  |  **P_fast:** 21  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 534 |
| net_profit_factor | 0.4950 |
| net_win_rate | 0.4401 |
| gross_profit_factor | 0.8473 |
| gross_win_rate | 0.4494 |
| sharpe_ratio | -7.3172 |
| sortino_ratio | -3.2471 |
| max_drawdown | 0.8817 |
| cagr | -0.7887 |
| net_avg_win | 36.7488 |
| net_avg_loss | -58.3513 |
| avg_hold_time_bars | 5.2566 |
| exposure | 0.2339 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

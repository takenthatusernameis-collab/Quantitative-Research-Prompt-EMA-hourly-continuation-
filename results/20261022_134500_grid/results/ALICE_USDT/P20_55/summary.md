# EMA Hourly Continuation — ALICE/USDT P20_55

**Symbol:** ALICE/USDT  |  **P_fast:** 20  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 535 |
| net_profit_factor | 0.5260 |
| net_win_rate | 0.4467 |
| gross_profit_factor | 0.8762 |
| gross_win_rate | 0.4617 |
| sharpe_ratio | -6.7777 |
| sortino_ratio | -3.0148 |
| max_drawdown | 0.8603 |
| cagr | -0.7604 |
| net_avg_win | 39.8652 |
| net_avg_loss | -61.1993 |
| avg_hold_time_bars | 5.4505 |
| exposure | 0.2430 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

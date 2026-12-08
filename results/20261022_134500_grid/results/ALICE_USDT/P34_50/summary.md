# EMA Hourly Continuation — ALICE/USDT P34_50

**Symbol:** ALICE/USDT  |  **P_fast:** 34  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 526 |
| net_profit_factor | 0.4116 |
| net_win_rate | 0.4183 |
| gross_profit_factor | 0.9017 |
| gross_win_rate | 0.4563 |
| sharpe_ratio | -9.2670 |
| sortino_ratio | -4.1170 |
| max_drawdown | 0.9370 |
| cagr | -0.8667 |
| net_avg_win | 29.7898 |
| net_avg_loss | -52.0293 |
| avg_hold_time_bars | 3.0057 |
| exposure | 0.1318 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

# EMA Hourly Continuation — ALICE/USDT P21_50

**Symbol:** ALICE/USDT  |  **P_fast:** 21  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 551 |
| net_profit_factor | 0.4646 |
| net_win_rate | 0.4283 |
| gross_profit_factor | 0.8203 |
| gross_win_rate | 0.4410 |
| sharpe_ratio | -8.1104 |
| sortino_ratio | -3.6576 |
| max_drawdown | 0.9112 |
| cagr | -0.8290 |
| net_avg_win | 33.5037 |
| net_avg_loss | -54.0221 |
| avg_hold_time_bars | 4.6897 |
| exposure | 0.2153 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

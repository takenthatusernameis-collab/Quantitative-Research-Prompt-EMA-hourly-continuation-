# EMA Hourly Continuation — ALICE/USDT P12_50

**Symbol:** ALICE/USDT  |  **P_fast:** 12  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 606 |
| net_profit_factor | 0.5123 |
| net_win_rate | 0.4290 |
| gross_profit_factor | 0.8408 |
| gross_win_rate | 0.4406 |
| sharpe_ratio | -7.8887 |
| sortino_ratio | -3.6951 |
| max_drawdown | 0.9169 |
| cagr | -0.8356 |
| net_avg_win | 36.9957 |
| net_avg_loss | -54.2655 |
| avg_hold_time_bars | 6.5990 |
| exposure | 0.3332 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

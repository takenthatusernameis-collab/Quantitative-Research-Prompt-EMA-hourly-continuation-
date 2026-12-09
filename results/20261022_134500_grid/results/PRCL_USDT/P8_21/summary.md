# EMA Hourly Continuation — PRCL/USDT P8_21

**Symbol:** PRCL/USDT  |  **P_fast:** 8  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 946 |
| net_profit_factor | 0.4877 |
| net_win_rate | 0.3985 |
| gross_profit_factor | 0.9068 |
| gross_win_rate | 0.4228 |
| sharpe_ratio | -12.3114 |
| sortino_ratio | -7.2414 |
| max_drawdown | 0.9923 |
| cagr | -0.9702 |
| net_avg_win | 25.0525 |
| net_avg_loss | -34.0362 |
| avg_hold_time_bars | 3.0412 |
| exposure | 0.2378 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

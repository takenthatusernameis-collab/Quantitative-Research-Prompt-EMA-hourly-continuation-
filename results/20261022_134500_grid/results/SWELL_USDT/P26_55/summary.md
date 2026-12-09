# EMA Hourly Continuation — SWELL/USDT P26_55

**Symbol:** SWELL/USDT  |  **P_fast:** 26  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 519 |
| net_profit_factor | 0.4377 |
| net_win_rate | 0.4027 |
| gross_profit_factor | 0.7817 |
| gross_win_rate | 0.4181 |
| sharpe_ratio | -8.6204 |
| sortino_ratio | -3.7563 |
| max_drawdown | 0.9218 |
| cagr | -0.8412 |
| net_avg_win | 34.2554 |
| net_avg_loss | -52.7594 |
| avg_hold_time_bars | 5.0039 |
| exposure | 0.2164 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

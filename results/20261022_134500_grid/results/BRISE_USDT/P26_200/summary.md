# EMA Hourly Continuation — BRISE/USDT P26_200

**Symbol:** BRISE/USDT  |  **P_fast:** 26  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 335 |
| net_profit_factor | 0.3879 |
| net_win_rate | 0.3403 |
| gross_profit_factor | 0.5399 |
| gross_win_rate | 0.3463 |
| sharpe_ratio | -7.1467 |
| sortino_ratio | -2.4985 |
| max_drawdown | 0.8089 |
| cagr | -0.6901 |
| net_avg_win | 44.4269 |
| net_avg_loss | -59.0740 |
| avg_hold_time_bars | 19.0597 |
| exposure | 0.5321 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

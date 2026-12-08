# EMA Hourly Continuation — BANANA/USDT P21_26

**Symbol:** BANANA/USDT  |  **P_fast:** 21  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 637 |
| net_profit_factor | 0.2113 |
| net_win_rate | 0.3312 |
| gross_profit_factor | 0.7182 |
| gross_win_rate | 0.4223 |
| sharpe_ratio | -14.4342 |
| sortino_ratio | -7.2294 |
| max_drawdown | 0.9939 |
| cagr | -0.9750 |
| net_avg_win | 12.6223 |
| net_avg_loss | -29.5824 |
| avg_hold_time_bars | 2.5086 |
| exposure | 0.1321 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

# EMA Hourly Continuation — BANANA/USDT P50_200

**Symbol:** BANANA/USDT  |  **P_fast:** 50  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 204 |
| net_profit_factor | 0.8015 |
| net_win_rate | 0.5196 |
| gross_profit_factor | 1.0731 |
| gross_win_rate | 0.5196 |
| sharpe_ratio | -1.2553 |
| sortino_ratio | -0.3476 |
| max_drawdown | 0.2882 |
| cagr | -0.1483 |
| net_avg_win | 75.7459 |
| net_avg_loss | -102.2168 |
| avg_hold_time_bars | 27.9706 |
| exposure | 0.4717 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

# EMA Hourly Continuation — BANANA/USDT P26_50

**Symbol:** BANANA/USDT  |  **P_fast:** 26  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 537 |
| net_profit_factor | 0.4637 |
| net_win_rate | 0.4339 |
| gross_profit_factor | 0.9191 |
| gross_win_rate | 0.4600 |
| sharpe_ratio | -8.2623 |
| sortino_ratio | -3.6277 |
| max_drawdown | 0.9196 |
| cagr | -0.8362 |
| net_avg_win | 34.0619 |
| net_avg_loss | -56.2954 |
| avg_hold_time_bars | 4.3184 |
| exposure | 0.1917 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

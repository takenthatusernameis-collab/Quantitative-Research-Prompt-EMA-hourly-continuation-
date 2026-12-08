# EMA Hourly Continuation — GODS/USDT P26_200

**Symbol:** GODS/USDT  |  **P_fast:** 26  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 220 |
| net_profit_factor | 0.6477 |
| net_win_rate | 0.4818 |
| gross_profit_factor | 0.9453 |
| gross_win_rate | 0.4864 |
| sharpe_ratio | -2.7056 |
| sortino_ratio | -0.7675 |
| max_drawdown | 0.3883 |
| cagr | -0.3015 |
| net_avg_win | 67.3573 |
| net_avg_loss | -96.6955 |
| avg_hold_time_bars | 28.2773 |
| exposure | 0.5184 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

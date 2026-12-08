# EMA Hourly Continuation — LUMIA/USDT P34_200

**Symbol:** LUMIA/USDT  |  **P_fast:** 34  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 181 |
| net_profit_factor | 0.7094 |
| net_win_rate | 0.4862 |
| gross_profit_factor | 0.9465 |
| gross_win_rate | 0.4917 |
| sharpe_ratio | -1.7556 |
| sortino_ratio | -0.4463 |
| max_drawdown | 0.2833 |
| cagr | -0.1933 |
| net_avg_win | 71.2317 |
| net_avg_loss | -95.0074 |
| avg_hold_time_bars | 39.8232 |
| exposure | 0.5958 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

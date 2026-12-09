# EMA Hourly Continuation — STORJ/USDT P20_200

**Symbol:** STORJ/USDT  |  **P_fast:** 20  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 222 |
| net_profit_factor | 0.5414 |
| net_win_rate | 0.4505 |
| gross_profit_factor | 0.8078 |
| gross_win_rate | 0.4550 |
| sharpe_ratio | -3.5979 |
| sortino_ratio | -1.0112 |
| max_drawdown | 0.5411 |
| cagr | -0.3894 |
| net_avg_win | 57.9800 |
| net_avg_loss | -87.7843 |
| avg_hold_time_bars | 34.3919 |
| exposure | 0.6362 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

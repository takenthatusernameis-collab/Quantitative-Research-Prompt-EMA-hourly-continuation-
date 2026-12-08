# EMA Hourly Continuation — POND/USDT P50_100

**Symbol:** POND/USDT  |  **P_fast:** 50  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 385 |
| net_profit_factor | 0.4841 |
| net_win_rate | 0.4000 |
| gross_profit_factor | 0.8511 |
| gross_win_rate | 0.4156 |
| sharpe_ratio | -6.7137 |
| sortino_ratio | -2.5252 |
| max_drawdown | 0.8136 |
| cagr | -0.6974 |
| net_avg_win | 49.0898 |
| net_avg_loss | -67.5961 |
| avg_hold_time_bars | 6.9039 |
| exposure | 0.2215 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

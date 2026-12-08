# EMA Hourly Continuation — HMSTR/USDT P8_20

**Symbol:** HMSTR/USDT  |  **P_fast:** 8  |  **P_slow:** 20

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 1007 |
| net_profit_factor | 0.3475 |
| net_win_rate | 0.3982 |
| gross_profit_factor | 0.8189 |
| gross_win_rate | 0.4230 |
| sharpe_ratio | -14.8249 |
| sortino_ratio | -9.0351 |
| max_drawdown | 0.9983 |
| cagr | -0.9905 |
| net_avg_win | 13.2568 |
| net_avg_loss | -25.2458 |
| avg_hold_time_bars | 2.5263 |
| exposure | 0.2120 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

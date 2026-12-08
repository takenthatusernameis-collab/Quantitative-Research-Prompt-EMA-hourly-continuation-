# EMA Hourly Continuation — TLOS/USDT P20_100

**Symbol:** TLOS/USDT  |  **P_fast:** 20  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 251 |
| net_profit_factor | 0.5221 |
| net_win_rate | 0.4701 |
| gross_profit_factor | 0.9331 |
| gross_win_rate | 0.4781 |
| sharpe_ratio | -4.3272 |
| sortino_ratio | -1.2886 |
| max_drawdown | 0.6073 |
| cagr | -0.4793 |
| net_avg_win | 54.7104 |
| net_avg_loss | -92.9687 |
| avg_hold_time_bars | 19.6175 |
| exposure | 0.4103 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

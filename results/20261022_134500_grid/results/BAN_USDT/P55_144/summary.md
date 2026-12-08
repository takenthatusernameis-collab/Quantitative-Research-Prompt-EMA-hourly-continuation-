# EMA Hourly Continuation — BAN/USDT P55_144

**Symbol:** BAN/USDT  |  **P_fast:** 55  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 349 |
| net_profit_factor | 0.4172 |
| net_win_rate | 0.4040 |
| gross_profit_factor | 0.7571 |
| gross_win_rate | 0.4384 |
| sharpe_ratio | -6.9738 |
| sortino_ratio | -2.4594 |
| max_drawdown | 0.8183 |
| cagr | -0.7104 |
| net_avg_win | 41.4806 |
| net_avg_loss | -67.3927 |
| avg_hold_time_bars | 8.1261 |
| exposure | 0.2363 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

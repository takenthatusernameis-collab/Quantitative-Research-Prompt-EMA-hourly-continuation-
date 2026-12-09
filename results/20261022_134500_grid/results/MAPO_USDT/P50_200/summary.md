# EMA Hourly Continuation — MAPO/USDT P50_200

**Symbol:** MAPO/USDT  |  **P_fast:** 50  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 177 |
| net_profit_factor | 0.4063 |
| net_win_rate | 0.3898 |
| gross_profit_factor | 0.6709 |
| gross_win_rate | 0.4011 |
| sharpe_ratio | -4.8319 |
| sortino_ratio | -1.2295 |
| max_drawdown | 0.5882 |
| cagr | -0.4441 |
| net_avg_win | 54.8121 |
| net_avg_loss | -86.1860 |
| avg_hold_time_bars | 25.6328 |
| exposure | 0.3781 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

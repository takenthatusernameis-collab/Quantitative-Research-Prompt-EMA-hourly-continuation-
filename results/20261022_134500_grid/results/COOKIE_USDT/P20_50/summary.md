# EMA Hourly Continuation — COOKIE/USDT P20_50

**Symbol:** COOKIE/USDT  |  **P_fast:** 20  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 538 |
| net_profit_factor | 0.4271 |
| net_win_rate | 0.4201 |
| gross_profit_factor | 0.7574 |
| gross_win_rate | 0.4387 |
| sharpe_ratio | -8.2108 |
| sortino_ratio | -3.6224 |
| max_drawdown | 0.9151 |
| cagr | -0.8319 |
| net_avg_win | 30.1172 |
| net_avg_loss | -51.0797 |
| avg_hold_time_bars | 5.1413 |
| exposure | 0.2305 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

# EMA Hourly Continuation — WILD/USDT P89_100

**Symbol:** WILD/USDT  |  **P_fast:** 89  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 341 |
| net_profit_factor | 0.4460 |
| net_win_rate | 0.4164 |
| gross_profit_factor | 0.8955 |
| gross_win_rate | 0.4311 |
| sharpe_ratio | -6.8418 |
| sortino_ratio | -2.4064 |
| max_drawdown | 0.8239 |
| cagr | -0.7001 |
| net_avg_win | 45.7991 |
| net_avg_loss | -73.2786 |
| avg_hold_time_bars | 3.3548 |
| exposure | 0.0953 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

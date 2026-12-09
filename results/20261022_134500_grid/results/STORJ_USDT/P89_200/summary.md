# EMA Hourly Continuation — STORJ/USDT P89_200

**Symbol:** STORJ/USDT  |  **P_fast:** 89  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 258 |
| net_profit_factor | 0.5395 |
| net_win_rate | 0.4535 |
| gross_profit_factor | 0.8558 |
| gross_win_rate | 0.4612 |
| sharpe_ratio | -3.9955 |
| sortino_ratio | -1.2287 |
| max_drawdown | 0.5939 |
| cagr | -0.4405 |
| net_avg_win | 54.9289 |
| net_avg_loss | -84.4874 |
| avg_hold_time_bars | 11.5388 |
| exposure | 0.2481 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

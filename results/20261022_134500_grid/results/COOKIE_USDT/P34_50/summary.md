# EMA Hourly Continuation — COOKIE/USDT P34_50

**Symbol:** COOKIE/USDT  |  **P_fast:** 34  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 474 |
| net_profit_factor | 0.3954 |
| net_win_rate | 0.4283 |
| gross_profit_factor | 0.8569 |
| gross_win_rate | 0.4578 |
| sharpe_ratio | -8.4656 |
| sortino_ratio | -3.5410 |
| max_drawdown | 0.9118 |
| cagr | -0.8271 |
| net_avg_win | 29.3089 |
| net_avg_loss | -55.5219 |
| avg_hold_time_bars | 3.2532 |
| exposure | 0.1285 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

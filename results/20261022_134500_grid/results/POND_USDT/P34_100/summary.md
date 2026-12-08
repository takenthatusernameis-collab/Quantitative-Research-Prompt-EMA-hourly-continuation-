# EMA Hourly Continuation — POND/USDT P34_100

**Symbol:** POND/USDT  |  **P_fast:** 34  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 429 |
| net_profit_factor | 0.4523 |
| net_win_rate | 0.3800 |
| gross_profit_factor | 0.7694 |
| gross_win_rate | 0.3916 |
| sharpe_ratio | -7.5327 |
| sortino_ratio | -2.9729 |
| max_drawdown | 0.8653 |
| cagr | -0.7612 |
| net_avg_win | 43.5362 |
| net_avg_loss | -58.9841 |
| avg_hold_time_bars | 8.2401 |
| exposure | 0.2946 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

# EMA Hourly Continuation — MAVIA/USDT P89_100

**Symbol:** MAVIA/USDT  |  **P_fast:** 89  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 366 |
| net_profit_factor | 0.2686 |
| net_win_rate | 0.3661 |
| gross_profit_factor | 0.7303 |
| gross_win_rate | 0.4016 |
| sharpe_ratio | -10.0612 |
| sortino_ratio | -3.8195 |
| max_drawdown | 0.9302 |
| cagr | -0.8568 |
| net_avg_win | 25.4882 |
| net_avg_loss | -54.8168 |
| avg_hold_time_bars | 2.3497 |
| exposure | 0.0717 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

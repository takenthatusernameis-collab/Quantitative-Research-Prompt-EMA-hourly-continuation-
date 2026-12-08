# EMA Hourly Continuation — MAVIA/USDT P34_55

**Symbol:** MAVIA/USDT  |  **P_fast:** 34  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 548 |
| net_profit_factor | 0.4279 |
| net_win_rate | 0.4288 |
| gross_profit_factor | 0.8417 |
| gross_win_rate | 0.4434 |
| sharpe_ratio | -8.7788 |
| sortino_ratio | -3.9576 |
| max_drawdown | 0.9329 |
| cagr | -0.8582 |
| net_avg_win | 29.6363 |
| net_avg_loss | -51.9992 |
| avg_hold_time_bars | 3.7865 |
| exposure | 0.1729 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

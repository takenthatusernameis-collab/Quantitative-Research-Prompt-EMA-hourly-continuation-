# EMA Hourly Continuation — MAPO/USDT P20_50

**Symbol:** MAPO/USDT  |  **P_fast:** 20  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 476 |
| net_profit_factor | 0.1731 |
| net_win_rate | 0.3046 |
| gross_profit_factor | 0.7647 |
| gross_win_rate | 0.3592 |
| sharpe_ratio | -14.3598 |
| sortino_ratio | -6.3342 |
| max_drawdown | 0.9924 |
| cagr | -0.9715 |
| net_avg_win | 14.3264 |
| net_avg_loss | -36.2561 |
| avg_hold_time_bars | 7.1597 |
| exposure | 0.2840 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

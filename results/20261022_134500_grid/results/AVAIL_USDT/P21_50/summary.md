# EMA Hourly Continuation — AVAIL/USDT P21_50

**Symbol:** AVAIL/USDT  |  **P_fast:** 21  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 562 |
| net_profit_factor | 0.3394 |
| net_win_rate | 0.3915 |
| gross_profit_factor | 0.7204 |
| gross_win_rate | 0.4199 |
| sharpe_ratio | -10.4789 |
| sortino_ratio | -4.7841 |
| max_drawdown | 0.9619 |
| cagr | -0.9080 |
| net_avg_win | 22.4632 |
| net_avg_loss | -42.5764 |
| avg_hold_time_bars | 5.0641 |
| exposure | 0.2372 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

# EMA Hourly Continuation — HEART/USDT P26_50

**Symbol:** HEART/USDT  |  **P_fast:** 26  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 733 |
| net_profit_factor | 0.4460 |
| net_win_rate | 0.4093 |
| gross_profit_factor | 0.7708 |
| gross_win_rate | 0.4229 |
| sharpe_ratio | -7.6252 |
| sortino_ratio | -2.9034 |
| max_drawdown | 0.9755 |
| cagr | -0.7704 |
| net_avg_win | 26.1642 |
| net_avg_loss | -40.6483 |
| avg_hold_time_bars | 4.6235 |
| exposure | 0.1540 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

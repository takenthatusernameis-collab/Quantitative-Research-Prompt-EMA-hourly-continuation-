# EMA Hourly Continuation — WILD/USDT P20_50

**Symbol:** WILD/USDT  |  **P_fast:** 20  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 492 |
| net_profit_factor | 0.5015 |
| net_win_rate | 0.4146 |
| gross_profit_factor | 0.7932 |
| gross_win_rate | 0.4207 |
| sharpe_ratio | -7.0126 |
| sortino_ratio | -2.9582 |
| max_drawdown | 0.8586 |
| cagr | -0.7573 |
| net_avg_win | 42.2218 |
| net_avg_loss | -59.6372 |
| avg_hold_time_bars | 6.1240 |
| exposure | 0.2511 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

# EMA Hourly Continuation — NATIX/USDT P34_100

**Symbol:** NATIX/USDT  |  **P_fast:** 34  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 342 |
| net_profit_factor | 0.3252 |
| net_win_rate | 0.3392 |
| gross_profit_factor | 0.5659 |
| gross_win_rate | 0.3480 |
| sharpe_ratio | -7.9983 |
| sortino_ratio | -2.8178 |
| max_drawdown | 0.8498 |
| cagr | -0.7471 |
| net_avg_win | 35.2302 |
| net_avg_loss | -55.5980 |
| avg_hold_time_bars | 9.3830 |
| exposure | 0.2674 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

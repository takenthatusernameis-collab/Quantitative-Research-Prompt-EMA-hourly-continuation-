# EMA Hourly Continuation — QTUM/USDT P26_100

**Symbol:** QTUM/USDT  |  **P_fast:** 26  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 290 |
| net_profit_factor | 0.4919 |
| net_win_rate | 0.4379 |
| gross_profit_factor | 0.8172 |
| gross_win_rate | 0.4448 |
| sharpe_ratio | -5.0514 |
| sortino_ratio | -1.6400 |
| max_drawdown | 0.6741 |
| cagr | -0.5481 |
| net_avg_win | 50.5480 |
| net_avg_loss | -80.0677 |
| avg_hold_time_bars | 17.5759 |
| exposure | 0.4248 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

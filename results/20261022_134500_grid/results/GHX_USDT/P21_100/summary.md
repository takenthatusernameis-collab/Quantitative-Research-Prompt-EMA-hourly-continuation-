# EMA Hourly Continuation — GHX/USDT P21_100

**Symbol:** GHX/USDT  |  **P_fast:** 21  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 432 |
| net_profit_factor | 0.3075 |
| net_win_rate | 0.3634 |
| gross_profit_factor | 0.5521 |
| gross_win_rate | 0.3773 |
| sharpe_ratio | -8.8209 |
| sortino_ratio | -3.4926 |
| max_drawdown | 0.9096 |
| cagr | -0.8243 |
| net_avg_win | 25.6757 |
| net_avg_loss | -47.6642 |
| avg_hold_time_bars | 9.6366 |
| exposure | 0.3469 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

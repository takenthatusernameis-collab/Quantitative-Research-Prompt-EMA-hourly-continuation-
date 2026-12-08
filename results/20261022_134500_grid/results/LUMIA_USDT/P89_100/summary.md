# EMA Hourly Continuation — LUMIA/USDT P89_100

**Symbol:** LUMIA/USDT  |  **P_fast:** 89  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 333 |
| net_profit_factor | 0.3190 |
| net_win_rate | 0.3754 |
| gross_profit_factor | 0.7384 |
| gross_win_rate | 0.4024 |
| sharpe_ratio | -8.6684 |
| sortino_ratio | -3.0730 |
| max_drawdown | 0.8848 |
| cagr | -0.7865 |
| net_avg_win | 33.0280 |
| net_avg_loss | -62.2263 |
| avg_hold_time_bars | 3.3544 |
| exposure | 0.0923 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

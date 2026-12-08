# EMA Hourly Continuation — AGI/USDT P21_100

**Symbol:** AGI/USDT  |  **P_fast:** 21  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 298 |
| net_profit_factor | 0.5855 |
| net_win_rate | 0.4497 |
| gross_profit_factor | 0.8318 |
| gross_win_rate | 0.4564 |
| sharpe_ratio | -3.7500 |
| sortino_ratio | -1.2376 |
| max_drawdown | 0.5583 |
| cagr | -0.4387 |
| net_avg_win | 57.6179 |
| net_avg_loss | -80.4093 |
| avg_hold_time_bars | 19.2349 |
| exposure | 0.4777 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

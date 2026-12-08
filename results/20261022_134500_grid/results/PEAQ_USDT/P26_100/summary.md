# EMA Hourly Continuation — PEAQ/USDT P26_100

**Symbol:** PEAQ/USDT  |  **P_fast:** 26  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 338 |
| net_profit_factor | 0.6624 |
| net_win_rate | 0.4970 |
| gross_profit_factor | 0.9618 |
| gross_win_rate | 0.5030 |
| sharpe_ratio | -2.7955 |
| sortino_ratio | -0.9802 |
| max_drawdown | 0.5209 |
| cagr | -0.3752 |
| net_avg_win | 55.4661 |
| net_avg_loss | -82.7523 |
| avg_hold_time_bars | 11.2870 |
| exposure | 0.3179 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

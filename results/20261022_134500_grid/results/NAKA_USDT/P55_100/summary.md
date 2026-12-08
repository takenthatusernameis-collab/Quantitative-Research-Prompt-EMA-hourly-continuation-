# EMA Hourly Continuation — NAKA/USDT P55_100

**Symbol:** NAKA/USDT  |  **P_fast:** 55  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 306 |
| net_profit_factor | 0.4940 |
| net_win_rate | 0.4444 |
| gross_profit_factor | 0.9776 |
| gross_win_rate | 0.4804 |
| sharpe_ratio | -6.0191 |
| sortino_ratio | -1.9615 |
| max_drawdown | 0.7730 |
| cagr | -0.6462 |
| net_avg_win | 54.4891 |
| net_avg_loss | -88.2441 |
| avg_hold_time_bars | 6.0882 |
| exposure | 0.1552 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

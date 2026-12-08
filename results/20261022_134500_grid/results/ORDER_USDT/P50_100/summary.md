# EMA Hourly Continuation — ORDER/USDT P50_100

**Symbol:** ORDER/USDT  |  **P_fast:** 50  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 331 |
| net_profit_factor | 0.5403 |
| net_win_rate | 0.4592 |
| gross_profit_factor | 0.9222 |
| gross_win_rate | 0.4713 |
| sharpe_ratio | -4.8662 |
| sortino_ratio | -1.7107 |
| max_drawdown | 0.6736 |
| cagr | -0.5492 |
| net_avg_win | 51.3521 |
| net_avg_loss | -80.7124 |
| avg_hold_time_bars | 7.5619 |
| exposure | 0.2086 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

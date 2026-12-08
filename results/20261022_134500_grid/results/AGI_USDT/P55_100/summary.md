# EMA Hourly Continuation — AGI/USDT P55_100

**Symbol:** AGI/USDT  |  **P_fast:** 55  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 296 |
| net_profit_factor | 0.5282 |
| net_win_rate | 0.4628 |
| gross_profit_factor | 0.9141 |
| gross_win_rate | 0.4696 |
| sharpe_ratio | -4.5307 |
| sortino_ratio | -1.4953 |
| max_drawdown | 0.6274 |
| cagr | -0.5074 |
| net_avg_win | 50.7395 |
| net_avg_loss | -82.7637 |
| avg_hold_time_bars | 6.9459 |
| exposure | 0.1713 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

# EMA Hourly Continuation — GODS/USDT P12_100

**Symbol:** GODS/USDT  |  **P_fast:** 12  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 369 |
| net_profit_factor | 0.5080 |
| net_win_rate | 0.4363 |
| gross_profit_factor | 0.8065 |
| gross_win_rate | 0.4634 |
| sharpe_ratio | -5.0752 |
| sortino_ratio | -1.8568 |
| max_drawdown | 0.7029 |
| cagr | -0.5878 |
| net_avg_win | 45.0806 |
| net_avg_loss | -68.6886 |
| avg_hold_time_bars | 15.3198 |
| exposure | 0.4711 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

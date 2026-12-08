# EMA Hourly Continuation — TOSHI/USDT P26_100

**Symbol:** TOSHI/USDT  |  **P_fast:** 26  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 379 |
| net_profit_factor | 0.6290 |
| net_win_rate | 0.4776 |
| gross_profit_factor | 0.9593 |
| gross_win_rate | 0.4855 |
| sharpe_ratio | -4.2128 |
| sortino_ratio | -1.5524 |
| max_drawdown | 0.6599 |
| cagr | -0.5297 |
| net_avg_win | 60.6150 |
| net_avg_loss | -88.0964 |
| avg_hold_time_bars | 10.9288 |
| exposure | 0.3423 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

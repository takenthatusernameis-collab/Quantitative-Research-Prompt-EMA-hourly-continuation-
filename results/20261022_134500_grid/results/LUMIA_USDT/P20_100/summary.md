# EMA Hourly Continuation — LUMIA/USDT P20_100

**Symbol:** LUMIA/USDT  |  **P_fast:** 20  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 393 |
| net_profit_factor | 0.5848 |
| net_win_rate | 0.4809 |
| gross_profit_factor | 0.9209 |
| gross_win_rate | 0.4911 |
| sharpe_ratio | -3.9915 |
| sortino_ratio | -1.4871 |
| max_drawdown | 0.6573 |
| cagr | -0.5154 |
| net_avg_win | 47.1270 |
| net_avg_loss | -74.6581 |
| avg_hold_time_bars | 13.7354 |
| exposure | 0.4462 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

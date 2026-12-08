# EMA Hourly Continuation — FORT/USDT P20_144

**Symbol:** FORT/USDT  |  **P_fast:** 20  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 364 |
| net_profit_factor | 0.5325 |
| net_win_rate | 0.4341 |
| gross_profit_factor | 0.7878 |
| gross_win_rate | 0.4396 |
| sharpe_ratio | -4.9433 |
| sortino_ratio | -1.7824 |
| max_drawdown | 0.6996 |
| cagr | -0.5739 |
| net_avg_win | 49.8810 |
| net_avg_loss | -71.8528 |
| avg_hold_time_bars | 14.5000 |
| exposure | 0.4363 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

# EMA Hourly Continuation — PRCL/USDT P89_100

**Symbol:** PRCL/USDT  |  **P_fast:** 89  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 422 |
| net_profit_factor | 0.3431 |
| net_win_rate | 0.3602 |
| gross_profit_factor | 0.7855 |
| gross_win_rate | 0.4005 |
| sharpe_ratio | -10.6266 |
| sortino_ratio | -4.2030 |
| max_drawdown | 0.9544 |
| cagr | -0.8913 |
| net_avg_win | 32.7637 |
| net_avg_loss | -53.7536 |
| avg_hold_time_bars | 2.3934 |
| exposure | 0.0835 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

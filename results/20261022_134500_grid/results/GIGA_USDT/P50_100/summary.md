# EMA Hourly Continuation — GIGA/USDT P50_100

**Symbol:** GIGA/USDT  |  **P_fast:** 50  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 360 |
| net_profit_factor | 0.4792 |
| net_win_rate | 0.3972 |
| gross_profit_factor | 0.7504 |
| gross_win_rate | 0.4028 |
| sharpe_ratio | -6.5471 |
| sortino_ratio | -2.3616 |
| max_drawdown | 0.7921 |
| cagr | -0.6793 |
| net_avg_win | 50.9712 |
| net_avg_loss | -70.0897 |
| avg_hold_time_bars | 5.8694 |
| exposure | 0.1746 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

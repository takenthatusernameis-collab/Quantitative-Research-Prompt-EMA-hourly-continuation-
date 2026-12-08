# EMA Hourly Continuation — GIGA/USDT P34_100

**Symbol:** GIGA/USDT  |  **P_fast:** 34  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 374 |
| net_profit_factor | 0.5024 |
| net_win_rate | 0.3984 |
| gross_profit_factor | 0.7338 |
| gross_win_rate | 0.4037 |
| sharpe_ratio | -6.1804 |
| sortino_ratio | -2.2681 |
| max_drawdown | 0.7744 |
| cagr | -0.6598 |
| net_avg_win | 52.4658 |
| net_avg_loss | -69.1607 |
| avg_hold_time_bars | 9.1578 |
| exposure | 0.2831 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

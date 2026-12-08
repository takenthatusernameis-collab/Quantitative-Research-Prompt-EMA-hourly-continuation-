# EMA Hourly Continuation — FORT/USDT P55_100

**Symbol:** FORT/USDT  |  **P_fast:** 55  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 358 |
| net_profit_factor | 0.3802 |
| net_win_rate | 0.3883 |
| gross_profit_factor | 0.6920 |
| gross_win_rate | 0.3966 |
| sharpe_ratio | -7.3333 |
| sortino_ratio | -2.6508 |
| max_drawdown | 0.8313 |
| cagr | -0.7218 |
| net_avg_win | 36.5833 |
| net_avg_loss | -61.0789 |
| avg_hold_time_bars | 6.7458 |
| exposure | 0.1996 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

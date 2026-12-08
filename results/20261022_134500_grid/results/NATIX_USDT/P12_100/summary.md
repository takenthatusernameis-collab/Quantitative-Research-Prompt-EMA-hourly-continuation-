# EMA Hourly Continuation — NATIX/USDT P12_100

**Symbol:** NATIX/USDT  |  **P_fast:** 12  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 432 |
| net_profit_factor | 0.4820 |
| net_win_rate | 0.4120 |
| gross_profit_factor | 0.7458 |
| gross_win_rate | 0.4144 |
| sharpe_ratio | -6.2044 |
| sortino_ratio | -2.4407 |
| max_drawdown | 0.8074 |
| cagr | -0.6930 |
| net_avg_win | 41.9101 |
| net_avg_loss | -60.9311 |
| avg_hold_time_bars | 13.4190 |
| exposure | 0.4831 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

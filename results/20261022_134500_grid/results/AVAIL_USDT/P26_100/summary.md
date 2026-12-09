# EMA Hourly Continuation — AVAIL/USDT P26_100

**Symbol:** AVAIL/USDT  |  **P_fast:** 26  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 413 |
| net_profit_factor | 0.3585 |
| net_win_rate | 0.3801 |
| gross_profit_factor | 0.6095 |
| gross_win_rate | 0.4019 |
| sharpe_ratio | -8.2021 |
| sortino_ratio | -3.1717 |
| max_drawdown | 0.8941 |
| cagr | -0.7936 |
| net_avg_win | 31.4960 |
| net_avg_loss | -53.8795 |
| avg_hold_time_bars | 10.3971 |
| exposure | 0.3578 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

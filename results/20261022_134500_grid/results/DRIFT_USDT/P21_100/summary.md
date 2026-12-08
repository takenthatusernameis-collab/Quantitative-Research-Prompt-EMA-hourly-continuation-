# EMA Hourly Continuation — DRIFT/USDT P21_100

**Symbol:** DRIFT/USDT  |  **P_fast:** 21  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 327 |
| net_profit_factor | 0.5997 |
| net_win_rate | 0.4404 |
| gross_profit_factor | 0.8443 |
| gross_win_rate | 0.4495 |
| sharpe_ratio | -4.2915 |
| sortino_ratio | -1.4832 |
| max_drawdown | 0.6458 |
| cagr | -0.5061 |
| net_avg_win | 64.4569 |
| net_avg_loss | -84.5746 |
| avg_hold_time_bars | 14.9450 |
| exposure | 0.4073 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

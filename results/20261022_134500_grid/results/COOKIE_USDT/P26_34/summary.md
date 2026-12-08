# EMA Hourly Continuation — COOKIE/USDT P26_34

**Symbol:** COOKIE/USDT  |  **P_fast:** 26  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 555 |
| net_profit_factor | 0.2889 |
| net_win_rate | 0.3712 |
| gross_profit_factor | 0.7519 |
| gross_win_rate | 0.4234 |
| sharpe_ratio | -12.0866 |
| sortino_ratio | -5.5292 |
| max_drawdown | 0.9804 |
| cagr | -0.9425 |
| net_avg_win | 19.3277 |
| net_avg_loss | -39.4887 |
| avg_hold_time_bars | 2.4360 |
| exposure | 0.1127 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

# EMA Hourly Continuation — LUMIA/USDT P21_100

**Symbol:** LUMIA/USDT  |  **P_fast:** 21  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 307 |
| net_profit_factor | 0.5785 |
| net_win_rate | 0.4691 |
| gross_profit_factor | 0.8828 |
| gross_win_rate | 0.4756 |
| sharpe_ratio | -3.8032 |
| sortino_ratio | -1.2518 |
| max_drawdown | 0.6037 |
| cagr | -0.4590 |
| net_avg_win | 54.5062 |
| net_avg_loss | -83.2398 |
| avg_hold_time_bars | 21.5147 |
| exposure | 0.5459 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

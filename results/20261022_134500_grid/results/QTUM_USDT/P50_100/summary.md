# EMA Hourly Continuation — QTUM/USDT P50_100

**Symbol:** QTUM/USDT  |  **P_fast:** 50  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 279 |
| net_profit_factor | 0.4631 |
| net_win_rate | 0.4480 |
| gross_profit_factor | 0.8910 |
| gross_win_rate | 0.4659 |
| sharpe_ratio | -5.3243 |
| sortino_ratio | -1.7108 |
| max_drawdown | 0.6832 |
| cagr | -0.5621 |
| net_avg_win | 46.7325 |
| net_avg_loss | -81.9133 |
| avg_hold_time_bars | 10.5018 |
| exposure | 0.2442 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

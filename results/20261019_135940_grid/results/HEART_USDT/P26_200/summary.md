# EMA Hourly Continuation — HEART/USDT P26_200

**Symbol:** HEART/USDT  |  **P_fast:** 26  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 345 |
| net_profit_factor | 0.6751 |
| net_win_rate | 0.4725 |
| gross_profit_factor | 0.8776 |
| gross_win_rate | 0.4754 |
| sharpe_ratio | -2.1146 |
| sortino_ratio | -0.5504 |
| max_drawdown | 0.5148 |
| cagr | -0.2312 |
| net_avg_win | 61.6089 |
| net_avg_loss | -81.7361 |
| avg_hold_time_bars | 31.5594 |
| exposure | 0.4949 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

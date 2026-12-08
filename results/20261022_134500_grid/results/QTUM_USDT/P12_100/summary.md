# EMA Hourly Continuation — QTUM/USDT P12_100

**Symbol:** QTUM/USDT  |  **P_fast:** 12  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 239 |
| net_profit_factor | 0.6558 |
| net_win_rate | 0.4895 |
| gross_profit_factor | 1.0351 |
| gross_win_rate | 0.5063 |
| sharpe_ratio | -2.7110 |
| sortino_ratio | -0.7918 |
| max_drawdown | 0.4374 |
| cagr | -0.3187 |
| net_avg_win | 66.5870 |
| net_avg_loss | -97.3726 |
| avg_hold_time_bars | 33.6276 |
| exposure | 0.6697 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

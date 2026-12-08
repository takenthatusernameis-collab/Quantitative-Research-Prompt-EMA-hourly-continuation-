# EMA Hourly Continuation — XAVA/USDT P26_100

**Symbol:** XAVA/USDT  |  **P_fast:** 26  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 265 |
| net_profit_factor | 0.3199 |
| net_win_rate | 0.4038 |
| gross_profit_factor | 0.7100 |
| gross_win_rate | 0.4264 |
| sharpe_ratio | -6.9433 |
| sortino_ratio | -2.1369 |
| max_drawdown | 0.8063 |
| cagr | -0.6844 |
| net_avg_win | 34.9071 |
| net_avg_loss | -73.8919 |
| avg_hold_time_bars | 17.0340 |
| exposure | 0.3762 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

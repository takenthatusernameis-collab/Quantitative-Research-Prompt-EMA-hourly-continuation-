# EMA Hourly Continuation — FORT/USDT P55_200

**Symbol:** FORT/USDT  |  **P_fast:** 55  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 279 |
| net_profit_factor | 0.5483 |
| net_win_rate | 0.4337 |
| gross_profit_factor | 0.7897 |
| gross_win_rate | 0.4373 |
| sharpe_ratio | -4.2357 |
| sortino_ratio | -1.3506 |
| max_drawdown | 0.5861 |
| cagr | -0.4667 |
| net_avg_win | 58.1998 |
| net_avg_loss | -81.2958 |
| avg_hold_time_bars | 14.1900 |
| exposure | 0.3273 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

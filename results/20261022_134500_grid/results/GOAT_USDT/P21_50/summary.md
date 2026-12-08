# EMA Hourly Continuation — GOAT/USDT P21_50

**Symbol:** GOAT/USDT  |  **P_fast:** 21  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 554 |
| net_profit_factor | 0.3918 |
| net_win_rate | 0.4007 |
| gross_profit_factor | 0.6780 |
| gross_win_rate | 0.4188 |
| sharpe_ratio | -8.8263 |
| sortino_ratio | -3.9656 |
| max_drawdown | 0.9326 |
| cagr | -0.8544 |
| net_avg_win | 26.9925 |
| net_avg_loss | -46.0659 |
| avg_hold_time_bars | 5.0451 |
| exposure | 0.2310 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

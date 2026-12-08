# EMA Hourly Continuation — ORAI/USDT P21_55

**Symbol:** ORAI/USDT  |  **P_fast:** 21  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 565 |
| net_profit_factor | 0.5879 |
| net_win_rate | 0.4460 |
| gross_profit_factor | 0.9140 |
| gross_win_rate | 0.4513 |
| sharpe_ratio | -6.1513 |
| sortino_ratio | -2.7870 |
| max_drawdown | 0.8400 |
| cagr | -0.7363 |
| net_avg_win | 47.4911 |
| net_avg_loss | -65.0369 |
| avg_hold_time_bars | 5.3186 |
| exposure | 0.2504 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

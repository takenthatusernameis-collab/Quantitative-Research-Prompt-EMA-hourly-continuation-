# EMA Hourly Continuation — ZEUS/USDT P21_55

**Symbol:** ZEUS/USDT  |  **P_fast:** 21  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 741 |
| net_profit_factor | 0.5186 |
| net_win_rate | 0.3644 |
| gross_profit_factor | 0.8098 |
| gross_win_rate | 0.3765 |
| sharpe_ratio | -10.9235 |
| sortino_ratio | -5.6668 |
| max_drawdown | 0.9777 |
| cagr | -0.9365 |
| net_avg_win | 38.9868 |
| net_avg_loss | -43.0942 |
| avg_hold_time_bars | 3.7341 |
| exposure | 0.2306 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

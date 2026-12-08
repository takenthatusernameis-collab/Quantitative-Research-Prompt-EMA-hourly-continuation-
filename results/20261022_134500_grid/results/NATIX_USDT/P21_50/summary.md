# EMA Hourly Continuation — NATIX/USDT P21_50

**Symbol:** NATIX/USDT  |  **P_fast:** 21  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 500 |
| net_profit_factor | 0.3198 |
| net_win_rate | 0.3540 |
| gross_profit_factor | 0.7426 |
| gross_win_rate | 0.3720 |
| sharpe_ratio | -10.2421 |
| sortino_ratio | -4.3766 |
| max_drawdown | 0.9530 |
| cagr | -0.8902 |
| net_avg_win | 25.2765 |
| net_avg_loss | -43.3081 |
| avg_hold_time_bars | 5.3460 |
| exposure | 0.2228 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

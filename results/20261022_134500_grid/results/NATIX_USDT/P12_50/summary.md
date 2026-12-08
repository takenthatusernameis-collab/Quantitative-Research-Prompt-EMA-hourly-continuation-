# EMA Hourly Continuation — NATIX/USDT P12_50

**Symbol:** NATIX/USDT  |  **P_fast:** 12  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 563 |
| net_profit_factor | 0.3648 |
| net_win_rate | 0.3730 |
| gross_profit_factor | 0.6893 |
| gross_win_rate | 0.3819 |
| sharpe_ratio | -9.4731 |
| sortino_ratio | -4.2923 |
| max_drawdown | 0.9445 |
| cagr | -0.8778 |
| net_avg_win | 25.8121 |
| net_avg_loss | -42.0932 |
| avg_hold_time_bars | 7.3801 |
| exposure | 0.3463 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

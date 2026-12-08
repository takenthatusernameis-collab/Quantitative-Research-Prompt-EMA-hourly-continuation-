# EMA Hourly Continuation — NATIX/USDT P21_26

**Symbol:** NATIX/USDT  |  **P_fast:** 21  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 598 |
| net_profit_factor | 0.1036 |
| net_win_rate | 0.2441 |
| gross_profit_factor | 0.5037 |
| gross_win_rate | 0.2826 |
| sharpe_ratio | -17.5739 |
| sortino_ratio | -8.7391 |
| max_drawdown | 0.9987 |
| cagr | -0.9923 |
| net_avg_win | 7.9079 |
| net_avg_loss | -24.6503 |
| avg_hold_time_bars | 2.5786 |
| exposure | 0.1285 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

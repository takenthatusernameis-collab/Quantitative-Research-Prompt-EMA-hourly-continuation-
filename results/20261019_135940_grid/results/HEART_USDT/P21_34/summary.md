# EMA Hourly Continuation — HEART/USDT P21_34

**Symbol:** HEART/USDT  |  **P_fast:** 21  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 891 |
| net_profit_factor | 0.3636 |
| net_win_rate | 0.3793 |
| gross_profit_factor | 0.7344 |
| gross_win_rate | 0.3984 |
| sharpe_ratio | -10.3400 |
| sortino_ratio | -4.3789 |
| max_drawdown | 0.9969 |
| cagr | -0.8983 |
| net_avg_win | 16.8473 |
| net_avg_loss | -28.3223 |
| avg_hold_time_bars | 3.3120 |
| exposure | 0.1341 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

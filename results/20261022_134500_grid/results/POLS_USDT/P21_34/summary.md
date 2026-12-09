# EMA Hourly Continuation — POLS/USDT P21_34

**Symbol:** POLS/USDT  |  **P_fast:** 21  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 692 |
| net_profit_factor | 0.3004 |
| net_win_rate | 0.2977 |
| gross_profit_factor | 0.6844 |
| gross_win_rate | 0.3208 |
| sharpe_ratio | -15.4164 |
| sortino_ratio | -7.9391 |
| max_drawdown | 0.9956 |
| cagr | -0.9807 |
| net_avg_win | 20.7479 |
| net_avg_loss | -29.2783 |
| avg_hold_time_bars | 4.4769 |
| exposure | 0.2582 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

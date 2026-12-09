# EMA Hourly Continuation — POLS/USDT P26_50

**Symbol:** POLS/USDT  |  **P_fast:** 26  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 622 |
| net_profit_factor | 0.2919 |
| net_win_rate | 0.2958 |
| gross_profit_factor | 0.5972 |
| gross_win_rate | 0.3199 |
| sharpe_ratio | -13.8728 |
| sortino_ratio | -6.6879 |
| max_drawdown | 0.9895 |
| cagr | -0.9635 |
| net_avg_win | 22.1582 |
| net_avg_loss | -31.8942 |
| avg_hold_time_bars | 4.5756 |
| exposure | 0.2372 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

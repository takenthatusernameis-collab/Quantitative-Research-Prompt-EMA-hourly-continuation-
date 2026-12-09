# EMA Hourly Continuation — BRISE/USDT P20_34

**Symbol:** BRISE/USDT  |  **P_fast:** 20  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 681 |
| net_profit_factor | 0.2090 |
| net_win_rate | 0.2526 |
| gross_profit_factor | 0.3913 |
| gross_win_rate | 0.2540 |
| sharpe_ratio | -16.1022 |
| sortino_ratio | -8.2621 |
| max_drawdown | 0.9953 |
| cagr | -0.9799 |
| net_avg_win | 15.2850 |
| net_avg_loss | -24.7182 |
| avg_hold_time_bars | 2.4523 |
| exposure | 0.1392 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

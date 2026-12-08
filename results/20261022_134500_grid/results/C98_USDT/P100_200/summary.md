# EMA Hourly Continuation — C98/USDT P100_200

**Symbol:** C98/USDT  |  **P_fast:** 100  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 228 |
| net_profit_factor | 0.5508 |
| net_win_rate | 0.4561 |
| gross_profit_factor | 0.8352 |
| gross_win_rate | 0.4605 |
| sharpe_ratio | -3.5098 |
| sortino_ratio | -1.0192 |
| max_drawdown | 0.5006 |
| cagr | -0.3768 |
| net_avg_win | 56.2153 |
| net_avg_loss | -85.5936 |
| avg_hold_time_bars | 9.0263 |
| exposure | 0.1715 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

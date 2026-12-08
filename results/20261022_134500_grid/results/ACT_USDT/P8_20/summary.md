# EMA Hourly Continuation — ACT/USDT P8_20

**Symbol:** ACT/USDT  |  **P_fast:** 8  |  **P_slow:** 20

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 658 |
| net_profit_factor | 0.4582 |
| net_win_rate | 0.4134 |
| gross_profit_factor | 0.7844 |
| gross_win_rate | 0.4225 |
| sharpe_ratio | -8.6810 |
| sortino_ratio | -4.2505 |
| max_drawdown | 0.9388 |
| cagr | -0.8682 |
| net_avg_win | 29.1548 |
| net_avg_loss | -44.8378 |
| avg_hold_time_bars | 5.1125 |
| exposure | 0.2803 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

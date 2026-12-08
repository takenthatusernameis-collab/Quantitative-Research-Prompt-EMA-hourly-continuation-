# EMA Hourly Continuation — ACT/USDT P20_26

**Symbol:** ACT/USDT  |  **P_fast:** 20  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 497 |
| net_profit_factor | 0.3831 |
| net_win_rate | 0.4004 |
| gross_profit_factor | 0.8290 |
| gross_win_rate | 0.4286 |
| sharpe_ratio | -8.9098 |
| sortino_ratio | -3.8173 |
| max_drawdown | 0.9222 |
| cagr | -0.8439 |
| net_avg_win | 28.7564 |
| net_avg_loss | -50.1243 |
| avg_hold_time_bars | 4.4085 |
| exposure | 0.1826 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

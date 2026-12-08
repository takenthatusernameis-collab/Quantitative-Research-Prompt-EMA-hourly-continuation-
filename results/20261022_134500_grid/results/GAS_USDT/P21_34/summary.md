# EMA Hourly Continuation — GAS/USDT P21_34

**Symbol:** GAS/USDT  |  **P_fast:** 21  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 594 |
| net_profit_factor | 0.2459 |
| net_win_rate | 0.3653 |
| gross_profit_factor | 0.7392 |
| gross_win_rate | 0.4141 |
| sharpe_ratio | -12.7352 |
| sortino_ratio | -6.0855 |
| max_drawdown | 0.9850 |
| cagr | -0.9528 |
| net_avg_win | 14.7967 |
| net_avg_loss | -34.6374 |
| avg_hold_time_bars | 3.7003 |
| exposure | 0.1832 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

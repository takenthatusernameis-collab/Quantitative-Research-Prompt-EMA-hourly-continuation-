# EMA Hourly Continuation — COW/USDT P21_50

**Symbol:** COW/USDT  |  **P_fast:** 21  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 468 |
| net_profit_factor | 0.4022 |
| net_win_rate | 0.4316 |
| gross_profit_factor | 0.7770 |
| gross_win_rate | 0.4594 |
| sharpe_ratio | -7.2480 |
| sortino_ratio | -2.9847 |
| max_drawdown | 0.8704 |
| cagr | -0.7677 |
| net_avg_win | 28.8656 |
| net_avg_loss | -54.5060 |
| avg_hold_time_bars | 7.1624 |
| exposure | 0.2771 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

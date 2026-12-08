# EMA Hourly Continuation — ELA/USDT P21_26

**Symbol:** ELA/USDT  |  **P_fast:** 21  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 692 |
| net_profit_factor | 0.1772 |
| net_win_rate | 0.2832 |
| gross_profit_factor | 0.4976 |
| gross_win_rate | 0.3483 |
| sharpe_ratio | -17.0442 |
| sortino_ratio | -8.9285 |
| max_drawdown | 0.9985 |
| cagr | -0.9914 |
| net_avg_win | 10.9697 |
| net_avg_loss | -24.4660 |
| avg_hold_time_bars | 2.5145 |
| exposure | 0.1450 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

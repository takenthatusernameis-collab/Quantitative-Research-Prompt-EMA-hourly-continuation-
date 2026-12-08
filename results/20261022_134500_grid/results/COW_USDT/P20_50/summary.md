# EMA Hourly Continuation — COW/USDT P20_50

**Symbol:** COW/USDT  |  **P_fast:** 20  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 476 |
| net_profit_factor | 0.4163 |
| net_win_rate | 0.4412 |
| gross_profit_factor | 0.7835 |
| gross_win_rate | 0.4643 |
| sharpe_ratio | -6.9210 |
| sortino_ratio | -2.8699 |
| max_drawdown | 0.8590 |
| cagr | -0.7540 |
| net_avg_win | 29.0662 |
| net_avg_loss | -55.1184 |
| avg_hold_time_bars | 7.3824 |
| exposure | 0.2905 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

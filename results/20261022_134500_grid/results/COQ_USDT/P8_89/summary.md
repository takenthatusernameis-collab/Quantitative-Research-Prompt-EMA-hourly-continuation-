# EMA Hourly Continuation — COQ/USDT P8_89

**Symbol:** COQ/USDT  |  **P_fast:** 8  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 532 |
| net_profit_factor | 0.4832 |
| net_win_rate | 0.3722 |
| gross_profit_factor | 0.6739 |
| gross_win_rate | 0.3722 |
| sharpe_ratio | -8.1878 |
| sortino_ratio | -3.5728 |
| max_drawdown | 0.9083 |
| cagr | -0.8239 |
| net_avg_win | 42.8407 |
| net_avg_loss | -52.5629 |
| avg_hold_time_bars | 13.7613 |
| exposure | 0.6101 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

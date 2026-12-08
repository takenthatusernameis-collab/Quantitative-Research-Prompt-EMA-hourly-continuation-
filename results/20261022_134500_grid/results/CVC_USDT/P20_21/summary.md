# EMA Hourly Continuation — CVC/USDT P20_21

**Symbol:** CVC/USDT  |  **P_fast:** 20  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 470 |
| net_profit_factor | 0.2110 |
| net_win_rate | 0.3574 |
| gross_profit_factor | 0.8912 |
| gross_win_rate | 0.4468 |
| sharpe_ratio | -12.6540 |
| sortino_ratio | -5.4715 |
| max_drawdown | 0.9837 |
| cagr | -0.9506 |
| net_avg_win | 15.6638 |
| net_avg_loss | -41.2880 |
| avg_hold_time_bars | 4.0553 |
| exposure | 0.1588 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

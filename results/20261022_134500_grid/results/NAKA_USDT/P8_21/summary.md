# EMA Hourly Continuation — NAKA/USDT P8_21

**Symbol:** NAKA/USDT  |  **P_fast:** 8  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 761 |
| net_profit_factor | 0.3211 |
| net_win_rate | 0.3929 |
| gross_profit_factor | 0.7053 |
| gross_win_rate | 0.4363 |
| sharpe_ratio | -12.7097 |
| sortino_ratio | -6.6704 |
| max_drawdown | 0.9925 |
| cagr | -0.9719 |
| net_avg_win | 15.6970 |
| net_avg_loss | -31.6414 |
| avg_hold_time_bars | 3.7792 |
| exposure | 0.2397 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

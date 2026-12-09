# EMA Hourly Continuation — TOKEN/USDT P12_55

**Symbol:** TOKEN/USDT  |  **P_fast:** 12  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 521 |
| net_profit_factor | 0.4928 |
| net_win_rate | 0.4491 |
| gross_profit_factor | 0.8449 |
| gross_win_rate | 0.4587 |
| sharpe_ratio | -6.6765 |
| sortino_ratio | -2.9114 |
| max_drawdown | 0.8553 |
| cagr | -0.7556 |
| net_avg_win | 35.4981 |
| net_avg_loss | -58.7269 |
| avg_hold_time_bars | 8.9328 |
| exposure | 0.3878 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

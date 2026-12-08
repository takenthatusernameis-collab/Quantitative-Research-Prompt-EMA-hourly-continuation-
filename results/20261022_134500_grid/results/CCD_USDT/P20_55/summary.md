# EMA Hourly Continuation — CCD/USDT P20_55

**Symbol:** CCD/USDT  |  **P_fast:** 20  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 768 |
| net_profit_factor | 0.2561 |
| net_win_rate | 0.4167 |
| gross_profit_factor | 0.8042 |
| gross_win_rate | 0.4453 |
| sharpe_ratio | -8.0463 |
| sortino_ratio | -3.0894 |
| max_drawdown | 0.9844 |
| cagr | -0.8073 |
| net_avg_win | 10.5882 |
| net_avg_loss | -29.5341 |
| avg_hold_time_bars | 7.1589 |
| exposure | 0.2488 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

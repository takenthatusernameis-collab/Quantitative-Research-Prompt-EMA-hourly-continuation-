# EMA Hourly Continuation — SPA/USDT P20_55

**Symbol:** SPA/USDT  |  **P_fast:** 20  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 489 |
| net_profit_factor | 0.3225 |
| net_win_rate | 0.3783 |
| gross_profit_factor | 0.6701 |
| gross_win_rate | 0.4049 |
| sharpe_ratio | -9.4686 |
| sortino_ratio | -4.0385 |
| max_drawdown | 0.9334 |
| cagr | -0.8599 |
| net_avg_win | 23.9900 |
| net_avg_loss | -45.2651 |
| avg_hold_time_bars | 6.5706 |
| exposure | 0.2677 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

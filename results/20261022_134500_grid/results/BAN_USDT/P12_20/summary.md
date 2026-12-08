# EMA Hourly Continuation — BAN/USDT P12_20

**Symbol:** BAN/USDT  |  **P_fast:** 12  |  **P_slow:** 20

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 781 |
| net_profit_factor | 0.3267 |
| net_win_rate | 0.3636 |
| gross_profit_factor | 0.7918 |
| gross_win_rate | 0.4225 |
| sharpe_ratio | -14.3549 |
| sortino_ratio | -7.7642 |
| max_drawdown | 0.9959 |
| cagr | -0.9819 |
| net_avg_win | 17.0116 |
| net_avg_loss | -29.7592 |
| avg_hold_time_bars | 2.8374 |
| exposure | 0.1847 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

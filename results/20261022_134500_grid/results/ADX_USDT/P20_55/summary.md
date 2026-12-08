# EMA Hourly Continuation — ADX/USDT P20_55

**Symbol:** ADX/USDT  |  **P_fast:** 20  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 424 |
| net_profit_factor | 0.4471 |
| net_win_rate | 0.4717 |
| gross_profit_factor | 1.0054 |
| gross_win_rate | 0.5000 |
| sharpe_ratio | -6.5093 |
| sortino_ratio | -2.5895 |
| max_drawdown | 0.8239 |
| cagr | -0.7115 |
| net_avg_win | 33.0619 |
| net_avg_loss | -66.0294 |
| avg_hold_time_bars | 6.4623 |
| exposure | 0.2283 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

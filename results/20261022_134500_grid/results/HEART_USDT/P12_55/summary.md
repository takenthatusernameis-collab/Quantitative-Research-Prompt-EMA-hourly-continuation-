# EMA Hourly Continuation — HEART/USDT P12_55

**Symbol:** HEART/USDT  |  **P_fast:** 12  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 798 |
| net_profit_factor | 0.4916 |
| net_win_rate | 0.4261 |
| gross_profit_factor | 0.7213 |
| gross_win_rate | 0.4298 |
| sharpe_ratio | -6.3576 |
| sortino_ratio | -2.5049 |
| max_drawdown | 0.9585 |
| cagr | -0.7127 |
| net_avg_win | 27.2008 |
| net_avg_loss | -41.0740 |
| avg_hold_time_bars | 10.4474 |
| exposure | 0.3790 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

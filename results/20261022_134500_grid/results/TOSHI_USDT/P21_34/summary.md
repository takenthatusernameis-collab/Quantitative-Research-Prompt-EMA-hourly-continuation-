# EMA Hourly Continuation — TOSHI/USDT P21_34

**Symbol:** TOSHI/USDT  |  **P_fast:** 21  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 665 |
| net_profit_factor | 0.3514 |
| net_win_rate | 0.4105 |
| gross_profit_factor | 0.7390 |
| gross_win_rate | 0.4361 |
| sharpe_ratio | -11.3127 |
| sortino_ratio | -5.5706 |
| max_drawdown | 0.9809 |
| cagr | -0.9428 |
| net_avg_win | 19.4674 |
| net_avg_loss | -38.5770 |
| avg_hold_time_bars | 2.8496 |
| exposure | 0.1566 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

# EMA Hourly Continuation — COQ/USDT P89_100

**Symbol:** COQ/USDT  |  **P_fast:** 89  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 380 |
| net_profit_factor | 0.1943 |
| net_win_rate | 0.2526 |
| gross_profit_factor | 0.4105 |
| gross_win_rate | 0.2579 |
| sharpe_ratio | -12.8507 |
| sortino_ratio | -4.9999 |
| max_drawdown | 0.9707 |
| cagr | -0.9240 |
| net_avg_win | 24.3850 |
| net_avg_loss | -42.4224 |
| avg_hold_time_bars | 2.0737 |
| exposure | 0.0657 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

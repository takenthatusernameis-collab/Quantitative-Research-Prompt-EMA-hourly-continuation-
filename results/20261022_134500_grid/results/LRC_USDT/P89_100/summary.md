# EMA Hourly Continuation — LRC/USDT P89_100

**Symbol:** LRC/USDT  |  **P_fast:** 89  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 401 |
| net_profit_factor | 0.2706 |
| net_win_rate | 0.3840 |
| gross_profit_factor | 0.8838 |
| gross_win_rate | 0.4239 |
| sharpe_ratio | -10.7656 |
| sortino_ratio | -4.2334 |
| max_drawdown | 0.9549 |
| cagr | -0.8955 |
| net_avg_win | 22.9978 |
| net_avg_loss | -52.9902 |
| avg_hold_time_bars | 2.4963 |
| exposure | 0.0834 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

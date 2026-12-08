# EMA Hourly Continuation — ORDER/USDT P89_100

**Symbol:** ORDER/USDT  |  **P_fast:** 89  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 302 |
| net_profit_factor | 0.3292 |
| net_win_rate | 0.4371 |
| gross_profit_factor | 0.8715 |
| gross_win_rate | 0.4801 |
| sharpe_ratio | -7.3391 |
| sortino_ratio | -2.4516 |
| max_drawdown | 0.8206 |
| cagr | -0.7147 |
| net_avg_win | 30.5105 |
| net_avg_loss | -71.9583 |
| avg_hold_time_bars | 3.2318 |
| exposure | 0.0813 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

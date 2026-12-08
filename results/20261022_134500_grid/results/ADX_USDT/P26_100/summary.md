# EMA Hourly Continuation — ADX/USDT P26_100

**Symbol:** ADX/USDT  |  **P_fast:** 26  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 284 |
| net_profit_factor | 0.6145 |
| net_win_rate | 0.5176 |
| gross_profit_factor | 1.1304 |
| gross_win_rate | 0.5317 |
| sharpe_ratio | -3.4073 |
| sortino_ratio | -1.0856 |
| max_drawdown | 0.5269 |
| cagr | -0.4131 |
| net_avg_win | 56.1819 |
| net_avg_loss | -98.1014 |
| avg_hold_time_bars | 14.3310 |
| exposure | 0.3392 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

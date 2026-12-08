# EMA Hourly Continuation — ADX/USDT P50_100

**Symbol:** ADX/USDT  |  **P_fast:** 50  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 284 |
| net_profit_factor | 0.6028 |
| net_win_rate | 0.5352 |
| gross_profit_factor | 1.3230 |
| gross_win_rate | 0.5599 |
| sharpe_ratio | -3.5595 |
| sortino_ratio | -1.1346 |
| max_drawdown | 0.5449 |
| cagr | -0.4303 |
| net_avg_win | 53.6316 |
| net_avg_loss | -102.4593 |
| avg_hold_time_bars | 6.2500 |
| exposure | 0.1479 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

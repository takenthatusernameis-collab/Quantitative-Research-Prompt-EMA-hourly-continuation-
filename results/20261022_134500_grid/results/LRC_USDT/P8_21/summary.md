# EMA Hourly Continuation — LRC/USDT P8_21

**Symbol:** LRC/USDT  |  **P_fast:** 8  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 1056 |
| net_profit_factor | 0.3148 |
| net_win_rate | 0.3400 |
| gross_profit_factor | 0.6783 |
| gross_win_rate | 0.3693 |
| sharpe_ratio | -17.4900 |
| sortino_ratio | -10.9995 |
| max_drawdown | 0.9995 |
| cagr | -0.9962 |
| net_avg_win | 12.7917 |
| net_avg_loss | -20.9289 |
| avg_hold_time_bars | 2.9536 |
| exposure | 0.2599 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

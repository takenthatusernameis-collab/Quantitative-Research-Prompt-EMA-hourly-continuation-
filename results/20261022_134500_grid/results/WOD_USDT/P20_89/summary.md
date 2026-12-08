# EMA Hourly Continuation — WOD/USDT P20_89

**Symbol:** WOD/USDT  |  **P_fast:** 20  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 395 |
| net_profit_factor | 0.4455 |
| net_win_rate | 0.4329 |
| gross_profit_factor | 0.8680 |
| gross_win_rate | 0.4582 |
| sharpe_ratio | -5.9573 |
| sortino_ratio | -2.2229 |
| max_drawdown | 0.7893 |
| cagr | -0.6731 |
| net_avg_win | 36.8211 |
| net_avg_loss | -63.1017 |
| avg_hold_time_bars | 12.5367 |
| exposure | 0.4127 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

# EMA Hourly Continuation — CVC/USDT P20_55

**Symbol:** CVC/USDT  |  **P_fast:** 20  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 383 |
| net_profit_factor | 0.4553 |
| net_win_rate | 0.4465 |
| gross_profit_factor | 0.8707 |
| gross_win_rate | 0.4595 |
| sharpe_ratio | -6.3518 |
| sortino_ratio | -2.3541 |
| max_drawdown | 0.8081 |
| cagr | -0.6937 |
| net_avg_win | 39.2137 |
| net_avg_loss | -69.4701 |
| avg_hold_time_bars | 9.4413 |
| exposure | 0.3013 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

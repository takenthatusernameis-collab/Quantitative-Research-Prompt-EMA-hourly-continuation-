# EMA Hourly Continuation — BAN/USDT P20_50

**Symbol:** BAN/USDT  |  **P_fast:** 20  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 540 |
| net_profit_factor | 0.4162 |
| net_win_rate | 0.4130 |
| gross_profit_factor | 0.7635 |
| gross_win_rate | 0.4444 |
| sharpe_ratio | -8.5142 |
| sortino_ratio | -3.7767 |
| max_drawdown | 0.9257 |
| cagr | -0.8427 |
| net_avg_win | 29.4363 |
| net_avg_loss | -49.7489 |
| avg_hold_time_bars | 6.1056 |
| exposure | 0.2747 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

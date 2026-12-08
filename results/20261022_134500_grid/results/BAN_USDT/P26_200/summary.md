# EMA Hourly Continuation — BAN/USDT P26_200

**Symbol:** BAN/USDT  |  **P_fast:** 26  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 275 |
| net_profit_factor | 0.4299 |
| net_win_rate | 0.4000 |
| gross_profit_factor | 0.6912 |
| gross_win_rate | 0.4109 |
| sharpe_ratio | -5.6909 |
| sortino_ratio | -1.8047 |
| max_drawdown | 0.7027 |
| cagr | -0.5754 |
| net_avg_win | 47.3403 |
| net_avg_loss | -73.4204 |
| avg_hold_time_bars | 23.7745 |
| exposure | 0.5448 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

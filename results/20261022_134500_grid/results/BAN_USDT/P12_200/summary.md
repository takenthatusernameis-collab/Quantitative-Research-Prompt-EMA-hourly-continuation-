# EMA Hourly Continuation — BAN/USDT P12_200

**Symbol:** BAN/USDT  |  **P_fast:** 12  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 274 |
| net_profit_factor | 0.4371 |
| net_win_rate | 0.3978 |
| gross_profit_factor | 0.6948 |
| gross_win_rate | 0.4088 |
| sharpe_ratio | -5.7640 |
| sortino_ratio | -1.8049 |
| max_drawdown | 0.7166 |
| cagr | -0.5834 |
| net_avg_win | 49.7707 |
| net_avg_loss | -75.2192 |
| avg_hold_time_bars | 28.9745 |
| exposure | 0.6616 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

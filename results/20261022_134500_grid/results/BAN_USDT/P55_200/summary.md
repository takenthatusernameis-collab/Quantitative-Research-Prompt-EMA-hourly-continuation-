# EMA Hourly Continuation — BAN/USDT P55_200

**Symbol:** BAN/USDT  |  **P_fast:** 55  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 312 |
| net_profit_factor | 0.4818 |
| net_win_rate | 0.4391 |
| gross_profit_factor | 0.8402 |
| gross_win_rate | 0.4583 |
| sharpe_ratio | -5.4571 |
| sortino_ratio | -1.8172 |
| max_drawdown | 0.7254 |
| cagr | -0.5954 |
| net_avg_win | 48.2192 |
| net_avg_loss | -78.3452 |
| avg_hold_time_bars | 12.0353 |
| exposure | 0.3129 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

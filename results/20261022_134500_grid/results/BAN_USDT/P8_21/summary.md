# EMA Hourly Continuation — BAN/USDT P8_21

**Symbol:** BAN/USDT  |  **P_fast:** 8  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 876 |
| net_profit_factor | 0.4045 |
| net_win_rate | 0.4064 |
| gross_profit_factor | 0.8317 |
| gross_win_rate | 0.4475 |
| sharpe_ratio | -12.5346 |
| sortino_ratio | -7.0901 |
| max_drawdown | 0.9928 |
| cagr | -0.9718 |
| net_avg_win | 18.9347 |
| net_avg_loss | -32.0489 |
| avg_hold_time_bars | 3.4475 |
| exposure | 0.2517 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

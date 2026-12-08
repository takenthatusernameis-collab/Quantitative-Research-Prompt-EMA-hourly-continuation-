# EMA Hourly Continuation — BAN/USDT P50_144

**Symbol:** BAN/USDT  |  **P_fast:** 50  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 357 |
| net_profit_factor | 0.4228 |
| net_win_rate | 0.4006 |
| gross_profit_factor | 0.7340 |
| gross_win_rate | 0.4286 |
| sharpe_ratio | -7.0780 |
| sortino_ratio | -2.5168 |
| max_drawdown | 0.8384 |
| cagr | -0.7215 |
| net_avg_win | 42.3235 |
| net_avg_loss | -66.8982 |
| avg_hold_time_bars | 8.7787 |
| exposure | 0.2612 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

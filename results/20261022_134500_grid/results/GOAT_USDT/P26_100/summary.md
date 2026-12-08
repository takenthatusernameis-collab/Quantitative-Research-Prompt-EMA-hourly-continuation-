# EMA Hourly Continuation — GOAT/USDT P26_100

**Symbol:** GOAT/USDT  |  **P_fast:** 26  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 364 |
| net_profit_factor | 0.5196 |
| net_win_rate | 0.4368 |
| gross_profit_factor | 0.7924 |
| gross_win_rate | 0.4505 |
| sharpe_ratio | -5.0159 |
| sortino_ratio | -1.8069 |
| max_drawdown | 0.7134 |
| cagr | -0.5800 |
| net_avg_win | 47.4945 |
| net_avg_loss | -70.8963 |
| avg_hold_time_bars | 12.8489 |
| exposure | 0.3866 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

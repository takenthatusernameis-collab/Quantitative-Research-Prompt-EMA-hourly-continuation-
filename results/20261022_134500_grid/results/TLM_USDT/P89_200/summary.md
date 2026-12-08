# EMA Hourly Continuation — TLM/USDT P89_200

**Symbol:** TLM/USDT  |  **P_fast:** 89  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 285 |
| net_profit_factor | 0.5114 |
| net_win_rate | 0.4456 |
| gross_profit_factor | 0.8145 |
| gross_win_rate | 0.4561 |
| sharpe_ratio | -4.4644 |
| sortino_ratio | -1.4438 |
| max_drawdown | 0.6098 |
| cagr | -0.4906 |
| net_avg_win | 49.9451 |
| net_avg_loss | -78.5039 |
| avg_hold_time_bars | 9.3439 |
| exposure | 0.2201 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

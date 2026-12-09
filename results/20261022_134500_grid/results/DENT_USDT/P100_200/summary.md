# EMA Hourly Continuation — DENT/USDT P100_200

**Symbol:** DENT/USDT  |  **P_fast:** 100  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 339 |
| net_profit_factor | 0.4347 |
| net_win_rate | 0.3776 |
| gross_profit_factor | 0.6230 |
| gross_win_rate | 0.3776 |
| sharpe_ratio | -6.5192 |
| sortino_ratio | -2.2815 |
| max_drawdown | 0.7841 |
| cagr | -0.6639 |
| net_avg_win | 46.5845 |
| net_avg_loss | -65.0099 |
| avg_hold_time_bars | 9.5811 |
| exposure | 0.2707 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

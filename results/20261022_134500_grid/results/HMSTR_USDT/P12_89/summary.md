# EMA Hourly Continuation — HMSTR/USDT P12_89

**Symbol:** HMSTR/USDT  |  **P_fast:** 12  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 411 |
| net_profit_factor | 0.5168 |
| net_win_rate | 0.4428 |
| gross_profit_factor | 0.8423 |
| gross_win_rate | 0.4599 |
| sharpe_ratio | -5.6658 |
| sortino_ratio | -2.1760 |
| max_drawdown | 0.7934 |
| cagr | -0.6597 |
| net_avg_win | 45.3339 |
| net_avg_loss | -69.7213 |
| avg_hold_time_bars | 16.1460 |
| exposure | 0.5530 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

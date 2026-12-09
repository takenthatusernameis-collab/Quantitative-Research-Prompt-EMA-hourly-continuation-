# EMA Hourly Continuation — MAPO/USDT P12_200

**Symbol:** MAPO/USDT  |  **P_fast:** 12  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 209 |
| net_profit_factor | 0.5229 |
| net_win_rate | 0.4593 |
| gross_profit_factor | 0.8503 |
| gross_win_rate | 0.4641 |
| sharpe_ratio | -3.7398 |
| sortino_ratio | -1.0108 |
| max_drawdown | 0.5308 |
| cagr | -0.3944 |
| net_avg_win | 56.7232 |
| net_avg_loss | -92.1601 |
| avg_hold_time_bars | 38.7464 |
| exposure | 0.6748 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

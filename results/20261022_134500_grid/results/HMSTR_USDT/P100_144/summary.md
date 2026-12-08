# EMA Hourly Continuation — HMSTR/USDT P100_144

**Symbol:** HMSTR/USDT  |  **P_fast:** 100  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 300 |
| net_profit_factor | 0.3883 |
| net_win_rate | 0.4233 |
| gross_profit_factor | 0.7637 |
| gross_win_rate | 0.4433 |
| sharpe_ratio | -6.3156 |
| sortino_ratio | -2.1176 |
| max_drawdown | 0.7529 |
| cagr | -0.6396 |
| net_avg_win | 37.6320 |
| net_avg_loss | -71.1474 |
| avg_hold_time_bars | 3.7033 |
| exposure | 0.0926 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

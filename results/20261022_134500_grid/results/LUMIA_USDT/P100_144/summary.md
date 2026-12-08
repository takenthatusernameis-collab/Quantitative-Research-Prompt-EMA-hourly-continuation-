# EMA Hourly Continuation — LUMIA/USDT P100_144

**Symbol:** LUMIA/USDT  |  **P_fast:** 100  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 248 |
| net_profit_factor | 0.4940 |
| net_win_rate | 0.4637 |
| gross_profit_factor | 0.8602 |
| gross_win_rate | 0.4637 |
| sharpe_ratio | -4.3899 |
| sortino_ratio | -1.3057 |
| max_drawdown | 0.6018 |
| cagr | -0.4752 |
| net_avg_win | 50.0514 |
| net_avg_loss | -87.6008 |
| avg_hold_time_bars | 7.9597 |
| exposure | 0.1632 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

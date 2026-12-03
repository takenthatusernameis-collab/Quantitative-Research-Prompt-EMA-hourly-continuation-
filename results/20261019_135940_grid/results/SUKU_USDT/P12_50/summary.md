# EMA Hourly Continuation — SUKU/USDT P12_50

**Symbol:** SUKU/USDT  |  **P_fast:** 12  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 896 |
| net_profit_factor | 0.5402 |
| net_win_rate | 0.4286 |
| gross_profit_factor | 0.9567 |
| gross_win_rate | 0.4408 |
| sharpe_ratio | -6.9936 |
| sortino_ratio | -2.9467 |
| max_drawdown | 0.9728 |
| cagr | -0.7595 |
| net_avg_win | 29.7395 |
| net_avg_loss | -41.2909 |
| avg_hold_time_bars | 8.6987 |
| exposure | 0.3543 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

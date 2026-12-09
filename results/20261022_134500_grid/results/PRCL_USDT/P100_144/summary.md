# EMA Hourly Continuation — PRCL/USDT P100_144

**Symbol:** PRCL/USDT  |  **P_fast:** 100  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 376 |
| net_profit_factor | 0.4389 |
| net_win_rate | 0.3697 |
| gross_profit_factor | 0.7519 |
| gross_win_rate | 0.3963 |
| sharpe_ratio | -8.2385 |
| sortino_ratio | -3.0598 |
| max_drawdown | 0.8792 |
| cagr | -0.7790 |
| net_avg_win | 49.2699 |
| net_avg_loss | -65.8440 |
| avg_hold_time_bars | 4.0931 |
| exposure | 0.1272 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

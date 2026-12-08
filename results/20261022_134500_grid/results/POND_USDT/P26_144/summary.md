# EMA Hourly Continuation — POND/USDT P26_144

**Symbol:** POND/USDT  |  **P_fast:** 26  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 380 |
| net_profit_factor | 0.4529 |
| net_win_rate | 0.3868 |
| gross_profit_factor | 0.6877 |
| gross_win_rate | 0.3895 |
| sharpe_ratio | -6.5678 |
| sortino_ratio | -2.4333 |
| max_drawdown | 0.8024 |
| cagr | -0.6886 |
| net_avg_win | 44.9218 |
| net_avg_loss | -62.5768 |
| avg_hold_time_bars | 14.2842 |
| exposure | 0.4523 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

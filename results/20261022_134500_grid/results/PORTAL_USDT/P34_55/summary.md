# EMA Hourly Continuation — PORTAL/USDT P34_55

**Symbol:** PORTAL/USDT  |  **P_fast:** 34  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 541 |
| net_profit_factor | 0.4235 |
| net_win_rate | 0.4381 |
| gross_profit_factor | 0.8069 |
| gross_win_rate | 0.4603 |
| sharpe_ratio | -8.0740 |
| sortino_ratio | -3.6033 |
| max_drawdown | 0.9129 |
| cagr | -0.8296 |
| net_avg_win | 28.2532 |
| net_avg_loss | -52.0073 |
| avg_hold_time_bars | 3.6654 |
| exposure | 0.1653 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

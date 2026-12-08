# EMA Hourly Continuation — PORTAL/USDT P12_100

**Symbol:** PORTAL/USDT  |  **P_fast:** 12  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 426 |
| net_profit_factor | 0.5461 |
| net_win_rate | 0.4319 |
| gross_profit_factor | 0.7977 |
| gross_win_rate | 0.4460 |
| sharpe_ratio | -5.2333 |
| sortino_ratio | -2.0674 |
| max_drawdown | 0.7509 |
| cagr | -0.6201 |
| net_avg_win | 48.0159 |
| net_avg_loss | -66.8543 |
| avg_hold_time_bars | 16.4648 |
| exposure | 0.5845 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

# EMA Hourly Continuation — NAKA/USDT P26_34

**Symbol:** NAKA/USDT  |  **P_fast:** 26  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 509 |
| net_profit_factor | 0.2817 |
| net_win_rate | 0.3477 |
| gross_profit_factor | 0.7461 |
| gross_win_rate | 0.4008 |
| sharpe_ratio | -13.0069 |
| sortino_ratio | -5.7114 |
| max_drawdown | 0.9880 |
| cagr | -0.9605 |
| net_avg_win | 21.8894 |
| net_avg_loss | -41.4300 |
| avg_hold_time_bars | 2.8861 |
| exposure | 0.1224 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

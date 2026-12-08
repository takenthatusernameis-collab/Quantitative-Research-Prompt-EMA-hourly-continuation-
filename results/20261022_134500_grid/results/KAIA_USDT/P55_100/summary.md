# EMA Hourly Continuation — KAIA/USDT P55_100

**Symbol:** KAIA/USDT  |  **P_fast:** 55  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 350 |
| net_profit_factor | 0.3766 |
| net_win_rate | 0.4314 |
| gross_profit_factor | 0.9353 |
| gross_win_rate | 0.4714 |
| sharpe_ratio | -7.3481 |
| sortino_ratio | -2.6030 |
| max_drawdown | 0.8462 |
| cagr | -0.7403 |
| net_avg_win | 33.7849 |
| net_avg_loss | -68.0784 |
| avg_hold_time_bars | 5.5829 |
| exposure | 0.1615 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

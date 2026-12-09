# EMA Hourly Continuation — POLS/USDT P55_144

**Symbol:** POLS/USDT  |  **P_fast:** 55  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 384 |
| net_profit_factor | 0.3619 |
| net_win_rate | 0.3542 |
| gross_profit_factor | 0.5849 |
| gross_win_rate | 0.3594 |
| sharpe_ratio | -8.4067 |
| sortino_ratio | -3.1317 |
| max_drawdown | 0.8845 |
| cagr | -0.7881 |
| net_avg_win | 36.7198 |
| net_avg_loss | -55.6459 |
| avg_hold_time_bars | 9.7630 |
| exposure | 0.3124 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

# EMA Hourly Continuation — SPA/USDT P34_55

**Symbol:** SPA/USDT  |  **P_fast:** 34  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 469 |
| net_profit_factor | 0.2594 |
| net_win_rate | 0.3603 |
| gross_profit_factor | 0.6542 |
| gross_win_rate | 0.3881 |
| sharpe_ratio | -10.9178 |
| sortino_ratio | -4.5950 |
| max_drawdown | 0.9602 |
| cagr | -0.9038 |
| net_avg_win | 19.8864 |
| net_avg_loss | -43.1866 |
| avg_hold_time_bars | 4.3923 |
| exposure | 0.1717 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

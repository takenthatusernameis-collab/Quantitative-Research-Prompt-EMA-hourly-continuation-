# EMA Hourly Continuation — KAIA/USDT P34_55

**Symbol:** KAIA/USDT  |  **P_fast:** 34  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 471 |
| net_profit_factor | 0.2980 |
| net_win_rate | 0.3970 |
| gross_profit_factor | 0.8692 |
| gross_win_rate | 0.4395 |
| sharpe_ratio | -10.4005 |
| sortino_ratio | -4.3417 |
| max_drawdown | 0.9569 |
| cagr | -0.8955 |
| net_avg_win | 21.6934 |
| net_avg_loss | -47.9398 |
| avg_hold_time_bars | 3.6837 |
| exposure | 0.1434 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

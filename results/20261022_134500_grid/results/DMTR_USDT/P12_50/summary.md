# EMA Hourly Continuation — DMTR/USDT P12_50

**Symbol:** DMTR/USDT  |  **P_fast:** 12  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 492 |
| net_profit_factor | 0.4986 |
| net_win_rate | 0.4451 |
| gross_profit_factor | 0.8514 |
| gross_win_rate | 0.4573 |
| sharpe_ratio | -6.3271 |
| sortino_ratio | -2.6509 |
| max_drawdown | 0.8408 |
| cagr | -0.7316 |
| net_avg_win | 37.9152 |
| net_avg_loss | -60.9995 |
| avg_hold_time_bars | 7.5711 |
| exposure | 0.3104 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

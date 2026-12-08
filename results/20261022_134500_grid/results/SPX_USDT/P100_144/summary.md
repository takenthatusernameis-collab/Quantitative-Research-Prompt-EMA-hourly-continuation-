# EMA Hourly Continuation — SPX/USDT P100_144

**Symbol:** SPX/USDT  |  **P_fast:** 100  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 314 |
| net_profit_factor | 0.4434 |
| net_win_rate | 0.4045 |
| gross_profit_factor | 0.7348 |
| gross_win_rate | 0.4236 |
| sharpe_ratio | -6.2777 |
| sortino_ratio | -2.1148 |
| max_drawdown | 0.7620 |
| cagr | -0.6459 |
| net_avg_win | 47.7721 |
| net_avg_loss | -73.1731 |
| avg_hold_time_bars | 3.7484 |
| exposure | 0.0973 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

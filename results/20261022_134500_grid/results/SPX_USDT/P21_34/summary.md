# EMA Hourly Continuation — SPX/USDT P21_34

**Symbol:** SPX/USDT  |  **P_fast:** 21  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 651 |
| net_profit_factor | 0.4469 |
| net_win_rate | 0.4178 |
| gross_profit_factor | 0.7978 |
| gross_win_rate | 0.4363 |
| sharpe_ratio | -9.8035 |
| sortino_ratio | -4.7623 |
| max_drawdown | 0.9627 |
| cagr | -0.9074 |
| net_avg_win | 28.5968 |
| net_avg_loss | -45.9224 |
| avg_hold_time_bars | 2.4608 |
| exposure | 0.1324 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

# EMA Hourly Continuation — SUKU/USDT P55_200

**Symbol:** SUKU/USDT  |  **P_fast:** 55  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 459 |
| net_profit_factor | 0.5598 |
| net_win_rate | 0.4118 |
| gross_profit_factor | 0.8086 |
| gross_win_rate | 0.4183 |
| sharpe_ratio | -4.7032 |
| sortino_ratio | -1.4142 |
| max_drawdown | 0.8223 |
| cagr | -0.4905 |
| net_avg_win | 54.9128 |
| net_avg_loss | -68.6662 |
| avg_hold_time_bars | 16.6100 |
| exposure | 0.3465 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

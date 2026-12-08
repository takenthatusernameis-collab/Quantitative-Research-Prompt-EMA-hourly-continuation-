# EMA Hourly Continuation — MAV/USDT P50_89

**Symbol:** MAV/USDT  |  **P_fast:** 50  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 323 |
| net_profit_factor | 0.4389 |
| net_win_rate | 0.4241 |
| gross_profit_factor | 0.7821 |
| gross_win_rate | 0.4396 |
| sharpe_ratio | -5.9478 |
| sortino_ratio | -2.0395 |
| max_drawdown | 0.7414 |
| cagr | -0.6221 |
| net_avg_win | 42.1960 |
| net_avg_loss | -70.8180 |
| avg_hold_time_bars | 7.2848 |
| exposure | 0.1945 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

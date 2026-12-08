# EMA Hourly Continuation — VIRTUAL/USDT P8_200

**Symbol:** VIRTUAL/USDT  |  **P_fast:** 8  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 170 |
| net_profit_factor | 0.8434 |
| net_win_rate | 0.5294 |
| gross_profit_factor | 1.1413 |
| gross_win_rate | 0.5353 |
| sharpe_ratio | -0.8346 |
| sortino_ratio | -0.2085 |
| max_drawdown | 0.2599 |
| cagr | -0.0954 |
| net_avg_win | 77.4062 |
| net_avg_loss | -103.2532 |
| avg_hold_time_bars | 58.5235 |
| exposure | 0.8223 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

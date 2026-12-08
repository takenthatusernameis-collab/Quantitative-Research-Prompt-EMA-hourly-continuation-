# EMA Hourly Continuation — VIRTUAL/USDT P21_34

**Symbol:** VIRTUAL/USDT  |  **P_fast:** 21  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 636 |
| net_profit_factor | 0.3560 |
| net_win_rate | 0.4182 |
| gross_profit_factor | 0.7493 |
| gross_win_rate | 0.4403 |
| sharpe_ratio | -10.4341 |
| sortino_ratio | -5.0413 |
| max_drawdown | 0.9711 |
| cagr | -0.9224 |
| net_avg_win | 20.1685 |
| net_avg_loss | -40.7346 |
| avg_hold_time_bars | 2.4465 |
| exposure | 0.1286 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

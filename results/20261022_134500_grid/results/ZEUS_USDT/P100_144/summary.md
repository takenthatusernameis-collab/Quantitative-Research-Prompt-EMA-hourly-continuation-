# EMA Hourly Continuation — ZEUS/USDT P100_144

**Symbol:** ZEUS/USDT  |  **P_fast:** 100  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 382 |
| net_profit_factor | 0.4073 |
| net_win_rate | 0.3246 |
| gross_profit_factor | 0.6426 |
| gross_win_rate | 0.3272 |
| sharpe_ratio | -9.5076 |
| sortino_ratio | -3.5744 |
| max_drawdown | 0.9112 |
| cagr | -0.8293 |
| net_avg_win | 50.5048 |
| net_avg_loss | -59.5929 |
| avg_hold_time_bars | 5.1283 |
| exposure | 0.1633 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

# EMA Hourly Continuation — MAPO/USDT P26_144

**Symbol:** MAPO/USDT  |  **P_fast:** 26  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 249 |
| net_profit_factor | 0.3763 |
| net_win_rate | 0.3896 |
| gross_profit_factor | 0.6888 |
| gross_win_rate | 0.4056 |
| sharpe_ratio | -6.1562 |
| sortino_ratio | -1.8452 |
| max_drawdown | 0.7395 |
| cagr | -0.6044 |
| net_avg_win | 44.7414 |
| net_avg_loss | -75.8699 |
| avg_hold_time_bars | 21.9558 |
| exposure | 0.4556 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

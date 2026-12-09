# EMA Hourly Continuation — BRISE/USDT P26_144

**Symbol:** BRISE/USDT  |  **P_fast:** 26  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 455 |
| net_profit_factor | 0.3367 |
| net_win_rate | 0.3187 |
| gross_profit_factor | 0.4926 |
| gross_win_rate | 0.3187 |
| sharpe_ratio | -9.6211 |
| sortino_ratio | -3.9394 |
| max_drawdown | 0.9255 |
| cagr | -0.8439 |
| net_avg_win | 32.2598 |
| net_avg_loss | -44.8134 |
| avg_hold_time_bars | 11.1495 |
| exposure | 0.4228 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

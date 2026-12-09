# EMA Hourly Continuation — LMWR/USDT P50_144

**Symbol:** LMWR/USDT  |  **P_fast:** 50  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 341 |
| net_profit_factor | 0.4414 |
| net_win_rate | 0.4194 |
| gross_profit_factor | 0.6810 |
| gross_win_rate | 0.4311 |
| sharpe_ratio | -5.5636 |
| sortino_ratio | -1.9656 |
| max_drawdown | 0.7423 |
| cagr | -0.6048 |
| net_avg_win | 39.7670 |
| net_avg_loss | -65.0647 |
| avg_hold_time_bars | 12.0909 |
| exposure | 0.3436 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

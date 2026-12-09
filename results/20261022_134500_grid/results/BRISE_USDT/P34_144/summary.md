# EMA Hourly Continuation — BRISE/USDT P34_144

**Symbol:** BRISE/USDT  |  **P_fast:** 34  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 419 |
| net_profit_factor | 0.3363 |
| net_win_rate | 0.3126 |
| gross_profit_factor | 0.4958 |
| gross_win_rate | 0.3126 |
| sharpe_ratio | -9.5358 |
| sortino_ratio | -3.7560 |
| max_drawdown | 0.9166 |
| cagr | -0.8302 |
| net_avg_win | 35.2666 |
| net_avg_loss | -47.7026 |
| avg_hold_time_bars | 10.3890 |
| exposure | 0.3628 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

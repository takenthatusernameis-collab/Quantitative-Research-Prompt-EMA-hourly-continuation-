# EMA Hourly Continuation — VIRTUAL/USDT P26_200

**Symbol:** VIRTUAL/USDT  |  **P_fast:** 26  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 219 |
| net_profit_factor | 0.7554 |
| net_win_rate | 0.5160 |
| gross_profit_factor | 1.0486 |
| gross_win_rate | 0.5160 |
| sharpe_ratio | -1.5583 |
| sortino_ratio | -0.4392 |
| max_drawdown | 0.3416 |
| cagr | -0.1887 |
| net_avg_win | 68.5550 |
| net_avg_loss | -96.7422 |
| avg_hold_time_bars | 29.6758 |
| exposure | 0.5372 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

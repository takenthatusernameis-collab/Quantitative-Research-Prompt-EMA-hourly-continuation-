# EMA Hourly Continuation — VIRTUAL/USDT P50_100

**Symbol:** VIRTUAL/USDT  |  **P_fast:** 50  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 342 |
| net_profit_factor | 0.5337 |
| net_win_rate | 0.4620 |
| gross_profit_factor | 0.8756 |
| gross_win_rate | 0.4766 |
| sharpe_ratio | -4.7193 |
| sortino_ratio | -1.6482 |
| max_drawdown | 0.6865 |
| cagr | -0.5522 |
| net_avg_win | 48.5605 |
| net_avg_loss | -78.1265 |
| avg_hold_time_bars | 5.9152 |
| exposure | 0.1672 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

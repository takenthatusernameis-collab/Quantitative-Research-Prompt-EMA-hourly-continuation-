# EMA Hourly Continuation — VIRTUAL/USDT P20_55

**Symbol:** VIRTUAL/USDT  |  **P_fast:** 20  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 535 |
| net_profit_factor | 0.4909 |
| net_win_rate | 0.4449 |
| gross_profit_factor | 0.8200 |
| gross_win_rate | 0.4579 |
| sharpe_ratio | -6.8087 |
| sortino_ratio | -2.9909 |
| max_drawdown | 0.8725 |
| cagr | -0.7665 |
| net_avg_win | 35.0862 |
| net_avg_loss | -57.2704 |
| avg_hold_time_bars | 5.0093 |
| exposure | 0.2215 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

# EMA Hourly Continuation — VIRTUAL/USDT P12_50

**Symbol:** VIRTUAL/USDT  |  **P_fast:** 12  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 595 |
| net_profit_factor | 0.5303 |
| net_win_rate | 0.4672 |
| gross_profit_factor | 0.8801 |
| gross_win_rate | 0.4773 |
| sharpe_ratio | -6.1583 |
| sortino_ratio | -2.8220 |
| max_drawdown | 0.8600 |
| cagr | -0.7534 |
| net_avg_win | 34.7457 |
| net_avg_loss | -57.4547 |
| avg_hold_time_bars | 6.9899 |
| exposure | 0.3437 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

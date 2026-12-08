# EMA Hourly Continuation — VIRTUAL/USDT P12_100

**Symbol:** VIRTUAL/USDT  |  **P_fast:** 12  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 376 |
| net_profit_factor | 0.7526 |
| net_win_rate | 0.5160 |
| gross_profit_factor | 1.0662 |
| gross_win_rate | 0.5160 |
| sharpe_ratio | -2.3326 |
| sortino_ratio | -0.8630 |
| max_drawdown | 0.4831 |
| cagr | -0.3365 |
| net_avg_win | 67.8193 |
| net_avg_loss | -96.0532 |
| avg_hold_time_bars | 17.6995 |
| exposure | 0.5500 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

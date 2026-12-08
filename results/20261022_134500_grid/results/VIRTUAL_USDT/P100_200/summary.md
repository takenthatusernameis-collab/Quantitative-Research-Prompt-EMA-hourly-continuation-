# EMA Hourly Continuation — VIRTUAL/USDT P100_200

**Symbol:** VIRTUAL/USDT  |  **P_fast:** 100  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 194 |
| net_profit_factor | 0.9206 |
| net_win_rate | 0.5670 |
| gross_profit_factor | 1.3282 |
| gross_win_rate | 0.5722 |
| sharpe_ratio | -0.4411 |
| sortino_ratio | -0.1191 |
| max_drawdown | 0.2508 |
| cagr | -0.0585 |
| net_avg_win | 84.2178 |
| net_avg_loss | -119.7911 |
| avg_hold_time_bars | 9.9845 |
| exposure | 0.1601 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

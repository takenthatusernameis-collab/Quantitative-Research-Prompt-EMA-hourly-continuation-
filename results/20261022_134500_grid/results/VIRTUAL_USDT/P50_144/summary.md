# EMA Hourly Continuation — VIRTUAL/USDT P50_144

**Symbol:** VIRTUAL/USDT  |  **P_fast:** 50  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 231 |
| net_profit_factor | 0.8528 |
| net_win_rate | 0.5455 |
| gross_profit_factor | 1.1981 |
| gross_win_rate | 0.5498 |
| sharpe_ratio | -0.9110 |
| sortino_ratio | -0.2665 |
| max_drawdown | 0.2672 |
| cagr | -0.1198 |
| net_avg_win | 74.2853 |
| net_avg_loss | -104.5272 |
| avg_hold_time_bars | 16.1126 |
| exposure | 0.3076 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

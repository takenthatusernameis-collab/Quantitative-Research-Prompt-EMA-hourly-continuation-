# EMA Hourly Continuation — VIRTUAL/USDT P21_144

**Symbol:** VIRTUAL/USDT  |  **P_fast:** 21  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 269 |
| net_profit_factor | 0.6735 |
| net_win_rate | 0.4981 |
| gross_profit_factor | 0.9780 |
| gross_win_rate | 0.5019 |
| sharpe_ratio | -2.4495 |
| sortino_ratio | -0.7588 |
| max_drawdown | 0.4639 |
| cagr | -0.3067 |
| net_avg_win | 61.1199 |
| net_avg_loss | -90.0792 |
| avg_hold_time_bars | 22.8922 |
| exposure | 0.5090 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

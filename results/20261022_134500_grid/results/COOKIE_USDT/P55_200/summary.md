# EMA Hourly Continuation — COOKIE/USDT P55_200

**Symbol:** COOKIE/USDT  |  **P_fast:** 55  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 228 |
| net_profit_factor | 0.5862 |
| net_win_rate | 0.4561 |
| gross_profit_factor | 0.8462 |
| gross_win_rate | 0.4561 |
| sharpe_ratio | -3.4308 |
| sortino_ratio | -0.9889 |
| max_drawdown | 0.4829 |
| cagr | -0.3720 |
| net_avg_win | 64.1992 |
| net_avg_loss | -91.8523 |
| avg_hold_time_bars | 18.2281 |
| exposure | 0.3463 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

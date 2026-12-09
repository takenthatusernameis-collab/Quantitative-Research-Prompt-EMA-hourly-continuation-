# EMA Hourly Continuation — POLS/USDT P100_200

**Symbol:** POLS/USDT  |  **P_fast:** 100  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 367 |
| net_profit_factor | 0.3156 |
| net_win_rate | 0.3134 |
| gross_profit_factor | 0.4998 |
| gross_win_rate | 0.3243 |
| sharpe_ratio | -9.1559 |
| sortino_ratio | -3.3652 |
| max_drawdown | 0.9023 |
| cagr | -0.8071 |
| net_avg_win | 35.8849 |
| net_avg_loss | -51.8931 |
| avg_hold_time_bars | 8.4687 |
| exposure | 0.2590 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

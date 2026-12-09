# EMA Hourly Continuation — POLS/USDT P50_200

**Symbol:** POLS/USDT  |  **P_fast:** 50  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 353 |
| net_profit_factor | 0.3744 |
| net_win_rate | 0.3371 |
| gross_profit_factor | 0.5789 |
| gross_win_rate | 0.3513 |
| sharpe_ratio | -8.1720 |
| sortino_ratio | -2.9241 |
| max_drawdown | 0.8732 |
| cagr | -0.7617 |
| net_avg_win | 43.2478 |
| net_avg_loss | -58.7359 |
| avg_hold_time_bars | 13.5892 |
| exposure | 0.3997 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

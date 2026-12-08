# EMA Hourly Continuation — MAVIA/USDT P26_200

**Symbol:** MAVIA/USDT  |  **P_fast:** 26  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 250 |
| net_profit_factor | 0.7203 |
| net_win_rate | 0.4960 |
| gross_profit_factor | 0.9842 |
| gross_win_rate | 0.5000 |
| sharpe_ratio | -2.0891 |
| sortino_ratio | -0.6369 |
| max_drawdown | 0.3583 |
| cagr | -0.2574 |
| net_avg_win | 69.5296 |
| net_avg_loss | -94.9926 |
| avg_hold_time_bars | 27.0680 |
| exposure | 0.5639 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

# EMA Hourly Continuation — DENT/USDT P12_21

**Symbol:** DENT/USDT  |  **P_fast:** 12  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 1013 |
| net_profit_factor | 0.3424 |
| net_win_rate | 0.3327 |
| gross_profit_factor | 0.7378 |
| gross_win_rate | 0.3455 |
| sharpe_ratio | -16.6483 |
| sortino_ratio | -10.1929 |
| max_drawdown | 0.9991 |
| cagr | -0.9941 |
| net_avg_win | 15.4401 |
| net_avg_loss | -22.4769 |
| avg_hold_time_bars | 2.3534 |
| exposure | 0.1987 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

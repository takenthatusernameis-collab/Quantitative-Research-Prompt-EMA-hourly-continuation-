# EMA Hourly Continuation — POLS/USDT P8_20

**Symbol:** POLS/USDT  |  **P_fast:** 8  |  **P_slow:** 20

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 927 |
| net_profit_factor | 0.2744 |
| net_win_rate | 0.3172 |
| gross_profit_factor | 0.5871 |
| gross_win_rate | 0.3409 |
| sharpe_ratio | -16.4254 |
| sortino_ratio | -9.6665 |
| max_drawdown | 0.9987 |
| cagr | -0.9922 |
| net_avg_win | 12.8461 |
| net_avg_loss | -21.7437 |
| avg_hold_time_bars | 4.2869 |
| exposure | 0.3312 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

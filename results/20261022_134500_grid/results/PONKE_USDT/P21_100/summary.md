# EMA Hourly Continuation — PONKE/USDT P21_100

**Symbol:** PONKE/USDT  |  **P_fast:** 21  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 463 |
| net_profit_factor | 0.4901 |
| net_win_rate | 0.3909 |
| gross_profit_factor | 0.7322 |
| gross_win_rate | 0.3931 |
| sharpe_ratio | -7.3513 |
| sortino_ratio | -2.9796 |
| max_drawdown | 0.8649 |
| cagr | -0.7653 |
| net_avg_win | 45.9336 |
| net_avg_loss | -60.1516 |
| avg_hold_time_bars | 11.3456 |
| exposure | 0.4342 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

# EMA Hourly Continuation — DENT/USDT P21_200

**Symbol:** DENT/USDT  |  **P_fast:** 21  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 146 |
| net_profit_factor | 0.5231 |
| net_win_rate | 0.3904 |
| gross_profit_factor | 0.6435 |
| gross_win_rate | 0.3904 |
| sharpe_ratio | -3.2142 |
| sortino_ratio | -0.7365 |
| max_drawdown | 0.3810 |
| cagr | -0.2911 |
| net_avg_win | 72.3133 |
| net_avg_loss | -88.5359 |
| avg_hold_time_bars | 62.6575 |
| exposure | 0.7623 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

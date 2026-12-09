# EMA Hourly Continuation — NAVX/USDT P55_200

**Symbol:** NAVX/USDT  |  **P_fast:** 55  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 257 |
| net_profit_factor | 0.4281 |
| net_win_rate | 0.3969 |
| gross_profit_factor | 0.6569 |
| gross_win_rate | 0.4008 |
| sharpe_ratio | -5.4965 |
| sortino_ratio | -1.6751 |
| max_drawdown | 0.6927 |
| cagr | -0.5559 |
| net_avg_win | 49.2553 |
| net_avg_loss | -75.7068 |
| avg_hold_time_bars | 18.2646 |
| exposure | 0.3912 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

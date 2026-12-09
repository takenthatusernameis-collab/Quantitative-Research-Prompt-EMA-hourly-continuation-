# EMA Hourly Continuation — TT/USDT P21_200

**Symbol:** TT/USDT  |  **P_fast:** 21  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 598 |
| net_profit_factor | 0.4219 |
| net_win_rate | 0.3395 |
| gross_profit_factor | 0.6207 |
| gross_win_rate | 0.3428 |
| sharpe_ratio | -7.4288 |
| sortino_ratio | -2.5299 |
| max_drawdown | 0.9562 |
| cagr | -0.7078 |
| net_avg_win | 34.3307 |
| net_avg_loss | -41.8235 |
| avg_hold_time_bars | 23.0452 |
| exposure | 0.6236 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

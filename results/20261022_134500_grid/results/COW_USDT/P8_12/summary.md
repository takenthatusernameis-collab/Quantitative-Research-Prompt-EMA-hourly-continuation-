# EMA Hourly Continuation — COW/USDT P8_12

**Symbol:** COW/USDT  |  **P_fast:** 8  |  **P_slow:** 12

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 840 |
| net_profit_factor | 0.2107 |
| net_win_rate | 0.3810 |
| gross_profit_factor | 0.6564 |
| gross_win_rate | 0.4345 |
| sharpe_ratio | -14.9167 |
| sortino_ratio | -8.3548 |
| max_drawdown | 0.9975 |
| cagr | -0.9868 |
| net_avg_win | 8.3195 |
| net_avg_loss | -24.3017 |
| avg_hold_time_bars | 3.1226 |
| exposure | 0.2168 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

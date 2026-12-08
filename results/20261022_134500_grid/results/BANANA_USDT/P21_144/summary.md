# EMA Hourly Continuation — BANANA/USDT P21_144

**Symbol:** BANANA/USDT  |  **P_fast:** 21  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 273 |
| net_profit_factor | 0.7223 |
| net_win_rate | 0.5018 |
| gross_profit_factor | 1.0315 |
| gross_win_rate | 0.5092 |
| sharpe_ratio | -2.2622 |
| sortino_ratio | -0.7143 |
| max_drawdown | 0.4323 |
| cagr | -0.2859 |
| net_avg_win | 70.5905 |
| net_avg_loss | -98.4477 |
| avg_hold_time_bars | 24.2088 |
| exposure | 0.5463 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

# EMA Hourly Continuation — TLM/USDT P26_144

**Symbol:** TLM/USDT  |  **P_fast:** 26  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 341 |
| net_profit_factor | 0.5283 |
| net_win_rate | 0.4311 |
| gross_profit_factor | 0.7917 |
| gross_win_rate | 0.4428 |
| sharpe_ratio | -4.9145 |
| sortino_ratio | -1.7274 |
| max_drawdown | 0.6905 |
| cagr | -0.5566 |
| net_avg_win | 51.3979 |
| net_avg_loss | -73.7253 |
| avg_hold_time_bars | 14.5425 |
| exposure | 0.4099 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

# EMA Hourly Continuation — PRCL/USDT P34_100

**Symbol:** PRCL/USDT  |  **P_fast:** 34  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 467 |
| net_profit_factor | 0.5568 |
| net_win_rate | 0.4325 |
| gross_profit_factor | 0.8364 |
| gross_win_rate | 0.4347 |
| sharpe_ratio | -6.5063 |
| sortino_ratio | -2.6646 |
| max_drawdown | 0.8524 |
| cagr | -0.7266 |
| net_avg_win | 51.8173 |
| net_avg_loss | -70.9404 |
| avg_hold_time_bars | 6.8544 |
| exposure | 0.2646 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

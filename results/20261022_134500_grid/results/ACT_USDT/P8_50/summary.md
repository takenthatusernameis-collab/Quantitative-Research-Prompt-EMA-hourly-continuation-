# EMA Hourly Continuation — ACT/USDT P8_50

**Symbol:** ACT/USDT  |  **P_fast:** 8  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 433 |
| net_profit_factor | 0.6308 |
| net_win_rate | 0.4619 |
| gross_profit_factor | 0.8675 |
| gross_win_rate | 0.4619 |
| sharpe_ratio | -4.1256 |
| sortino_ratio | -1.6346 |
| max_drawdown | 0.6786 |
| cagr | -0.5399 |
| net_avg_win | 55.9220 |
| net_avg_loss | -76.1017 |
| avg_hold_time_bars | 14.2587 |
| exposure | 0.5145 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

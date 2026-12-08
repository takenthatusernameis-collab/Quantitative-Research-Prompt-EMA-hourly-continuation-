# EMA Hourly Continuation — ACS/USDT P100_200

**Symbol:** ACS/USDT  |  **P_fast:** 100  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 291 |
| net_profit_factor | 0.2690 |
| net_win_rate | 0.3196 |
| gross_profit_factor | 0.4261 |
| gross_win_rate | 0.3196 |
| sharpe_ratio | -8.2608 |
| sortino_ratio | -2.7030 |
| max_drawdown | 0.8368 |
| cagr | -0.7292 |
| net_avg_win | 33.0573 |
| net_avg_loss | -57.7187 |
| avg_hold_time_bars | 10.1856 |
| exposure | 0.2450 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

# EMA Hourly Continuation — DYM/USDT P20_26

**Symbol:** DYM/USDT  |  **P_fast:** 20  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 582 |
| net_profit_factor | 0.2644 |
| net_win_rate | 0.4175 |
| gross_profit_factor | 0.7764 |
| gross_win_rate | 0.4691 |
| sharpe_ratio | -10.8637 |
| sortino_ratio | -5.0250 |
| max_drawdown | 0.9730 |
| cagr | -0.9270 |
| net_avg_win | 14.3781 |
| net_avg_loss | -38.9861 |
| avg_hold_time_bars | 2.8196 |
| exposure | 0.1368 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

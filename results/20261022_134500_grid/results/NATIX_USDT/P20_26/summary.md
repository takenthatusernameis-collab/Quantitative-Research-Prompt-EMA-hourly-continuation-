# EMA Hourly Continuation — NATIX/USDT P20_26

**Symbol:** NATIX/USDT  |  **P_fast:** 20  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 601 |
| net_profit_factor | 0.1163 |
| net_win_rate | 0.2579 |
| gross_profit_factor | 0.5427 |
| gross_win_rate | 0.2928 |
| sharpe_ratio | -16.9604 |
| sortino_ratio | -8.3669 |
| max_drawdown | 0.9983 |
| cagr | -0.9902 |
| net_avg_win | 8.4739 |
| net_avg_loss | -25.3269 |
| avg_hold_time_bars | 2.7138 |
| exposure | 0.1359 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

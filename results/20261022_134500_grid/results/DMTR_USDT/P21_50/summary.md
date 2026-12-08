# EMA Hourly Continuation — DMTR/USDT P21_50

**Symbol:** DMTR/USDT  |  **P_fast:** 21  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 416 |
| net_profit_factor | 0.4496 |
| net_win_rate | 0.4303 |
| gross_profit_factor | 0.8637 |
| gross_win_rate | 0.4471 |
| sharpe_ratio | -6.9894 |
| sortino_ratio | -2.7017 |
| max_drawdown | 0.8517 |
| cagr | -0.7440 |
| net_avg_win | 38.5714 |
| net_avg_loss | -64.7999 |
| avg_hold_time_bars | 5.5601 |
| exposure | 0.1928 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

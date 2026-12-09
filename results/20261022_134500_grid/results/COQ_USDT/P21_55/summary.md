# EMA Hourly Continuation — COQ/USDT P21_55

**Symbol:** COQ/USDT  |  **P_fast:** 21  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 614 |
| net_profit_factor | 0.4808 |
| net_win_rate | 0.3534 |
| gross_profit_factor | 0.7440 |
| gross_win_rate | 0.3599 |
| sharpe_ratio | -10.3054 |
| sortino_ratio | -4.8749 |
| max_drawdown | 0.9635 |
| cagr | -0.9074 |
| net_avg_win | 41.0282 |
| net_avg_loss | -46.6479 |
| avg_hold_time_bars | 4.7085 |
| exposure | 0.2409 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

# EMA Hourly Continuation — DAO/USDT P50_89

**Symbol:** DAO/USDT  |  **P_fast:** 50  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 549 |
| net_profit_factor | 0.1425 |
| net_win_rate | 0.2277 |
| gross_profit_factor | 0.3176 |
| gross_win_rate | 0.2514 |
| sharpe_ratio | -15.9148 |
| sortino_ratio | -7.3836 |
| max_drawdown | 0.9942 |
| cagr | -0.9765 |
| net_avg_win | 13.2156 |
| net_avg_loss | -27.3426 |
| avg_hold_time_bars | 4.1512 |
| exposure | 0.1899 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

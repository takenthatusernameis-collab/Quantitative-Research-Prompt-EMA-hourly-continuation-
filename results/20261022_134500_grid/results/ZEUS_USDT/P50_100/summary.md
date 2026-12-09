# EMA Hourly Continuation — ZEUS/USDT P50_100

**Symbol:** ZEUS/USDT  |  **P_fast:** 50  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 513 |
| net_profit_factor | 0.4698 |
| net_win_rate | 0.3372 |
| gross_profit_factor | 0.7035 |
| gross_win_rate | 0.3431 |
| sharpe_ratio | -9.9907 |
| sortino_ratio | -4.3224 |
| max_drawdown | 0.9498 |
| cagr | -0.8778 |
| net_avg_win | 48.3377 |
| net_avg_loss | -52.3552 |
| avg_hold_time_bars | 4.4815 |
| exposure | 0.1916 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

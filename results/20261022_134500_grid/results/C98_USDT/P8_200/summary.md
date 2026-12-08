# EMA Hourly Continuation — C98/USDT P8_200

**Symbol:** C98/USDT  |  **P_fast:** 8  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 130 |
| net_profit_factor | 0.7547 |
| net_win_rate | 0.5077 |
| gross_profit_factor | 1.0355 |
| gross_win_rate | 0.5154 |
| sharpe_ratio | -1.2000 |
| sortino_ratio | -0.2607 |
| max_drawdown | 0.2460 |
| cagr | -0.1176 |
| net_avg_win | 73.4339 |
| net_avg_loss | -100.3463 |
| avg_hold_time_bars | 79.6231 |
| exposure | 0.8626 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

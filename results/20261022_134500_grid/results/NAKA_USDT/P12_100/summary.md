# EMA Hourly Continuation — NAKA/USDT P12_100

**Symbol:** NAKA/USDT  |  **P_fast:** 12  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 322 |
| net_profit_factor | 0.6287 |
| net_win_rate | 0.4565 |
| gross_profit_factor | 0.9429 |
| gross_win_rate | 0.4689 |
| sharpe_ratio | -4.3623 |
| sortino_ratio | -1.4619 |
| max_drawdown | 0.7084 |
| cagr | -0.5247 |
| net_avg_win | 73.6151 |
| net_avg_loss | -98.3529 |
| avg_hold_time_bars | 22.2888 |
| exposure | 0.5981 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

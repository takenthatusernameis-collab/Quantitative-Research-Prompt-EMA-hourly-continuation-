# EMA Hourly Continuation — GOAT/USDT P50_89

**Symbol:** GOAT/USDT  |  **P_fast:** 50  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 381 |
| net_profit_factor | 0.4951 |
| net_win_rate | 0.4619 |
| gross_profit_factor | 0.8445 |
| gross_win_rate | 0.4672 |
| sharpe_ratio | -5.4559 |
| sortino_ratio | -2.0203 |
| max_drawdown | 0.7437 |
| cagr | -0.6239 |
| net_avg_win | 41.2719 |
| net_avg_loss | -71.5749 |
| avg_hold_time_bars | 5.4593 |
| exposure | 0.1719 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

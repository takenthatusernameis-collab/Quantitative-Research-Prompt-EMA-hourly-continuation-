# EMA Hourly Continuation — COQ/USDT P50_100

**Symbol:** COQ/USDT  |  **P_fast:** 50  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 408 |
| net_profit_factor | 0.3926 |
| net_win_rate | 0.3407 |
| gross_profit_factor | 0.6015 |
| gross_win_rate | 0.3431 |
| sharpe_ratio | -8.7652 |
| sortino_ratio | -3.4107 |
| max_drawdown | 0.8974 |
| cagr | -0.8063 |
| net_avg_win | 41.5880 |
| net_avg_loss | -54.7387 |
| avg_hold_time_bars | 4.4216 |
| exposure | 0.1503 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

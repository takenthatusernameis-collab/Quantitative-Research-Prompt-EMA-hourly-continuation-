# EMA Hourly Continuation — WOD/USDT P8_200

**Symbol:** WOD/USDT  |  **P_fast:** 8  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 199 |
| net_profit_factor | 0.5772 |
| net_win_rate | 0.4422 |
| gross_profit_factor | 0.8339 |
| gross_win_rate | 0.4472 |
| sharpe_ratio | -3.3367 |
| sortino_ratio | -0.8740 |
| max_drawdown | 0.4563 |
| cagr | -0.3545 |
| net_avg_win | 69.9463 |
| net_avg_loss | -96.0785 |
| avg_hold_time_bars | 49.2111 |
| exposure | 0.8161 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

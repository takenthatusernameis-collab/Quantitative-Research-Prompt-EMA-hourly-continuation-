# EMA Hourly Continuation — ZEUS/USDT P12_21

**Symbol:** ZEUS/USDT  |  **P_fast:** 12  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 1056 |
| net_profit_factor | 0.3734 |
| net_win_rate | 0.3485 |
| gross_profit_factor | 0.7019 |
| gross_win_rate | 0.3598 |
| sharpe_ratio | -15.8901 |
| sortino_ratio | -9.8524 |
| max_drawdown | 0.9989 |
| cagr | -0.9931 |
| net_avg_win | 16.1765 |
| net_avg_loss | -23.1715 |
| avg_hold_time_bars | 2.3125 |
| exposure | 0.2035 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

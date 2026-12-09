# EMA Hourly Continuation — STORJ/USDT P8_12

**Symbol:** STORJ/USDT  |  **P_fast:** 8  |  **P_slow:** 12

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 989 |
| net_profit_factor | 0.1987 |
| net_win_rate | 0.3225 |
| gross_profit_factor | 0.7842 |
| gross_win_rate | 0.3953 |
| sharpe_ratio | -19.0407 |
| sortino_ratio | -11.7756 |
| max_drawdown | 0.9998 |
| cagr | -0.9977 |
| net_avg_win | 7.7706 |
| net_avg_loss | -18.6216 |
| avg_hold_time_bars | 2.3883 |
| exposure | 0.1968 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

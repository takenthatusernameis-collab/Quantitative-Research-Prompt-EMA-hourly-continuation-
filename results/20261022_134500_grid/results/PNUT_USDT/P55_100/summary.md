# EMA Hourly Continuation — PNUT/USDT P55_100

**Symbol:** PNUT/USDT  |  **P_fast:** 55  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 379 |
| net_profit_factor | 0.5140 |
| net_win_rate | 0.4327 |
| gross_profit_factor | 0.8988 |
| gross_win_rate | 0.4485 |
| sharpe_ratio | -6.2721 |
| sortino_ratio | -2.3316 |
| max_drawdown | 0.7964 |
| cagr | -0.6790 |
| net_avg_win | 51.0697 |
| net_avg_loss | -75.7836 |
| avg_hold_time_bars | 6.3166 |
| exposure | 0.1979 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

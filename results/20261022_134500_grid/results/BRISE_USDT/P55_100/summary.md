# EMA Hourly Continuation — BRISE/USDT P55_100

**Symbol:** BRISE/USDT  |  **P_fast:** 55  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 419 |
| net_profit_factor | 0.3024 |
| net_win_rate | 0.3007 |
| gross_profit_factor | 0.5100 |
| gross_win_rate | 0.3031 |
| sharpe_ratio | -10.5406 |
| sortino_ratio | -4.2053 |
| max_drawdown | 0.9341 |
| cagr | -0.8624 |
| net_avg_win | 32.1373 |
| net_avg_loss | -45.6948 |
| avg_hold_time_bars | 4.1838 |
| exposure | 0.1461 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

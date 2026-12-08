# EMA Hourly Continuation — PEAQ/USDT P8_50

**Symbol:** PEAQ/USDT  |  **P_fast:** 8  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 583 |
| net_profit_factor | 0.5739 |
| net_win_rate | 0.4597 |
| gross_profit_factor | 0.8328 |
| gross_win_rate | 0.4631 |
| sharpe_ratio | -5.3964 |
| sortino_ratio | -2.4727 |
| max_drawdown | 0.8210 |
| cagr | -0.6944 |
| net_avg_win | 40.3473 |
| net_avg_loss | -59.8154 |
| avg_hold_time_bars | 9.7873 |
| exposure | 0.4755 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

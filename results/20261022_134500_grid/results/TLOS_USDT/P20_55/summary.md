# EMA Hourly Continuation — TLOS/USDT P20_55

**Symbol:** TLOS/USDT  |  **P_fast:** 20  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 353 |
| net_profit_factor | 0.3742 |
| net_win_rate | 0.4278 |
| gross_profit_factor | 0.8328 |
| gross_win_rate | 0.4504 |
| sharpe_ratio | -7.6289 |
| sortino_ratio | -2.7476 |
| max_drawdown | 0.8603 |
| cagr | -0.7579 |
| net_avg_win | 33.9264 |
| net_avg_loss | -67.7711 |
| avg_hold_time_bars | 8.7167 |
| exposure | 0.2564 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

# EMA Hourly Continuation — TOKEN/USDT P8_200

**Symbol:** TOKEN/USDT  |  **P_fast:** 8  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 248 |
| net_profit_factor | 0.5747 |
| net_win_rate | 0.4637 |
| gross_profit_factor | 0.8955 |
| gross_win_rate | 0.4677 |
| sharpe_ratio | -3.5676 |
| sortino_ratio | -1.0591 |
| max_drawdown | 0.5447 |
| cagr | -0.4037 |
| net_avg_win | 59.6255 |
| net_avg_loss | -89.7131 |
| avg_hold_time_bars | 36.9355 |
| exposure | 0.7633 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

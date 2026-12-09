# EMA Hourly Continuation — DAO/USDT P89_200

**Symbol:** DAO/USDT  |  **P_fast:** 89  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 309 |
| net_profit_factor | 0.1713 |
| net_win_rate | 0.2654 |
| gross_profit_factor | 0.3405 |
| gross_win_rate | 0.2783 |
| sharpe_ratio | -9.9855 |
| sortino_ratio | -3.4055 |
| max_drawdown | 0.8992 |
| cagr | -0.8109 |
| net_avg_win | 22.6365 |
| net_avg_loss | -47.7311 |
| avg_hold_time_bars | 10.5340 |
| exposure | 0.2712 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

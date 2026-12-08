# EMA Hourly Continuation — MAV/USDT P144_200

**Symbol:** MAV/USDT  |  **P_fast:** 144  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 212 |
| net_profit_factor | 0.6898 |
| net_win_rate | 0.5189 |
| gross_profit_factor | 1.0800 |
| gross_win_rate | 0.5189 |
| sharpe_ratio | -2.2508 |
| sortino_ratio | -0.6289 |
| max_drawdown | 0.3491 |
| cagr | -0.2560 |
| net_avg_win | 67.7537 |
| net_avg_loss | -105.9312 |
| avg_hold_time_bars | 8.5000 |
| exposure | 0.1490 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

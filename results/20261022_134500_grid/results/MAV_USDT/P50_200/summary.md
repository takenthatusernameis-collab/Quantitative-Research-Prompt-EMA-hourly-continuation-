# EMA Hourly Continuation — MAV/USDT P50_200

**Symbol:** MAV/USDT  |  **P_fast:** 50  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 208 |
| net_profit_factor | 0.7223 |
| net_win_rate | 0.4952 |
| gross_profit_factor | 1.0102 |
| gross_win_rate | 0.5000 |
| sharpe_ratio | -2.0113 |
| sortino_ratio | -0.5581 |
| max_drawdown | 0.3390 |
| cagr | -0.2278 |
| net_avg_win | 75.7991 |
| net_avg_loss | -102.9435 |
| avg_hold_time_bars | 25.1875 |
| exposure | 0.4330 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

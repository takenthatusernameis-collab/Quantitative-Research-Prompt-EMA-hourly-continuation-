# EMA Hourly Continuation — MAV/USDT P8_200

**Symbol:** MAV/USDT  |  **P_fast:** 8  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 223 |
| net_profit_factor | 0.6451 |
| net_win_rate | 0.4529 |
| gross_profit_factor | 0.8381 |
| gross_win_rate | 0.4529 |
| sharpe_ratio | -2.8106 |
| sortino_ratio | -0.7995 |
| max_drawdown | 0.4251 |
| cagr | -0.3108 |
| net_avg_win | 72.3457 |
| net_avg_loss | -92.8383 |
| avg_hold_time_bars | 40.9955 |
| exposure | 0.7557 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

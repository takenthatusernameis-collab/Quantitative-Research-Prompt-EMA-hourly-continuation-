# EMA Hourly Continuation — MAV/USDT P100_200

**Symbol:** MAV/USDT  |  **P_fast:** 100  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 221 |
| net_profit_factor | 0.7859 |
| net_win_rate | 0.5204 |
| gross_profit_factor | 1.0894 |
| gross_win_rate | 0.5204 |
| sharpe_ratio | -1.5174 |
| sortino_ratio | -0.4378 |
| max_drawdown | 0.3073 |
| cagr | -0.1830 |
| net_avg_win | 77.7439 |
| net_avg_loss | -107.3251 |
| avg_hold_time_bars | 12.4344 |
| exposure | 0.2271 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

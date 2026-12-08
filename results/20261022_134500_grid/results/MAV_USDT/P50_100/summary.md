# EMA Hourly Continuation — MAV/USDT P50_100

**Symbol:** MAV/USDT  |  **P_fast:** 50  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 307 |
| net_profit_factor | 0.4607 |
| net_win_rate | 0.4235 |
| gross_profit_factor | 0.7762 |
| gross_win_rate | 0.4430 |
| sharpe_ratio | -5.3952 |
| sortino_ratio | -1.8060 |
| max_drawdown | 0.6977 |
| cagr | -0.5746 |
| net_avg_win | 45.5166 |
| net_avg_loss | -72.5716 |
| avg_hold_time_bars | 9.1173 |
| exposure | 0.2314 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

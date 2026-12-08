# EMA Hourly Continuation — MBL/USDT P21_144

**Symbol:** MBL/USDT  |  **P_fast:** 21  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 370 |
| net_profit_factor | 0.3645 |
| net_win_rate | 0.3811 |
| gross_profit_factor | 0.6315 |
| gross_win_rate | 0.3919 |
| sharpe_ratio | -7.6314 |
| sortino_ratio | -2.8019 |
| max_drawdown | 0.8512 |
| cagr | -0.7453 |
| net_avg_win | 34.5270 |
| net_avg_loss | -58.3234 |
| avg_hold_time_bars | 17.2027 |
| exposure | 0.5261 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

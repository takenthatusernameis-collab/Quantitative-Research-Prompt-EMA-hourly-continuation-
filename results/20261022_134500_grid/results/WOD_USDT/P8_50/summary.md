# EMA Hourly Continuation — WOD/USDT P8_50

**Symbol:** WOD/USDT  |  **P_fast:** 8  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 560 |
| net_profit_factor | 0.4352 |
| net_win_rate | 0.4286 |
| gross_profit_factor | 0.9036 |
| gross_win_rate | 0.4554 |
| sharpe_ratio | -7.6766 |
| sortino_ratio | -3.4174 |
| max_drawdown | 0.9103 |
| cagr | -0.8247 |
| net_avg_win | 29.1460 |
| net_avg_loss | -50.2318 |
| avg_hold_time_bars | 9.6571 |
| exposure | 0.4507 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

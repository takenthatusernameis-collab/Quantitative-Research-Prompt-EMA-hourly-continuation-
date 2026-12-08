# EMA Hourly Continuation — ADX/USDT P89_100

**Symbol:** ADX/USDT  |  **P_fast:** 89  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 294 |
| net_profit_factor | 0.2372 |
| net_win_rate | 0.4082 |
| gross_profit_factor | 0.9916 |
| gross_win_rate | 0.4694 |
| sharpe_ratio | -9.4506 |
| sortino_ratio | -3.2338 |
| max_drawdown | 0.9160 |
| cagr | -0.8335 |
| net_avg_win | 23.6912 |
| net_avg_loss | -68.8765 |
| avg_hold_time_bars | 2.4150 |
| exposure | 0.0592 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

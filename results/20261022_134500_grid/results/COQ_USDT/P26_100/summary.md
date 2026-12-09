# EMA Hourly Continuation — COQ/USDT P26_100

**Symbol:** COQ/USDT  |  **P_fast:** 26  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 440 |
| net_profit_factor | 0.5080 |
| net_win_rate | 0.3773 |
| gross_profit_factor | 0.7179 |
| gross_win_rate | 0.3773 |
| sharpe_ratio | -7.4378 |
| sortino_ratio | -2.9711 |
| max_drawdown | 0.8640 |
| cagr | -0.7613 |
| net_avg_win | 53.4559 |
| net_avg_loss | -63.7538 |
| avg_hold_time_bars | 9.1227 |
| exposure | 0.3345 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

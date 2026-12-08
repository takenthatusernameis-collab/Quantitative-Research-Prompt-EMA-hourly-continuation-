# EMA Hourly Continuation — ELA/USDT P20_200

**Symbol:** ELA/USDT  |  **P_fast:** 20  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 286 |
| net_profit_factor | 0.4478 |
| net_win_rate | 0.3881 |
| gross_profit_factor | 0.6411 |
| gross_win_rate | 0.3916 |
| sharpe_ratio | -5.4574 |
| sortino_ratio | -1.7477 |
| max_drawdown | 0.6899 |
| cagr | -0.5720 |
| net_avg_win | 50.2202 |
| net_avg_loss | -71.1265 |
| avg_hold_time_bars | 25.6014 |
| exposure | 0.6102 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

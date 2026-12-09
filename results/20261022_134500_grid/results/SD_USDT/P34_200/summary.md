# EMA Hourly Continuation — SD/USDT P34_200

**Symbol:** SD/USDT  |  **P_fast:** 34  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 269 |
| net_profit_factor | 0.5010 |
| net_win_rate | 0.4275 |
| gross_profit_factor | 0.6941 |
| gross_win_rate | 0.4275 |
| sharpe_ratio | -4.1801 |
| sortino_ratio | -1.3022 |
| max_drawdown | 0.6034 |
| cagr | -0.4561 |
| net_avg_win | 49.6509 |
| net_avg_loss | -74.0070 |
| avg_hold_time_bars | 20.0446 |
| exposure | 0.4457 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

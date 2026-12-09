# EMA Hourly Continuation — KRL/USDT P8_26

**Symbol:** KRL/USDT  |  **P_fast:** 8  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 391 |
| net_profit_factor | 0.1962 |
| net_win_rate | 0.3299 |
| gross_profit_factor | 0.8762 |
| gross_win_rate | 0.4783 |
| sharpe_ratio | -12.2925 |
| sortino_ratio | -4.9553 |
| max_drawdown | 0.9752 |
| cagr | -0.9327 |
| net_avg_win | 18.4475 |
| net_avg_loss | -46.3034 |
| avg_hold_time_bars | 13.0205 |
| exposure | 0.4243 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

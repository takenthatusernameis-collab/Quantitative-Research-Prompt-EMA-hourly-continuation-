# EMA Hourly Continuation — STORJ/USDT P34_55

**Symbol:** STORJ/USDT  |  **P_fast:** 34  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 546 |
| net_profit_factor | 0.3035 |
| net_win_rate | 0.3608 |
| gross_profit_factor | 0.8270 |
| gross_win_rate | 0.3993 |
| sharpe_ratio | -11.2722 |
| sortino_ratio | -5.1155 |
| max_drawdown | 0.9685 |
| cagr | -0.9185 |
| net_avg_win | 21.4089 |
| net_avg_loss | -39.8141 |
| avg_hold_time_bars | 3.6667 |
| exposure | 0.1668 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

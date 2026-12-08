# EMA Hourly Continuation — VIRTUAL/USDT P8_55

**Symbol:** VIRTUAL/USDT  |  **P_fast:** 8  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 558 |
| net_profit_factor | 0.6031 |
| net_win_rate | 0.4821 |
| gross_profit_factor | 0.9063 |
| gross_win_rate | 0.4857 |
| sharpe_ratio | -4.6955 |
| sortino_ratio | -2.1024 |
| max_drawdown | 0.7697 |
| cagr | -0.6367 |
| net_avg_win | 42.5305 |
| net_avg_loss | -65.6415 |
| avg_hold_time_bars | 10.9839 |
| exposure | 0.5066 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

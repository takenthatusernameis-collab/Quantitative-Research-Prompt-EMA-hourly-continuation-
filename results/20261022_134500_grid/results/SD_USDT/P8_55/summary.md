# EMA Hourly Continuation — SD/USDT P8_55

**Symbol:** SD/USDT  |  **P_fast:** 8  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 574 |
| net_profit_factor | 0.4536 |
| net_win_rate | 0.4146 |
| gross_profit_factor | 0.7495 |
| gross_win_rate | 0.4268 |
| sharpe_ratio | -7.8124 |
| sortino_ratio | -3.5477 |
| max_drawdown | 0.9137 |
| cagr | -0.8218 |
| net_avg_win | 31.6643 |
| net_avg_loss | -49.4418 |
| avg_hold_time_bars | 9.7927 |
| exposure | 0.4647 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

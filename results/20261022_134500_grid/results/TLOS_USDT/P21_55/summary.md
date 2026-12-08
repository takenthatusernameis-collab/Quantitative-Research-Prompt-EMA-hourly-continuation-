# EMA Hourly Continuation — TLOS/USDT P21_55

**Symbol:** TLOS/USDT  |  **P_fast:** 21  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 347 |
| net_profit_factor | 0.3839 |
| net_win_rate | 0.4323 |
| gross_profit_factor | 0.8672 |
| gross_win_rate | 0.4553 |
| sharpe_ratio | -7.4645 |
| sortino_ratio | -2.6648 |
| max_drawdown | 0.8505 |
| cagr | -0.7456 |
| net_avg_win | 35.1728 |
| net_avg_loss | -69.7575 |
| avg_hold_time_bars | 8.3429 |
| exposure | 0.2412 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

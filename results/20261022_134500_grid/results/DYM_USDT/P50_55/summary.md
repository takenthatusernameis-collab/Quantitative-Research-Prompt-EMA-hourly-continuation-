# EMA Hourly Continuation — DYM/USDT P50_55

**Symbol:** DYM/USDT  |  **P_fast:** 50  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 375 |
| net_profit_factor | 0.3789 |
| net_win_rate | 0.4800 |
| gross_profit_factor | 1.2150 |
| gross_win_rate | 0.5333 |
| sharpe_ratio | -7.3912 |
| sortino_ratio | -2.7527 |
| max_drawdown | 0.8543 |
| cagr | -0.7544 |
| net_avg_win | 28.9381 |
| net_avg_loss | -70.5001 |
| avg_hold_time_bars | 2.9227 |
| exposure | 0.0913 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

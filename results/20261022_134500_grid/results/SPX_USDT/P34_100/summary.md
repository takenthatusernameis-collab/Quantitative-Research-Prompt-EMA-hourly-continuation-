# EMA Hourly Continuation — SPX/USDT P34_100

**Symbol:** SPX/USDT  |  **P_fast:** 34  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 411 |
| net_profit_factor | 0.5666 |
| net_win_rate | 0.4453 |
| gross_profit_factor | 0.8478 |
| gross_win_rate | 0.4477 |
| sharpe_ratio | -5.3808 |
| sortino_ratio | -2.0531 |
| max_drawdown | 0.7520 |
| cagr | -0.6333 |
| net_avg_win | 53.5599 |
| net_avg_loss | -75.8734 |
| avg_hold_time_bars | 7.4258 |
| exposure | 0.2523 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

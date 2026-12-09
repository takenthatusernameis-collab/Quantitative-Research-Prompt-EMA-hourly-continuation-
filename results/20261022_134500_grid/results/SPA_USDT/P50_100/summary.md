# EMA Hourly Continuation — SPA/USDT P50_100

**Symbol:** SPA/USDT  |  **P_fast:** 50  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 382 |
| net_profit_factor | 0.3326 |
| net_win_rate | 0.3822 |
| gross_profit_factor | 0.6287 |
| gross_win_rate | 0.3927 |
| sharpe_ratio | -8.3418 |
| sortino_ratio | -3.1595 |
| max_drawdown | 0.8785 |
| cagr | -0.7824 |
| net_avg_win | 29.9060 |
| net_avg_loss | -55.6289 |
| avg_hold_time_bars | 7.1021 |
| exposure | 0.2261 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

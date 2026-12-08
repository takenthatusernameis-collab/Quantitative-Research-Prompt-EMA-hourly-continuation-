# EMA Hourly Continuation — C98/USDT P20_89

**Symbol:** C98/USDT  |  **P_fast:** 20  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 366 |
| net_profit_factor | 0.5533 |
| net_win_rate | 0.4536 |
| gross_profit_factor | 0.8452 |
| gross_win_rate | 0.4645 |
| sharpe_ratio | -4.5422 |
| sortino_ratio | -1.6617 |
| max_drawdown | 0.6691 |
| cagr | -0.5443 |
| net_avg_win | 49.1857 |
| net_avg_loss | -73.7856 |
| avg_hold_time_bars | 13.9399 |
| exposure | 0.4252 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

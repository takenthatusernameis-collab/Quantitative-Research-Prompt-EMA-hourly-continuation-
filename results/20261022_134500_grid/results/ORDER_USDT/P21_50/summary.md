# EMA Hourly Continuation — ORDER/USDT P21_50

**Symbol:** ORDER/USDT  |  **P_fast:** 21  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 501 |
| net_profit_factor | 0.4865 |
| net_win_rate | 0.4331 |
| gross_profit_factor | 0.8350 |
| gross_win_rate | 0.4551 |
| sharpe_ratio | -7.1154 |
| sortino_ratio | -3.0475 |
| max_drawdown | 0.8703 |
| cagr | -0.7699 |
| net_avg_win | 37.8274 |
| net_avg_loss | -59.4082 |
| avg_hold_time_bars | 5.6347 |
| exposure | 0.2352 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

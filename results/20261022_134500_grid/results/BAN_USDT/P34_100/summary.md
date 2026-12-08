# EMA Hourly Continuation — BAN/USDT P34_100

**Symbol:** BAN/USDT  |  **P_fast:** 34  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 386 |
| net_profit_factor | 0.4122 |
| net_win_rate | 0.4041 |
| gross_profit_factor | 0.7563 |
| gross_win_rate | 0.4326 |
| sharpe_ratio | -7.4596 |
| sortino_ratio | -2.7449 |
| max_drawdown | 0.8601 |
| cagr | -0.7556 |
| net_avg_win | 38.4330 |
| net_avg_loss | -63.2349 |
| avg_hold_time_bars | 10.0725 |
| exposure | 0.3240 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

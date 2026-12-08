# EMA Hourly Continuation — ADX/USDT P26_55

**Symbol:** ADX/USDT  |  **P_fast:** 26  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 397 |
| net_profit_factor | 0.3725 |
| net_win_rate | 0.4534 |
| gross_profit_factor | 0.8813 |
| gross_win_rate | 0.4761 |
| sharpe_ratio | -7.5487 |
| sortino_ratio | -2.9156 |
| max_drawdown | 0.8629 |
| cagr | -0.7604 |
| net_avg_win | 28.3157 |
| net_avg_loss | -63.0604 |
| avg_hold_time_bars | 5.4257 |
| exposure | 0.1795 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

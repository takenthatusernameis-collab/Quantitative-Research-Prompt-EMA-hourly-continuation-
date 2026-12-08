# EMA Hourly Continuation — COW/USDT P34_55

**Symbol:** COW/USDT  |  **P_fast:** 34  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 437 |
| net_profit_factor | 0.3903 |
| net_win_rate | 0.4302 |
| gross_profit_factor | 0.8645 |
| gross_win_rate | 0.4577 |
| sharpe_ratio | -7.8499 |
| sortino_ratio | -3.1331 |
| max_drawdown | 0.8900 |
| cagr | -0.7943 |
| net_avg_win | 30.2148 |
| net_avg_loss | -58.4505 |
| avg_hold_time_bars | 4.6934 |
| exposure | 0.1695 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

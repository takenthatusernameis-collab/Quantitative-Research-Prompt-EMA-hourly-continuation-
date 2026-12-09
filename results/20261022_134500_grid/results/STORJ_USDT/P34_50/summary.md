# EMA Hourly Continuation — STORJ/USDT P34_50

**Symbol:** STORJ/USDT  |  **P_fast:** 34  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 559 |
| net_profit_factor | 0.2746 |
| net_win_rate | 0.3542 |
| gross_profit_factor | 0.8546 |
| gross_win_rate | 0.4025 |
| sharpe_ratio | -12.0924 |
| sortino_ratio | -5.5690 |
| max_drawdown | 0.9779 |
| cagr | -0.9372 |
| net_avg_win | 18.6845 |
| net_avg_loss | -37.3240 |
| avg_hold_time_bars | 3.2862 |
| exposure | 0.1531 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

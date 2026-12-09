# EMA Hourly Continuation — HFT/USDT P50_100

**Symbol:** HFT/USDT  |  **P_fast:** 50  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 397 |
| net_profit_factor | 0.5428 |
| net_win_rate | 0.4509 |
| gross_profit_factor | 0.8440 |
| gross_win_rate | 0.4534 |
| sharpe_ratio | -5.0153 |
| sortino_ratio | -1.8988 |
| max_drawdown | 0.7151 |
| cagr | -0.5946 |
| net_avg_win | 47.2593 |
| net_avg_loss | -71.4919 |
| avg_hold_time_bars | 5.4282 |
| exposure | 0.1781 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

# EMA Hourly Continuation — TOKEN/USDT P8_100

**Symbol:** TOKEN/USDT  |  **P_fast:** 8  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 379 |
| net_profit_factor | 0.6029 |
| net_win_rate | 0.4855 |
| gross_profit_factor | 0.9469 |
| gross_win_rate | 0.4934 |
| sharpe_ratio | -3.7822 |
| sortino_ratio | -1.3920 |
| max_drawdown | 0.6044 |
| cagr | -0.4919 |
| net_avg_win | 49.8790 |
| net_avg_loss | -78.0595 |
| avg_hold_time_bars | 21.0923 |
| exposure | 0.6662 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

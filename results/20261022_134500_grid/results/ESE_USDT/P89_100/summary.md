# EMA Hourly Continuation — ESE/USDT P89_100

**Symbol:** ESE/USDT  |  **P_fast:** 89  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 611 |
| net_profit_factor | 0.2324 |
| net_win_rate | 0.3388 |
| gross_profit_factor | 0.5747 |
| gross_win_rate | 0.3617 |
| sharpe_ratio | -9.9112 |
| sortino_ratio | -3.5169 |
| max_drawdown | 0.9905 |
| cagr | -0.8427 |
| net_avg_win | 14.4880 |
| net_avg_loss | -31.9380 |
| avg_hold_time_bars | 3.4026 |
| exposure | 0.0945 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

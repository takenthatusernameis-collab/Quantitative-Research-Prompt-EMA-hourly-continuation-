# EMA Hourly Continuation — MAPO/USDT P26_100

**Symbol:** MAPO/USDT  |  **P_fast:** 26  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 313 |
| net_profit_factor | 0.3312 |
| net_win_rate | 0.3770 |
| gross_profit_factor | 0.6816 |
| gross_win_rate | 0.3834 |
| sharpe_ratio | -8.1784 |
| sortino_ratio | -2.7705 |
| max_drawdown | 0.8647 |
| cagr | -0.7577 |
| net_avg_win | 35.9453 |
| net_avg_loss | -65.6764 |
| avg_hold_time_bars | 14.3227 |
| exposure | 0.3736 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

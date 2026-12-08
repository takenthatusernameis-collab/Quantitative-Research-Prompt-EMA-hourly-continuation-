# EMA Hourly Continuation — TOSHI/USDT P26_50

**Symbol:** TOSHI/USDT  |  **P_fast:** 26  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 535 |
| net_profit_factor | 0.4313 |
| net_win_rate | 0.4262 |
| gross_profit_factor | 0.7906 |
| gross_win_rate | 0.4411 |
| sharpe_ratio | -8.8650 |
| sortino_ratio | -3.8979 |
| max_drawdown | 0.9352 |
| cagr | -0.8612 |
| net_avg_win | 31.0860 |
| net_avg_loss | -53.5289 |
| avg_hold_time_bars | 3.8748 |
| exposure | 0.1713 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

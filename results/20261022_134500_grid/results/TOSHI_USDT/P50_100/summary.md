# EMA Hourly Continuation — TOSHI/USDT P50_100

**Symbol:** TOSHI/USDT  |  **P_fast:** 50  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 380 |
| net_profit_factor | 0.5194 |
| net_win_rate | 0.4395 |
| gross_profit_factor | 0.8770 |
| gross_win_rate | 0.4500 |
| sharpe_ratio | -6.3297 |
| sortino_ratio | -2.3415 |
| max_drawdown | 0.7984 |
| cagr | -0.6823 |
| net_avg_win | 51.4295 |
| net_avg_loss | -77.6362 |
| avg_hold_time_bars | 5.5474 |
| exposure | 0.1742 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

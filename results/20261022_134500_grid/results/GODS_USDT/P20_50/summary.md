# EMA Hourly Continuation — GODS/USDT P20_50

**Symbol:** GODS/USDT  |  **P_fast:** 20  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 434 |
| net_profit_factor | 0.3852 |
| net_win_rate | 0.4470 |
| gross_profit_factor | 0.8202 |
| gross_win_rate | 0.4770 |
| sharpe_ratio | -7.1453 |
| sortino_ratio | -2.8348 |
| max_drawdown | 0.8568 |
| cagr | -0.7567 |
| net_avg_win | 27.6401 |
| net_avg_loss | -57.9977 |
| avg_hold_time_bars | 6.2604 |
| exposure | 0.2264 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

# EMA Hourly Continuation — MAPO/USDT P8_50

**Symbol:** MAPO/USDT  |  **P_fast:** 8  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 378 |
| net_profit_factor | 0.2254 |
| net_win_rate | 0.3413 |
| gross_profit_factor | 0.7661 |
| gross_win_rate | 0.3968 |
| sharpe_ratio | -11.2008 |
| sortino_ratio | -4.2626 |
| max_drawdown | 0.9634 |
| cagr | -0.9070 |
| net_avg_win | 21.6841 |
| net_avg_loss | -49.8435 |
| avg_hold_time_bars | 20.1825 |
| exposure | 0.6358 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

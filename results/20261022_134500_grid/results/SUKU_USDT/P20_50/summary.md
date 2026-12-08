# EMA Hourly Continuation — SUKU/USDT P20_50

**Symbol:** SUKU/USDT  |  **P_fast:** 20  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 860 |
| net_profit_factor | 0.4674 |
| net_win_rate | 0.4093 |
| gross_profit_factor | 0.9081 |
| gross_win_rate | 0.4267 |
| sharpe_ratio | -8.0246 |
| sortino_ratio | -3.3312 |
| max_drawdown | 0.9833 |
| cagr | -0.8013 |
| net_avg_win | 24.5010 |
| net_avg_loss | -36.3219 |
| avg_hold_time_bars | 6.1767 |
| exposure | 0.2415 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

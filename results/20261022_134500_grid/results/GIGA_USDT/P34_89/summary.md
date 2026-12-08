# EMA Hourly Continuation — GIGA/USDT P34_89

**Symbol:** GIGA/USDT  |  **P_fast:** 34  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 395 |
| net_profit_factor | 0.4961 |
| net_win_rate | 0.4000 |
| gross_profit_factor | 0.7380 |
| gross_win_rate | 0.4101 |
| sharpe_ratio | -6.3616 |
| sortino_ratio | -2.4029 |
| max_drawdown | 0.7970 |
| cagr | -0.6831 |
| net_avg_win | 49.5703 |
| net_avg_loss | -66.6106 |
| avg_hold_time_bars | 7.8608 |
| exposure | 0.2566 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

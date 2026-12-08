# EMA Hourly Continuation — GIGA/USDT P12_144

**Symbol:** GIGA/USDT  |  **P_fast:** 12  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 330 |
| net_profit_factor | 0.5657 |
| net_win_rate | 0.4182 |
| gross_profit_factor | 0.7602 |
| gross_win_rate | 0.4182 |
| sharpe_ratio | -4.7499 |
| sortino_ratio | -1.6339 |
| max_drawdown | 0.6657 |
| cagr | -0.5393 |
| net_avg_win | 62.0314 |
| net_avg_loss | -78.8109 |
| avg_hold_time_bars | 23.3758 |
| exposure | 0.6376 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

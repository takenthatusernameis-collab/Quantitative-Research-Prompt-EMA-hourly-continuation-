# EMA Hourly Continuation — FORT/USDT P12_55

**Symbol:** FORT/USDT  |  **P_fast:** 12  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 486 |
| net_profit_factor | 0.4985 |
| net_win_rate | 0.4300 |
| gross_profit_factor | 0.8166 |
| gross_win_rate | 0.4383 |
| sharpe_ratio | -6.3441 |
| sortino_ratio | -2.6388 |
| max_drawdown | 0.8362 |
| cagr | -0.7209 |
| net_avg_win | 39.3906 |
| net_avg_loss | -59.6257 |
| avg_hold_time_bars | 9.0267 |
| exposure | 0.3627 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

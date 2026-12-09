# EMA Hourly Continuation — LMWR/USDT P34_100

**Symbol:** LMWR/USDT  |  **P_fast:** 34  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 443 |
| net_profit_factor | 0.3911 |
| net_win_rate | 0.4334 |
| gross_profit_factor | 0.6925 |
| gross_win_rate | 0.4424 |
| sharpe_ratio | -6.7959 |
| sortino_ratio | -2.7113 |
| max_drawdown | 0.8472 |
| cagr | -0.7353 |
| net_avg_win | 28.0392 |
| net_avg_loss | -54.8383 |
| avg_hold_time_bars | 8.4718 |
| exposure | 0.3127 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

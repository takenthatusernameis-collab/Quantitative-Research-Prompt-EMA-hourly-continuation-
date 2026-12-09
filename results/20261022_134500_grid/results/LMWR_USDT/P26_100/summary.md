# EMA Hourly Continuation — LMWR/USDT P26_100

**Symbol:** LMWR/USDT  |  **P_fast:** 26  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 464 |
| net_profit_factor | 0.4599 |
| net_win_rate | 0.4483 |
| gross_profit_factor | 0.8110 |
| gross_win_rate | 0.4655 |
| sharpe_ratio | -6.2242 |
| sortino_ratio | -2.5483 |
| max_drawdown | 0.8248 |
| cagr | -0.7079 |
| net_avg_win | 33.3566 |
| net_avg_loss | -58.9269 |
| avg_hold_time_bars | 10.1422 |
| exposure | 0.3922 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

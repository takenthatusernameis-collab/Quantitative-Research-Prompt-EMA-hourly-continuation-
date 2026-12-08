# EMA Hourly Continuation — GODS/USDT P21_100

**Symbol:** GODS/USDT  |  **P_fast:** 21  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 316 |
| net_profit_factor | 0.5203 |
| net_win_rate | 0.4620 |
| gross_profit_factor | 0.8557 |
| gross_win_rate | 0.4810 |
| sharpe_ratio | -4.3580 |
| sortino_ratio | -1.4788 |
| max_drawdown | 0.6400 |
| cagr | -0.5058 |
| net_avg_win | 45.9896 |
| net_avg_loss | -75.9172 |
| avg_hold_time_bars | 14.1234 |
| exposure | 0.3719 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

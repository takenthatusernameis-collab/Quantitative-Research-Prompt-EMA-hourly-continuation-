# EMA Hourly Continuation — NATIX/USDT P8_100

**Symbol:** NATIX/USDT  |  **P_fast:** 8  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 477 |
| net_profit_factor | 0.4771 |
| net_win_rate | 0.4067 |
| gross_profit_factor | 0.7027 |
| gross_win_rate | 0.4088 |
| sharpe_ratio | -6.5075 |
| sortino_ratio | -2.6932 |
| max_drawdown | 0.8404 |
| cagr | -0.7267 |
| net_avg_win | 39.0763 |
| net_avg_loss | -56.1444 |
| avg_hold_time_bars | 14.1195 |
| exposure | 0.5613 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

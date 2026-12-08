# EMA Hourly Continuation — LUMIA/USDT P26_89

**Symbol:** LUMIA/USDT  |  **P_fast:** 26  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 307 |
| net_profit_factor | 0.6593 |
| net_win_rate | 0.4951 |
| gross_profit_factor | 0.9691 |
| gross_win_rate | 0.4984 |
| sharpe_ratio | -2.8003 |
| sortino_ratio | -0.9325 |
| max_drawdown | 0.5025 |
| cagr | -0.3583 |
| net_avg_win | 58.3259 |
| net_avg_loss | -86.7500 |
| avg_hold_time_bars | 18.9381 |
| exposure | 0.4805 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

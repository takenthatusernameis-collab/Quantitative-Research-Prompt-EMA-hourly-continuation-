# EMA Hourly Continuation — CHILLGUY/USDT P89_100

**Symbol:** CHILLGUY/USDT  |  **P_fast:** 89  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 367 |
| net_profit_factor | 0.3580 |
| net_win_rate | 0.4387 |
| gross_profit_factor | 0.8202 |
| gross_win_rate | 0.4659 |
| sharpe_ratio | -7.3594 |
| sortino_ratio | -2.7299 |
| max_drawdown | 0.8415 |
| cagr | -0.7394 |
| net_avg_win | 29.1483 |
| net_avg_loss | -63.6288 |
| avg_hold_time_bars | 2.7847 |
| exposure | 0.0852 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

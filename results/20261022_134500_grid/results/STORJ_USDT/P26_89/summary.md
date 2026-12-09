# EMA Hourly Continuation — STORJ/USDT P26_89

**Symbol:** STORJ/USDT  |  **P_fast:** 26  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 399 |
| net_profit_factor | 0.4509 |
| net_win_rate | 0.4386 |
| gross_profit_factor | 0.7793 |
| gross_win_rate | 0.4486 |
| sharpe_ratio | -5.7361 |
| sortino_ratio | -2.1884 |
| max_drawdown | 0.7726 |
| cagr | -0.6459 |
| net_avg_win | 35.6075 |
| net_avg_loss | -61.6931 |
| avg_hold_time_bars | 11.4461 |
| exposure | 0.3806 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

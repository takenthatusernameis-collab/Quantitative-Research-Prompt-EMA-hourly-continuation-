# EMA Hourly Continuation — KRL/USDT P100_144

**Symbol:** KRL/USDT  |  **P_fast:** 100  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 145 |
| net_profit_factor | 0.1467 |
| net_win_rate | 0.2897 |
| gross_profit_factor | 0.8313 |
| gross_win_rate | 0.4414 |
| sharpe_ratio | -8.4934 |
| sortino_ratio | -2.1976 |
| max_drawdown | 0.8163 |
| cagr | -0.7075 |
| net_avg_win | 33.3394 |
| net_avg_loss | -92.6563 |
| avg_hold_time_bars | 10.9517 |
| exposure | 0.1323 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

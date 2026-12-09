# EMA Hourly Continuation — STORJ/USDT P89_100

**Symbol:** STORJ/USDT  |  **P_fast:** 89  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 401 |
| net_profit_factor | 0.2298 |
| net_win_rate | 0.3541 |
| gross_profit_factor | 0.8471 |
| gross_win_rate | 0.4115 |
| sharpe_ratio | -11.1151 |
| sortino_ratio | -4.3806 |
| max_drawdown | 0.9552 |
| cagr | -0.8962 |
| net_avg_win | 20.0705 |
| net_avg_loss | -47.8802 |
| avg_hold_time_bars | 2.6284 |
| exposure | 0.0878 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

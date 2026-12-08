# EMA Hourly Continuation — XAVA/USDT P89_144

**Symbol:** XAVA/USDT  |  **P_fast:** 89  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 207 |
| net_profit_factor | 0.3558 |
| net_win_rate | 0.4444 |
| gross_profit_factor | 0.8962 |
| gross_win_rate | 0.4783 |
| sharpe_ratio | -5.4954 |
| sortino_ratio | -1.5341 |
| max_drawdown | 0.6462 |
| cagr | -0.5267 |
| net_avg_win | 38.4826 |
| net_avg_loss | -86.5276 |
| avg_hold_time_bars | 7.7391 |
| exposure | 0.1335 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

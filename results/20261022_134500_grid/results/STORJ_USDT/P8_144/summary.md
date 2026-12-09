# EMA Hourly Continuation — STORJ/USDT P8_144

**Symbol:** STORJ/USDT  |  **P_fast:** 8  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 312 |
| net_profit_factor | 0.5152 |
| net_win_rate | 0.4327 |
| gross_profit_factor | 0.7433 |
| gross_win_rate | 0.4327 |
| sharpe_ratio | -4.5576 |
| sortino_ratio | -1.5259 |
| max_drawdown | 0.6388 |
| cagr | -0.5188 |
| net_avg_win | 49.8139 |
| net_avg_loss | -73.7497 |
| avg_hold_time_bars | 27.7917 |
| exposure | 0.7226 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

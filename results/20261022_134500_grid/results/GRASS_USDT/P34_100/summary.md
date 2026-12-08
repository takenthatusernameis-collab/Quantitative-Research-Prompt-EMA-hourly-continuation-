# EMA Hourly Continuation — GRASS/USDT P34_100

**Symbol:** GRASS/USDT  |  **P_fast:** 34  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 380 |
| net_profit_factor | 0.5738 |
| net_win_rate | 0.4500 |
| gross_profit_factor | 0.8553 |
| gross_win_rate | 0.4579 |
| sharpe_ratio | -4.4868 |
| sortino_ratio | -1.6721 |
| max_drawdown | 0.6675 |
| cagr | -0.5439 |
| net_avg_win | 51.8647 |
| net_avg_loss | -73.9573 |
| avg_hold_time_bars | 9.0711 |
| exposure | 0.2873 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

# EMA Hourly Continuation — GRASS/USDT P34_200

**Symbol:** GRASS/USDT  |  **P_fast:** 34  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 264 |
| net_profit_factor | 0.5309 |
| net_win_rate | 0.4167 |
| gross_profit_factor | 0.7127 |
| gross_win_rate | 0.4242 |
| sharpe_ratio | -4.0349 |
| sortino_ratio | -1.2517 |
| max_drawdown | 0.5495 |
| cagr | -0.4413 |
| net_avg_win | 56.5444 |
| net_avg_loss | -76.0714 |
| avg_hold_time_bars | 21.2689 |
| exposure | 0.4679 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

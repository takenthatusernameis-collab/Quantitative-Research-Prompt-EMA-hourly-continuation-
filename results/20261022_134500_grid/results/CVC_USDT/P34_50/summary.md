# EMA Hourly Continuation — CVC/USDT P34_50

**Symbol:** CVC/USDT  |  **P_fast:** 34  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 369 |
| net_profit_factor | 0.3233 |
| net_win_rate | 0.4228 |
| gross_profit_factor | 0.8557 |
| gross_win_rate | 0.4499 |
| sharpe_ratio | -8.2463 |
| sortino_ratio | -3.0363 |
| max_drawdown | 0.8845 |
| cagr | -0.7904 |
| net_avg_win | 27.0226 |
| net_avg_loss | -61.2191 |
| avg_hold_time_bars | 5.7642 |
| exposure | 0.1772 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

# EMA Hourly Continuation — SPX/USDT P144_200

**Symbol:** SPX/USDT  |  **P_fast:** 144  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 265 |
| net_profit_factor | 0.5043 |
| net_win_rate | 0.4340 |
| gross_profit_factor | 0.7920 |
| gross_win_rate | 0.4377 |
| sharpe_ratio | -4.8692 |
| sortino_ratio | -1.5016 |
| max_drawdown | 0.6465 |
| cagr | -0.5199 |
| net_avg_win | 56.3473 |
| net_avg_loss | -85.6655 |
| avg_hold_time_bars | 4.6340 |
| exposure | 0.1015 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

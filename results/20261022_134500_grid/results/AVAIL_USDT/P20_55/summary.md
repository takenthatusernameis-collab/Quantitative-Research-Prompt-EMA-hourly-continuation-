# EMA Hourly Continuation — AVAIL/USDT P20_55

**Symbol:** AVAIL/USDT  |  **P_fast:** 20  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 563 |
| net_profit_factor | 0.3450 |
| net_win_rate | 0.3961 |
| gross_profit_factor | 0.7186 |
| gross_win_rate | 0.4245 |
| sharpe_ratio | -10.1648 |
| sortino_ratio | -4.5918 |
| max_drawdown | 0.9589 |
| cagr | -0.9027 |
| net_avg_win | 22.6512 |
| net_avg_loss | -43.0593 |
| avg_hold_time_bars | 5.5009 |
| exposure | 0.2581 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

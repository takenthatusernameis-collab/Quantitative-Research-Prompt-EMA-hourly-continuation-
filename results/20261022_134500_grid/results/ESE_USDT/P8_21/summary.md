# EMA Hourly Continuation — ESE/USDT P8_21

**Symbol:** ESE/USDT  |  **P_fast:** 8  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 1412 |
| net_profit_factor | 0.3726 |
| net_win_rate | 0.4164 |
| gross_profit_factor | 0.7431 |
| gross_win_rate | 0.4341 |
| sharpe_ratio | -11.5062 |
| sortino_ratio | -6.0602 |
| max_drawdown | 0.9997 |
| cagr | -0.9581 |
| net_avg_win | 10.0952 |
| net_avg_loss | -19.3356 |
| avg_hold_time_bars | 4.1969 |
| exposure | 0.2694 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

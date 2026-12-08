# EMA Hourly Continuation — ESE/USDT P8_20

**Symbol:** ESE/USDT  |  **P_fast:** 8  |  **P_slow:** 20

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 1443 |
| net_profit_factor | 0.3726 |
| net_win_rate | 0.4130 |
| gross_profit_factor | 0.7741 |
| gross_win_rate | 0.4324 |
| sharpe_ratio | -11.9383 |
| sortino_ratio | -6.3705 |
| max_drawdown | 0.9998 |
| cagr | -0.9648 |
| net_avg_win | 9.9631 |
| net_avg_loss | -18.8143 |
| avg_hold_time_bars | 3.9508 |
| exposure | 0.2591 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

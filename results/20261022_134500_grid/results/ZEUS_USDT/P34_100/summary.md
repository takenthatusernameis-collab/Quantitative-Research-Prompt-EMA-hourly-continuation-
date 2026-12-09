# EMA Hourly Continuation — ZEUS/USDT P34_100

**Symbol:** ZEUS/USDT  |  **P_fast:** 34  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 556 |
| net_profit_factor | 0.5068 |
| net_win_rate | 0.3651 |
| gross_profit_factor | 0.7221 |
| gross_win_rate | 0.3669 |
| sharpe_ratio | -8.9083 |
| sortino_ratio | -3.9777 |
| max_drawdown | 0.9319 |
| cagr | -0.8548 |
| net_avg_win | 47.0203 |
| net_avg_loss | -53.3542 |
| avg_hold_time_bars | 5.7338 |
| exposure | 0.2657 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

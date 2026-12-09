# EMA Hourly Continuation — OVR/USDT P89_100

**Symbol:** OVR/USDT  |  **P_fast:** 89  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 220 |
| net_profit_factor | 0.0951 |
| net_win_rate | 0.2409 |
| gross_profit_factor | 0.3297 |
| gross_win_rate | 0.3182 |
| sharpe_ratio | -10.7761 |
| sortino_ratio | -3.3672 |
| max_drawdown | 0.9154 |
| cagr | -0.8351 |
| net_avg_win | 18.1462 |
| net_avg_loss | -60.5705 |
| avg_hold_time_bars | 3.6955 |
| exposure | 0.0678 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

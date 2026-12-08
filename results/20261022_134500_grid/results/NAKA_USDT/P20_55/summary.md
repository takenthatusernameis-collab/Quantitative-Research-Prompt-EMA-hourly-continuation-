# EMA Hourly Continuation — NAKA/USDT P20_55

**Symbol:** NAKA/USDT  |  **P_fast:** 20  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 454 |
| net_profit_factor | 0.4859 |
| net_win_rate | 0.4273 |
| gross_profit_factor | 0.8711 |
| gross_win_rate | 0.4449 |
| sharpe_ratio | -7.6487 |
| sortino_ratio | -3.0522 |
| max_drawdown | 0.8908 |
| cagr | -0.7949 |
| net_avg_win | 43.1560 |
| net_avg_loss | -66.2719 |
| avg_hold_time_bars | 7.3855 |
| exposure | 0.2794 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

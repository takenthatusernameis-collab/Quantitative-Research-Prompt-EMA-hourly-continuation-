# EMA Hourly Continuation — PRCL/USDT P8_144

**Symbol:** PRCL/USDT  |  **P_fast:** 8  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 472 |
| net_profit_factor | 0.4663 |
| net_win_rate | 0.3919 |
| gross_profit_factor | 0.6849 |
| gross_win_rate | 0.4068 |
| sharpe_ratio | -7.4470 |
| sortino_ratio | -3.0548 |
| max_drawdown | 0.8748 |
| cagr | -0.7721 |
| net_avg_win | 41.1066 |
| net_avg_loss | -56.8211 |
| avg_hold_time_bars | 16.2691 |
| exposure | 0.6347 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

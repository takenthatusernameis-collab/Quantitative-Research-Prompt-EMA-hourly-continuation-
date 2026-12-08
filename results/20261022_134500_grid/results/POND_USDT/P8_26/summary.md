# EMA Hourly Continuation — POND/USDT P8_26

**Symbol:** POND/USDT  |  **P_fast:** 8  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 871 |
| net_profit_factor | 0.3504 |
| net_win_rate | 0.3410 |
| gross_profit_factor | 0.7549 |
| gross_win_rate | 0.3582 |
| sharpe_ratio | -14.2415 |
| sortino_ratio | -8.0490 |
| max_drawdown | 0.9955 |
| cagr | -0.9806 |
| net_avg_win | 18.0828 |
| net_avg_loss | -26.6995 |
| avg_hold_time_bars | 4.4179 |
| exposure | 0.3207 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

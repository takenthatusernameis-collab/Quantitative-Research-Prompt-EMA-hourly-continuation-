# EMA Hourly Continuation — FORT/USDT P8_26

**Symbol:** FORT/USDT  |  **P_fast:** 8  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 627 |
| net_profit_factor | 0.3623 |
| net_win_rate | 0.3907 |
| gross_profit_factor | 0.7387 |
| gross_win_rate | 0.4163 |
| sharpe_ratio | -9.6184 |
| sortino_ratio | -4.5804 |
| max_drawdown | 0.9547 |
| cagr | -0.8908 |
| net_avg_win | 22.1024 |
| net_avg_loss | -39.1236 |
| avg_hold_time_bars | 6.3349 |
| exposure | 0.3283 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

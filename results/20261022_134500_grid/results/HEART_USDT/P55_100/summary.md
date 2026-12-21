# EMA Hourly Continuation — HEART/USDT P55_100

**Symbol:** HEART/USDT  |  **P_fast:** 55  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 463 |
| net_profit_factor | 0.4855 |
| net_win_rate | 0.4471 |
| gross_profit_factor | 0.7920 |
| gross_win_rate | 0.4514 |
| sharpe_ratio | -4.6295 |
| sortino_ratio | -1.3974 |
| max_drawdown | 0.8318 |
| cagr | -0.4981 |
| net_avg_win | 37.5170 |
| net_avg_loss | -62.4808 |
| avg_hold_time_bars | 7.6825 |
| exposure | 0.1617 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

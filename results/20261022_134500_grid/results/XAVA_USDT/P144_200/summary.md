# EMA Hourly Continuation — XAVA/USDT P144_200

**Symbol:** XAVA/USDT  |  **P_fast:** 144  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 129 |
| net_profit_factor | 0.3418 |
| net_win_rate | 0.4341 |
| gross_profit_factor | 0.8059 |
| gross_win_rate | 0.4651 |
| sharpe_ratio | -4.3227 |
| sortino_ratio | -0.9458 |
| max_drawdown | 0.5141 |
| cagr | -0.3809 |
| net_avg_win | 44.6473 |
| net_avg_loss | -100.2016 |
| avg_hold_time_bars | 9.3333 |
| exposure | 0.1003 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

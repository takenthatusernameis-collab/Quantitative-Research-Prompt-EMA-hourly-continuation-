# EMA Hourly Continuation — TLOS/USDT P8_100

**Symbol:** TLOS/USDT  |  **P_fast:** 8  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 270 |
| net_profit_factor | 0.5530 |
| net_win_rate | 0.4704 |
| gross_profit_factor | 0.9610 |
| gross_win_rate | 0.4852 |
| sharpe_ratio | -4.0638 |
| sortino_ratio | -1.2500 |
| max_drawdown | 0.6140 |
| cagr | -0.4721 |
| net_avg_win | 56.8086 |
| net_avg_loss | -91.2368 |
| avg_hold_time_bars | 28.9667 |
| exposure | 0.6518 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

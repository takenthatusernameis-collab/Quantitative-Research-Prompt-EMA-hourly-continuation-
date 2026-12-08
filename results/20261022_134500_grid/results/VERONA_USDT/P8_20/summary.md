# EMA Hourly Continuation — VERONA/USDT P8_20

**Symbol:** VERONA/USDT  |  **P_fast:** 8  |  **P_slow:** 20

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 695 |
| net_profit_factor | 0.4052 |
| net_win_rate | 0.3971 |
| gross_profit_factor | 0.8666 |
| gross_win_rate | 0.4374 |
| sharpe_ratio | -11.8858 |
| sortino_ratio | -5.9838 |
| max_drawdown | 0.9864 |
| cagr | -0.9548 |
| net_avg_win | 24.3322 |
| net_avg_loss | -39.5507 |
| avg_hold_time_bars | 3.6504 |
| exposure | 0.2114 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

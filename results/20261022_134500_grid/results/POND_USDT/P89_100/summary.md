# EMA Hourly Continuation — POND/USDT P89_100

**Symbol:** POND/USDT  |  **P_fast:** 89  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 390 |
| net_profit_factor | 0.2782 |
| net_win_rate | 0.3436 |
| gross_profit_factor | 0.8739 |
| gross_win_rate | 0.3897 |
| sharpe_ratio | -10.2536 |
| sortino_ratio | -3.9421 |
| max_drawdown | 0.9364 |
| cagr | -0.8628 |
| net_avg_win | 26.8647 |
| net_avg_loss | -50.5545 |
| avg_hold_time_bars | 2.9385 |
| exposure | 0.0955 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

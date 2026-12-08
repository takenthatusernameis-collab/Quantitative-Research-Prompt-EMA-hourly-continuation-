# EMA Hourly Continuation — PNUT/USDT P8_55

**Symbol:** PNUT/USDT  |  **P_fast:** 8  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 558 |
| net_profit_factor | 0.5644 |
| net_win_rate | 0.4534 |
| gross_profit_factor | 0.8936 |
| gross_win_rate | 0.4606 |
| sharpe_ratio | -6.4015 |
| sortino_ratio | -2.8872 |
| max_drawdown | 0.8549 |
| cagr | -0.7465 |
| net_avg_win | 43.5104 |
| net_avg_loss | -63.9534 |
| avg_hold_time_bars | 10.8297 |
| exposure | 0.4995 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

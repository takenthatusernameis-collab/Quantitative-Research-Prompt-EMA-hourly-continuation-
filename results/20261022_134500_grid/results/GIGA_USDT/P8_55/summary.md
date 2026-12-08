# EMA Hourly Continuation — GIGA/USDT P8_55

**Symbol:** GIGA/USDT  |  **P_fast:** 8  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 595 |
| net_profit_factor | 0.5975 |
| net_win_rate | 0.4286 |
| gross_profit_factor | 0.8709 |
| gross_win_rate | 0.4403 |
| sharpe_ratio | -6.5575 |
| sortino_ratio | -3.0454 |
| max_drawdown | 0.8676 |
| cagr | -0.7606 |
| net_avg_win | 50.1382 |
| net_avg_loss | -62.9318 |
| avg_hold_time_bars | 9.5882 |
| exposure | 0.4715 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

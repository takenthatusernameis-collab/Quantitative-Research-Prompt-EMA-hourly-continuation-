# EMA Hourly Continuation — XAVA/USDT P20_26

**Symbol:** XAVA/USDT  |  **P_fast:** 20  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 569 |
| net_profit_factor | 0.0796 |
| net_win_rate | 0.1986 |
| gross_profit_factor | 0.5296 |
| gross_win_rate | 0.2847 |
| sharpe_ratio | -20.0530 |
| sortino_ratio | -10.4871 |
| max_drawdown | 0.9997 |
| cagr | -0.9975 |
| net_avg_win | 7.6465 |
| net_avg_loss | -23.8188 |
| avg_hold_time_bars | 3.7170 |
| exposure | 0.1762 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

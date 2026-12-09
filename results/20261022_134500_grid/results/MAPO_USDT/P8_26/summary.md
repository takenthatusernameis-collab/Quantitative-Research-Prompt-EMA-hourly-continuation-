# EMA Hourly Continuation — MAPO/USDT P8_26

**Symbol:** MAPO/USDT  |  **P_fast:** 8  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 455 |
| net_profit_factor | 0.1706 |
| net_win_rate | 0.3011 |
| gross_profit_factor | 0.8819 |
| gross_win_rate | 0.3890 |
| sharpe_ratio | -14.1869 |
| sortino_ratio | -6.1815 |
| max_drawdown | 0.9912 |
| cagr | -0.9678 |
| net_avg_win | 14.8754 |
| net_avg_loss | -37.5710 |
| avg_hold_time_bars | 14.8857 |
| exposure | 0.5644 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

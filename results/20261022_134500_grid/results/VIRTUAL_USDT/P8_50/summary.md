# EMA Hourly Continuation — VIRTUAL/USDT P8_50

**Symbol:** VIRTUAL/USDT  |  **P_fast:** 8  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 588 |
| net_profit_factor | 0.5771 |
| net_win_rate | 0.4796 |
| gross_profit_factor | 0.8820 |
| gross_win_rate | 0.4830 |
| sharpe_ratio | -5.2273 |
| sortino_ratio | -2.3920 |
| max_drawdown | 0.8138 |
| cagr | -0.6887 |
| net_avg_win | 38.7310 |
| net_avg_loss | -61.8518 |
| avg_hold_time_bars | 9.8163 |
| exposure | 0.4771 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

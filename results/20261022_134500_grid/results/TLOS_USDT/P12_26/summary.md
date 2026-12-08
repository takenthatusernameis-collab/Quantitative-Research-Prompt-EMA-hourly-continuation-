# EMA Hourly Continuation — TLOS/USDT P12_26

**Symbol:** TLOS/USDT  |  **P_fast:** 12  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 587 |
| net_profit_factor | 0.2676 |
| net_win_rate | 0.3714 |
| gross_profit_factor | 0.8918 |
| gross_win_rate | 0.4344 |
| sharpe_ratio | -13.8045 |
| sortino_ratio | -6.5580 |
| max_drawdown | 0.9936 |
| cagr | -0.9748 |
| net_avg_win | 16.6553 |
| net_avg_loss | -36.7644 |
| avg_hold_time_bars | 4.0920 |
| exposure | 0.2002 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

# EMA Hourly Continuation — GOAT/USDT P21_26

**Symbol:** GOAT/USDT  |  **P_fast:** 21  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 677 |
| net_profit_factor | 0.2001 |
| net_win_rate | 0.3427 |
| gross_profit_factor | 0.5924 |
| gross_win_rate | 0.3929 |
| sharpe_ratio | -15.2912 |
| sortino_ratio | -7.8180 |
| max_drawdown | 0.9972 |
| cagr | -0.9857 |
| net_avg_win | 10.7520 |
| net_avg_loss | -28.0135 |
| avg_hold_time_bars | 2.1625 |
| exposure | 0.1210 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

# EMA Hourly Continuation — FORT/USDT P12_34

**Symbol:** FORT/USDT  |  **P_fast:** 12  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 567 |
| net_profit_factor | 0.3730 |
| net_win_rate | 0.3880 |
| gross_profit_factor | 0.7202 |
| gross_win_rate | 0.4092 |
| sharpe_ratio | -8.9767 |
| sortino_ratio | -4.0731 |
| max_drawdown | 0.9354 |
| cagr | -0.8577 |
| net_avg_win | 25.2096 |
| net_avg_loss | -42.8504 |
| avg_hold_time_bars | 6.0018 |
| exposure | 0.2813 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

# EMA Hourly Continuation — FORT/USDT P20_34

**Symbol:** FORT/USDT  |  **P_fast:** 20  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 537 |
| net_profit_factor | 0.3248 |
| net_win_rate | 0.3855 |
| gross_profit_factor | 0.8154 |
| gross_win_rate | 0.4246 |
| sharpe_ratio | -9.6915 |
| sortino_ratio | -4.2921 |
| max_drawdown | 0.9458 |
| cagr | -0.8779 |
| net_avg_win | 21.9634 |
| net_avg_loss | -42.4199 |
| avg_hold_time_bars | 4.4283 |
| exposure | 0.1966 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

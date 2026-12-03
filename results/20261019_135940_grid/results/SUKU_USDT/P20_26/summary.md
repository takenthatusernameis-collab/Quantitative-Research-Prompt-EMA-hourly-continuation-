# EMA Hourly Continuation — SUKU/USDT P20_26

**Symbol:** SUKU/USDT  |  **P_fast:** 20  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 949 |
| net_profit_factor | 0.2098 |
| net_win_rate | 0.3340 |
| gross_profit_factor | 0.6712 |
| gross_win_rate | 0.3962 |
| sharpe_ratio | -12.9098 |
| sortino_ratio | -5.7639 |
| max_drawdown | 0.9995 |
| cagr | -0.9523 |
| net_avg_win | 8.3725 |
| net_avg_loss | -20.0147 |
| avg_hold_time_bars | 3.6122 |
| exposure | 0.1558 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

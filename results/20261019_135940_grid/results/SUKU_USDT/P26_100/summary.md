# EMA Hourly Continuation — SUKU/USDT P26_100

**Symbol:** SUKU/USDT  |  **P_fast:** 26  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 652 |
| net_profit_factor | 0.5193 |
| net_win_rate | 0.4187 |
| gross_profit_factor | 0.8265 |
| gross_win_rate | 0.4310 |
| sharpe_ratio | -5.6712 |
| sortino_ratio | -2.0324 |
| max_drawdown | 0.9165 |
| cagr | -0.6241 |
| net_avg_win | 36.1769 |
| net_avg_loss | -50.1839 |
| avg_hold_time_bars | 11.4080 |
| exposure | 0.3381 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

# EMA Hourly Continuation — MAPO/USDT P20_21

**Symbol:** MAPO/USDT  |  **P_fast:** 20  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 614 |
| net_profit_factor | 0.0424 |
| net_win_rate | 0.1238 |
| gross_profit_factor | 0.5441 |
| gross_win_rate | 0.1938 |
| sharpe_ratio | -24.3891 |
| sortino_ratio | -15.4749 |
| max_drawdown | 1.0000 |
| cagr | -0.9998 |
| net_avg_win | 5.8221 |
| net_avg_loss | -19.4097 |
| avg_hold_time_bars | 2.7638 |
| exposure | 0.1414 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

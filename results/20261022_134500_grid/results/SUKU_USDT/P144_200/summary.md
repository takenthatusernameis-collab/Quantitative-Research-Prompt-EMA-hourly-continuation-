# EMA Hourly Continuation — SUKU/USDT P144_200

**Symbol:** SUKU/USDT  |  **P_fast:** 144  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 403 |
| net_profit_factor | 0.4757 |
| net_win_rate | 0.4069 |
| gross_profit_factor | 0.8769 |
| gross_win_rate | 0.4243 |
| sharpe_ratio | -5.4536 |
| sortino_ratio | -1.5601 |
| max_drawdown | 0.8504 |
| cagr | -0.5227 |
| net_avg_win | 46.6961 |
| net_avg_loss | -67.3526 |
| avg_hold_time_bars | 6.2432 |
| exposure | 0.1144 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

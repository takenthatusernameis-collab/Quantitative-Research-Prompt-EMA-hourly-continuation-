# EMA Hourly Continuation — SUKU/USDT P100_200

**Symbol:** SUKU/USDT  |  **P_fast:** 100  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 415 |
| net_profit_factor | 0.4456 |
| net_win_rate | 0.3783 |
| gross_profit_factor | 0.6840 |
| gross_win_rate | 0.3831 |
| sharpe_ratio | -5.7072 |
| sortino_ratio | -1.6460 |
| max_drawdown | 0.8674 |
| cagr | -0.5453 |
| net_avg_win | 44.1276 |
| net_avg_loss | -60.2558 |
| avg_hold_time_bars | 10.4723 |
| exposure | 0.1975 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

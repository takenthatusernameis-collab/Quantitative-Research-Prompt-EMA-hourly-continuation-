# EMA Hourly Continuation — POND/USDT P89_200

**Symbol:** POND/USDT  |  **P_fast:** 89  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 250 |
| net_profit_factor | 0.5729 |
| net_win_rate | 0.4480 |
| gross_profit_factor | 0.8710 |
| gross_win_rate | 0.4560 |
| sharpe_ratio | -3.7459 |
| sortino_ratio | -1.1227 |
| max_drawdown | 0.5338 |
| cagr | -0.4150 |
| net_avg_win | 62.3032 |
| net_avg_loss | -88.2627 |
| avg_hold_time_bars | 12.2400 |
| exposure | 0.2550 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

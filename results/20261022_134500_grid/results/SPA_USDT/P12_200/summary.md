# EMA Hourly Continuation — SPA/USDT P12_200

**Symbol:** SPA/USDT  |  **P_fast:** 12  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 289 |
| net_profit_factor | 0.4708 |
| net_win_rate | 0.4221 |
| gross_profit_factor | 0.7530 |
| gross_win_rate | 0.4325 |
| sharpe_ratio | -5.0877 |
| sortino_ratio | -1.6573 |
| max_drawdown | 0.6995 |
| cagr | -0.5432 |
| net_avg_win | 47.9894 |
| net_avg_loss | -74.4663 |
| avg_hold_time_bars | 26.8270 |
| exposure | 0.6461 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

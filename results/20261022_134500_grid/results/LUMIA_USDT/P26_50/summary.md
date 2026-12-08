# EMA Hourly Continuation — LUMIA/USDT P26_50

**Symbol:** LUMIA/USDT  |  **P_fast:** 26  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 444 |
| net_profit_factor | 0.5271 |
| net_win_rate | 0.4685 |
| gross_profit_factor | 0.9182 |
| gross_win_rate | 0.4865 |
| sharpe_ratio | -5.2557 |
| sortino_ratio | -2.1111 |
| max_drawdown | 0.7756 |
| cagr | -0.6354 |
| net_avg_win | 40.2887 |
| net_avg_loss | -67.3652 |
| avg_hold_time_bars | 9.3423 |
| exposure | 0.3428 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

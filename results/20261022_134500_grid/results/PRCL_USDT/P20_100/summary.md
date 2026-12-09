# EMA Hourly Continuation — PRCL/USDT P20_100

**Symbol:** PRCL/USDT  |  **P_fast:** 20  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 494 |
| net_profit_factor | 0.5590 |
| net_win_rate | 0.4251 |
| gross_profit_factor | 0.7992 |
| gross_win_rate | 0.4332 |
| sharpe_ratio | -6.3033 |
| sortino_ratio | -2.6428 |
| max_drawdown | 0.8347 |
| cagr | -0.7232 |
| net_avg_win | 50.1183 |
| net_avg_loss | -66.2968 |
| avg_hold_time_bars | 8.9514 |
| exposure | 0.3655 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

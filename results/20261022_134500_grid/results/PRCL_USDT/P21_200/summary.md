# EMA Hourly Continuation — PRCL/USDT P21_200

**Symbol:** PRCL/USDT  |  **P_fast:** 21  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 374 |
| net_profit_factor | 0.5706 |
| net_win_rate | 0.4198 |
| gross_profit_factor | 0.7753 |
| gross_win_rate | 0.4251 |
| sharpe_ratio | -5.1516 |
| sortino_ratio | -1.8815 |
| max_drawdown | 0.7382 |
| cagr | -0.5935 |
| net_avg_win | 60.2349 |
| net_avg_loss | -76.3693 |
| avg_hold_time_bars | 16.0160 |
| exposure | 0.4951 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

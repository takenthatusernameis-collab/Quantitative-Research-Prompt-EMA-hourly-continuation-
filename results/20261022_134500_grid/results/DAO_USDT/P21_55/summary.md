# EMA Hourly Continuation — DAO/USDT P21_55

**Symbol:** DAO/USDT  |  **P_fast:** 21  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 739 |
| net_profit_factor | 0.2293 |
| net_win_rate | 0.2788 |
| gross_profit_factor | 0.4474 |
| gross_win_rate | 0.3004 |
| sharpe_ratio | -16.1508 |
| sortino_ratio | -8.5391 |
| max_drawdown | 0.9974 |
| cagr | -0.9867 |
| net_avg_win | 14.4077 |
| net_avg_loss | -24.2798 |
| avg_hold_time_bars | 4.8606 |
| exposure | 0.2993 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

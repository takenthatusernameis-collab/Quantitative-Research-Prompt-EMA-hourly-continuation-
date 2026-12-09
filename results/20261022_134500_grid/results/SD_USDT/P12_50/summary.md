# EMA Hourly Continuation — SD/USDT P12_50

**Symbol:** SD/USDT  |  **P_fast:** 12  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 583 |
| net_profit_factor | 0.3962 |
| net_win_rate | 0.3842 |
| gross_profit_factor | 0.6785 |
| gross_win_rate | 0.3997 |
| sharpe_ratio | -9.2735 |
| sortino_ratio | -4.2364 |
| max_drawdown | 0.9463 |
| cagr | -0.8768 |
| net_avg_win | 27.6721 |
| net_avg_loss | -43.5756 |
| avg_hold_time_bars | 6.9914 |
| exposure | 0.3369 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

# EMA Hourly Continuation — PEAQ/USDT P144_200

**Symbol:** PEAQ/USDT  |  **P_fast:** 144  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 186 |
| net_profit_factor | 0.6222 |
| net_win_rate | 0.4892 |
| gross_profit_factor | 0.9791 |
| gross_win_rate | 0.4946 |
| sharpe_ratio | -2.6855 |
| sortino_ratio | -0.6927 |
| max_drawdown | 0.3791 |
| cagr | -0.2846 |
| net_avg_win | 66.5748 |
| net_avg_loss | -102.4997 |
| avg_hold_time_bars | 5.0161 |
| exposure | 0.0777 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

# EMA Hourly Continuation — ACS/USDT P8_26

**Symbol:** ACS/USDT  |  **P_fast:** 8  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 889 |
| net_profit_factor | 0.2048 |
| net_win_rate | 0.2981 |
| gross_profit_factor | 0.5049 |
| gross_win_rate | 0.3307 |
| sharpe_ratio | -17.3940 |
| sortino_ratio | -10.0408 |
| max_drawdown | 0.9992 |
| cagr | -0.9940 |
| net_avg_win | 9.7122 |
| net_avg_loss | -20.1366 |
| avg_hold_time_bars | 4.7143 |
| exposure | 0.3464 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

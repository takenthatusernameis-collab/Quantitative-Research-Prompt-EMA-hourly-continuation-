# EMA Hourly Continuation — LMWR/USDT P20_50

**Symbol:** LMWR/USDT  |  **P_fast:** 20  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 596 |
| net_profit_factor | 0.3892 |
| net_win_rate | 0.4312 |
| gross_profit_factor | 0.7613 |
| gross_win_rate | 0.4446 |
| sharpe_ratio | -8.7895 |
| sortino_ratio | -4.0845 |
| max_drawdown | 0.9393 |
| cagr | -0.8686 |
| net_avg_win | 23.2515 |
| net_avg_loss | -45.2954 |
| avg_hold_time_bars | 5.7483 |
| exposure | 0.2855 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

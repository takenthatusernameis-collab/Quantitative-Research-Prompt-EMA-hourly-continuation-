# EMA Hourly Continuation — DAO/USDT P20_50

**Symbol:** DAO/USDT  |  **P_fast:** 20  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 764 |
| net_profit_factor | 0.1910 |
| net_win_rate | 0.2644 |
| gross_profit_factor | 0.3851 |
| gross_win_rate | 0.2840 |
| sharpe_ratio | -17.1605 |
| sortino_ratio | -9.2695 |
| max_drawdown | 0.9984 |
| cagr | -0.9909 |
| net_avg_win | 11.6686 |
| net_avg_loss | -21.9592 |
| avg_hold_time_bars | 4.5497 |
| exposure | 0.2897 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

# EMA Hourly Continuation — DAO/USDT P12_26

**Symbol:** DAO/USDT  |  **P_fast:** 12  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 1048 |
| net_profit_factor | 0.1890 |
| net_win_rate | 0.2691 |
| gross_profit_factor | 0.4487 |
| gross_win_rate | 0.2958 |
| sharpe_ratio | -21.0594 |
| sortino_ratio | -13.4086 |
| max_drawdown | 0.9999 |
| cagr | -0.9989 |
| net_avg_win | 8.2648 |
| net_avg_loss | -16.0964 |
| avg_hold_time_bars | 3.0544 |
| exposure | 0.2667 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

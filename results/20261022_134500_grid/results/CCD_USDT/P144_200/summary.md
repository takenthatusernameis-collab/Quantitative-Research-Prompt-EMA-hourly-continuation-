# EMA Hourly Continuation — CCD/USDT P144_200

**Symbol:** CCD/USDT  |  **P_fast:** 144  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 300 |
| net_profit_factor | 0.2548 |
| net_win_rate | 0.3867 |
| gross_profit_factor | 0.5792 |
| gross_win_rate | 0.3967 |
| sharpe_ratio | -5.2973 |
| sortino_ratio | -1.2830 |
| max_drawdown | 0.8172 |
| cagr | -0.4845 |
| net_avg_win | 23.9371 |
| net_avg_loss | -59.2218 |
| avg_hold_time_bars | 6.8100 |
| exposure | 0.0924 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

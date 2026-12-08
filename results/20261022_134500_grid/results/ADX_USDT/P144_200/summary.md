# EMA Hourly Continuation — ADX/USDT P144_200

**Symbol:** ADX/USDT  |  **P_fast:** 144  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 196 |
| net_profit_factor | 0.5151 |
| net_win_rate | 0.4847 |
| gross_profit_factor | 1.0614 |
| gross_win_rate | 0.5102 |
| sharpe_ratio | -3.7621 |
| sortino_ratio | -1.0159 |
| max_drawdown | 0.4963 |
| cagr | -0.3822 |
| net_avg_win | 54.0098 |
| net_avg_loss | -98.6152 |
| avg_hold_time_bars | 5.5459 |
| exposure | 0.0906 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

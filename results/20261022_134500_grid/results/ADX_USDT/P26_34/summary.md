# EMA Hourly Continuation — ADX/USDT P26_34

**Symbol:** ADX/USDT  |  **P_fast:** 26  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 448 |
| net_profit_factor | 0.2368 |
| net_win_rate | 0.3705 |
| gross_profit_factor | 0.9519 |
| gross_win_rate | 0.4598 |
| sharpe_ratio | -12.3796 |
| sortino_ratio | -5.2540 |
| max_drawdown | 0.9801 |
| cagr | -0.9416 |
| net_avg_win | 18.3102 |
| net_avg_loss | -45.5148 |
| avg_hold_time_bars | 2.6830 |
| exposure | 0.1002 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

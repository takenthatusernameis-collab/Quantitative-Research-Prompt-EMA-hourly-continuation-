# EMA Hourly Continuation — LRC/USDT P21_34

**Symbol:** LRC/USDT  |  **P_fast:** 21  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 748 |
| net_profit_factor | 0.2658 |
| net_win_rate | 0.3503 |
| gross_profit_factor | 0.6787 |
| gross_win_rate | 0.3890 |
| sharpe_ratio | -14.6760 |
| sortino_ratio | -7.7888 |
| max_drawdown | 0.9962 |
| cagr | -0.9826 |
| net_avg_win | 13.7667 |
| net_avg_loss | -27.9175 |
| avg_hold_time_bars | 2.6818 |
| exposure | 0.1672 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

# EMA Hourly Continuation — ESE/USDT P26_34

**Symbol:** ESE/USDT  |  **P_fast:** 26  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 970 |
| net_profit_factor | 0.3021 |
| net_win_rate | 0.3608 |
| gross_profit_factor | 0.7998 |
| gross_win_rate | 0.3938 |
| sharpe_ratio | -12.4296 |
| sortino_ratio | -5.5046 |
| max_drawdown | 0.9996 |
| cagr | -0.9533 |
| net_avg_win | 12.3611 |
| net_avg_loss | -23.0997 |
| avg_hold_time_bars | 3.5340 |
| exposure | 0.1558 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

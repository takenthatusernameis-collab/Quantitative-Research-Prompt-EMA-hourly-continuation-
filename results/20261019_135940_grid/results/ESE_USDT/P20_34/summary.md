# EMA Hourly Continuation — ESE/USDT P20_34

**Symbol:** ESE/USDT  |  **P_fast:** 20  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 993 |
| net_profit_factor | 0.3207 |
| net_win_rate | 0.3998 |
| gross_profit_factor | 0.6890 |
| gross_win_rate | 0.4230 |
| sharpe_ratio | -10.2975 |
| sortino_ratio | -4.5312 |
| max_drawdown | 0.9978 |
| cagr | -0.9124 |
| net_avg_win | 11.8630 |
| net_avg_loss | -24.6434 |
| avg_hold_time_bars | 4.9084 |
| exposure | 0.2215 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

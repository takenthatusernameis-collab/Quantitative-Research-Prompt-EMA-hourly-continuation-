# EMA Hourly Continuation — TOKEN/USDT P12_200

**Symbol:** TOKEN/USDT  |  **P_fast:** 12  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 234 |
| net_profit_factor | 0.6715 |
| net_win_rate | 0.4957 |
| gross_profit_factor | 1.0066 |
| gross_win_rate | 0.5043 |
| sharpe_ratio | -2.5011 |
| sortino_ratio | -0.7304 |
| max_drawdown | 0.4188 |
| cagr | -0.2929 |
| net_avg_win | 66.6009 |
| net_avg_loss | -97.4992 |
| avg_hold_time_bars | 36.8419 |
| exposure | 0.7184 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

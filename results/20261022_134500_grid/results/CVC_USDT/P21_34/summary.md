# EMA Hourly Continuation — CVC/USDT P21_34

**Symbol:** CVC/USDT  |  **P_fast:** 21  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 441 |
| net_profit_factor | 0.3626 |
| net_win_rate | 0.4354 |
| gross_profit_factor | 0.9266 |
| gross_win_rate | 0.4649 |
| sharpe_ratio | -8.4507 |
| sortino_ratio | -3.4121 |
| max_drawdown | 0.9082 |
| cagr | -0.8240 |
| net_avg_win | 26.8854 |
| net_avg_loss | -57.1740 |
| avg_hold_time_bars | 5.5669 |
| exposure | 0.2046 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

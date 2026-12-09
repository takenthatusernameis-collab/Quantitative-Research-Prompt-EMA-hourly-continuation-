# EMA Hourly Continuation — DAO/USDT P21_100

**Symbol:** DAO/USDT  |  **P_fast:** 21  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 554 |
| net_profit_factor | 0.2297 |
| net_win_rate | 0.3069 |
| gross_profit_factor | 0.4300 |
| gross_win_rate | 0.3213 |
| sharpe_ratio | -12.0850 |
| sortino_ratio | -5.4796 |
| max_drawdown | 0.9758 |
| cagr | -0.9326 |
| net_avg_win | 17.1043 |
| net_avg_loss | -32.9658 |
| avg_hold_time_bars | 9.5379 |
| exposure | 0.4403 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

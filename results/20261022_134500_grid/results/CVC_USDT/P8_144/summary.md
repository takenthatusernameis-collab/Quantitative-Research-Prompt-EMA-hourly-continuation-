# EMA Hourly Continuation — CVC/USDT P8_144

**Symbol:** CVC/USDT  |  **P_fast:** 8  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 236 |
| net_profit_factor | 0.6055 |
| net_win_rate | 0.4703 |
| gross_profit_factor | 0.8987 |
| gross_win_rate | 0.4831 |
| sharpe_ratio | -2.8840 |
| sortino_ratio | -0.8339 |
| max_drawdown | 0.4536 |
| cagr | -0.3343 |
| net_avg_win | 59.0855 |
| net_avg_loss | -86.6493 |
| avg_hold_time_bars | 35.3093 |
| exposure | 0.6944 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

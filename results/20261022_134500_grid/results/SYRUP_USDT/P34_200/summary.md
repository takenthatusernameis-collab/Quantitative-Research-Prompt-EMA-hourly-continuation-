# EMA Hourly Continuation — SYRUP/USDT P34_200

**Symbol:** SYRUP/USDT  |  **P_fast:** 34  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 169 |
| net_profit_factor | 0.8044 |
| net_win_rate | 0.5089 |
| gross_profit_factor | 1.0214 |
| gross_win_rate | 0.5089 |
| sharpe_ratio | -1.1291 |
| sortino_ratio | -0.2825 |
| max_drawdown | 0.2445 |
| cagr | -0.1249 |
| net_avg_win | 80.4716 |
| net_avg_loss | -103.6498 |
| avg_hold_time_bars | 40.4260 |
| exposure | 0.5647 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

# EMA Hourly Continuation — ORDER/USDT P26_55

**Symbol:** ORDER/USDT  |  **P_fast:** 26  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 462 |
| net_profit_factor | 0.4913 |
| net_win_rate | 0.4481 |
| gross_profit_factor | 0.8492 |
| gross_win_rate | 0.4610 |
| sharpe_ratio | -6.5768 |
| sortino_ratio | -2.7073 |
| max_drawdown | 0.8384 |
| cagr | -0.7300 |
| net_avg_win | 38.8945 |
| net_avg_loss | -64.2626 |
| avg_hold_time_bars | 4.9221 |
| exposure | 0.1895 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

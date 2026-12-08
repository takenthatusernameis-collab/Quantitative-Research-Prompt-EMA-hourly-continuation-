# EMA Hourly Continuation — SPX/USDT P21_89

**Symbol:** SPX/USDT  |  **P_fast:** 21  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 409 |
| net_profit_factor | 0.6639 |
| net_win_rate | 0.4817 |
| gross_profit_factor | 0.9667 |
| gross_win_rate | 0.4890 |
| sharpe_ratio | -3.6791 |
| sortino_ratio | -1.4075 |
| max_drawdown | 0.6132 |
| cagr | -0.4913 |
| net_avg_win | 60.8434 |
| net_avg_loss | -85.1608 |
| avg_hold_time_bars | 10.0978 |
| exposure | 0.3414 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

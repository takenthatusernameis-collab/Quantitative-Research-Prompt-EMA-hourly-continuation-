# EMA Hourly Continuation — SPX/USDT P8_21

**Symbol:** SPX/USDT  |  **P_fast:** 8  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 941 |
| net_profit_factor | 0.4904 |
| net_win_rate | 0.4336 |
| gross_profit_factor | 0.8366 |
| gross_win_rate | 0.4485 |
| sharpe_ratio | -10.4666 |
| sortino_ratio | -6.0893 |
| max_drawdown | 0.9845 |
| cagr | -0.9509 |
| net_avg_win | 23.2209 |
| net_avg_loss | -36.2447 |
| avg_hold_time_bars | 2.8895 |
| exposure | 0.2247 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

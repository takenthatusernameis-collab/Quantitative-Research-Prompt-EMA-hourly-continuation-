# EMA Hourly Continuation — MBL/USDT P34_89

**Symbol:** MBL/USDT  |  **P_fast:** 34  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 425 |
| net_profit_factor | 0.2375 |
| net_win_rate | 0.3482 |
| gross_profit_factor | 0.5627 |
| gross_win_rate | 0.3624 |
| sharpe_ratio | -10.4637 |
| sortino_ratio | -4.1213 |
| max_drawdown | 0.9479 |
| cagr | -0.8808 |
| net_avg_win | 19.9334 |
| net_avg_loss | -44.8371 |
| avg_hold_time_bars | 10.2518 |
| exposure | 0.3601 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

# EMA Hourly Continuation — CVC/USDT P8_34

**Symbol:** CVC/USDT  |  **P_fast:** 8  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 501 |
| net_profit_factor | 0.4458 |
| net_win_rate | 0.4471 |
| gross_profit_factor | 0.8283 |
| gross_win_rate | 0.4671 |
| sharpe_ratio | -6.8744 |
| sortino_ratio | -2.9399 |
| max_drawdown | 0.8641 |
| cagr | -0.7590 |
| net_avg_win | 30.7983 |
| net_avg_loss | -55.8646 |
| avg_hold_time_bars | 9.5369 |
| exposure | 0.3982 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

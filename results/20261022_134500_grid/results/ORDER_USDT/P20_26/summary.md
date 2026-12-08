# EMA Hourly Continuation — ORDER/USDT P20_26

**Symbol:** ORDER/USDT  |  **P_fast:** 20  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 614 |
| net_profit_factor | 0.2328 |
| net_win_rate | 0.3567 |
| gross_profit_factor | 0.5690 |
| gross_win_rate | 0.4169 |
| sharpe_ratio | -13.1003 |
| sortino_ratio | -6.3178 |
| max_drawdown | 0.9889 |
| cagr | -0.9622 |
| net_avg_win | 13.7024 |
| net_avg_loss | -32.6283 |
| avg_hold_time_bars | 2.6645 |
| exposure | 0.1363 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

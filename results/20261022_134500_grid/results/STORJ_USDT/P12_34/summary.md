# EMA Hourly Continuation — STORJ/USDT P12_34

**Symbol:** STORJ/USDT  |  **P_fast:** 12  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 744 |
| net_profit_factor | 0.3459 |
| net_win_rate | 0.3683 |
| gross_profit_factor | 0.7648 |
| gross_win_rate | 0.3965 |
| sharpe_ratio | -12.4591 |
| sortino_ratio | -6.5168 |
| max_drawdown | 0.9888 |
| cagr | -0.9613 |
| net_avg_win | 19.0784 |
| net_avg_loss | -32.1517 |
| avg_hold_time_bars | 4.3441 |
| exposure | 0.2693 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

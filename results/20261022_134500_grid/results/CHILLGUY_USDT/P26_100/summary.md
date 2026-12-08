# EMA Hourly Continuation — CHILLGUY/USDT P26_100

**Symbol:** CHILLGUY/USDT  |  **P_fast:** 26  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 346 |
| net_profit_factor | 0.6835 |
| net_win_rate | 0.4855 |
| gross_profit_factor | 0.9569 |
| gross_win_rate | 0.4913 |
| sharpe_ratio | -2.9781 |
| sortino_ratio | -1.0677 |
| max_drawdown | 0.5250 |
| cagr | -0.3907 |
| net_avg_win | 63.3396 |
| net_avg_loss | -87.4607 |
| avg_hold_time_bars | 12.7717 |
| exposure | 0.3683 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

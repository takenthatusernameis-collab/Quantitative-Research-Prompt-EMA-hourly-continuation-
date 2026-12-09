# EMA Hourly Continuation — SCR/USDT P26_34

**Symbol:** SCR/USDT  |  **P_fast:** 26  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 582 |
| net_profit_factor | 0.3159 |
| net_win_rate | 0.4313 |
| gross_profit_factor | 0.8543 |
| gross_win_rate | 0.4588 |
| sharpe_ratio | -10.9321 |
| sortino_ratio | -5.1200 |
| max_drawdown | 0.9729 |
| cagr | -0.9275 |
| net_avg_win | 17.8914 |
| net_avg_loss | -42.9491 |
| avg_hold_time_bars | 2.3454 |
| exposure | 0.1138 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

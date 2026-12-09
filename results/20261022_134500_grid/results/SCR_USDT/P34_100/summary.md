# EMA Hourly Continuation — SCR/USDT P34_100

**Symbol:** SCR/USDT  |  **P_fast:** 34  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 365 |
| net_profit_factor | 0.6323 |
| net_win_rate | 0.4904 |
| gross_profit_factor | 0.9899 |
| gross_win_rate | 0.4986 |
| sharpe_ratio | -3.7659 |
| sortino_ratio | -1.3690 |
| max_drawdown | 0.6177 |
| cagr | -0.4833 |
| net_avg_win | 57.1909 |
| net_avg_loss | -87.0385 |
| avg_hold_time_bars | 9.5863 |
| exposure | 0.2916 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

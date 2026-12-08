# EMA Hourly Continuation — ACS/USDT P20_34

**Symbol:** ACS/USDT  |  **P_fast:** 20  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 763 |
| net_profit_factor | 0.2019 |
| net_win_rate | 0.2910 |
| gross_profit_factor | 0.5404 |
| gross_win_rate | 0.3381 |
| sharpe_ratio | -16.9832 |
| sortino_ratio | -9.1543 |
| max_drawdown | 0.9986 |
| cagr | -0.9912 |
| net_avg_win | 11.3799 |
| net_avg_loss | -23.1273 |
| avg_hold_time_bars | 3.6671 |
| exposure | 0.2313 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

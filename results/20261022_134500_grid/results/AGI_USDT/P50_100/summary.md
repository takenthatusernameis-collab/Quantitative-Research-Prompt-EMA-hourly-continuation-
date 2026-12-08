# EMA Hourly Continuation — AGI/USDT P50_100

**Symbol:** AGI/USDT  |  **P_fast:** 50  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 301 |
| net_profit_factor | 0.5683 |
| net_win_rate | 0.4718 |
| gross_profit_factor | 0.9694 |
| gross_win_rate | 0.4817 |
| sharpe_ratio | -4.1482 |
| sortino_ratio | -1.3835 |
| max_drawdown | 0.5960 |
| cagr | -0.4773 |
| net_avg_win | 54.5796 |
| net_avg_loss | -85.7761 |
| avg_hold_time_bars | 8.0066 |
| exposure | 0.2008 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

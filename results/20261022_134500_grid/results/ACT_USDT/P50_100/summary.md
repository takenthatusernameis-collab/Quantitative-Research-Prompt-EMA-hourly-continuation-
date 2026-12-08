# EMA Hourly Continuation — ACT/USDT P50_100

**Symbol:** ACT/USDT  |  **P_fast:** 50  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 270 |
| net_profit_factor | 0.5508 |
| net_win_rate | 0.4333 |
| gross_profit_factor | 0.8005 |
| gross_win_rate | 0.4333 |
| sharpe_ratio | -4.4123 |
| sortino_ratio | -1.3812 |
| max_drawdown | 0.5965 |
| cagr | -0.4808 |
| net_avg_win | 62.0902 |
| net_avg_loss | -86.2071 |
| avg_hold_time_bars | 11.9000 |
| exposure | 0.2677 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

# EMA Hourly Continuation — COQ/USDT P34_100

**Symbol:** COQ/USDT  |  **P_fast:** 34  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 396 |
| net_profit_factor | 0.4658 |
| net_win_rate | 0.3737 |
| gross_profit_factor | 0.6794 |
| gross_win_rate | 0.3737 |
| sharpe_ratio | -7.3278 |
| sortino_ratio | -2.7884 |
| max_drawdown | 0.8484 |
| cagr | -0.7376 |
| net_avg_win | 49.4793 |
| net_avg_loss | -63.3980 |
| avg_hold_time_bars | 8.0884 |
| exposure | 0.2669 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

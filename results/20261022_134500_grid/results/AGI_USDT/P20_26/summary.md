# EMA Hourly Continuation — AGI/USDT P20_26

**Symbol:** AGI/USDT  |  **P_fast:** 20  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 517 |
| net_profit_factor | 0.2685 |
| net_win_rate | 0.4101 |
| gross_profit_factor | 0.8454 |
| gross_win_rate | 0.4449 |
| sharpe_ratio | -10.3591 |
| sortino_ratio | -4.5532 |
| max_drawdown | 0.9580 |
| cagr | -0.9010 |
| net_avg_win | 16.5815 |
| net_avg_loss | -42.9318 |
| avg_hold_time_bars | 4.3017 |
| exposure | 0.1853 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

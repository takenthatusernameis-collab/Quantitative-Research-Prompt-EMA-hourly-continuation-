# EMA Hourly Continuation — CCD/USDT P50_55

**Symbol:** CCD/USDT  |  **P_fast:** 50  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 607 |
| net_profit_factor | 0.0968 |
| net_win_rate | 0.2932 |
| gross_profit_factor | 0.6357 |
| gross_win_rate | 0.3690 |
| sharpe_ratio | -11.8125 |
| sortino_ratio | -4.2985 |
| max_drawdown | 0.9981 |
| cagr | -0.9165 |
| net_avg_win | 6.0096 |
| net_avg_loss | -25.7591 |
| avg_hold_time_bars | 2.9621 |
| exposure | 0.0814 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

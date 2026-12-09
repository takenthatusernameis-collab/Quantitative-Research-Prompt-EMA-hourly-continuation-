# EMA Hourly Continuation — HFT/USDT P20_55

**Symbol:** HFT/USDT  |  **P_fast:** 20  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 628 |
| net_profit_factor | 0.4467 |
| net_win_rate | 0.4045 |
| gross_profit_factor | 0.7702 |
| gross_win_rate | 0.4108 |
| sharpe_ratio | -8.8335 |
| sortino_ratio | -4.1730 |
| max_drawdown | 0.9432 |
| cagr | -0.8707 |
| net_avg_win | 29.8951 |
| net_avg_loss | -45.4552 |
| avg_hold_time_bars | 4.9522 |
| exposure | 0.2570 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

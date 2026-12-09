# EMA Hourly Continuation — KLV/USDT P26_55

**Symbol:** KLV/USDT  |  **P_fast:** 26  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 443 |
| net_profit_factor | 0.2798 |
| net_win_rate | 0.3792 |
| gross_profit_factor | 0.6337 |
| gross_win_rate | 0.4018 |
| sharpe_ratio | -10.0799 |
| sortino_ratio | -4.0918 |
| max_drawdown | 0.9492 |
| cagr | -0.8843 |
| net_avg_win | 21.9194 |
| net_avg_loss | -47.8581 |
| avg_hold_time_bars | 6.6433 |
| exposure | 0.2452 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

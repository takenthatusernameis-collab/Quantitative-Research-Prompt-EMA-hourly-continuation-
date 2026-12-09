# EMA Hourly Continuation — KRL/USDT P20_200

**Symbol:** KRL/USDT  |  **P_fast:** 20  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 113 |
| net_profit_factor | 0.5605 |
| net_win_rate | 0.5310 |
| gross_profit_factor | 1.1823 |
| gross_win_rate | 0.5487 |
| sharpe_ratio | -2.4161 |
| sortino_ratio | -0.4765 |
| max_drawdown | 0.3351 |
| cagr | -0.2213 |
| net_avg_win | 61.6641 |
| net_avg_loss | -124.5496 |
| avg_hold_time_bars | 70.9115 |
| exposure | 0.6677 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

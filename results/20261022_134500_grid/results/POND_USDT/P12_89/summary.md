# EMA Hourly Continuation — POND/USDT P12_89

**Symbol:** POND/USDT  |  **P_fast:** 12  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 451 |
| net_profit_factor | 0.5032 |
| net_win_rate | 0.3925 |
| gross_profit_factor | 0.7589 |
| gross_win_rate | 0.4013 |
| sharpe_ratio | -6.8337 |
| sortino_ratio | -2.7610 |
| max_drawdown | 0.8435 |
| cagr | -0.7320 |
| net_avg_win | 47.8005 |
| net_avg_loss | -61.3631 |
| avg_hold_time_bars | 14.5366 |
| exposure | 0.5463 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

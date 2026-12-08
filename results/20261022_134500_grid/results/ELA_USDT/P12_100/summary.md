# EMA Hourly Continuation — ELA/USDT P12_100

**Symbol:** ELA/USDT  |  **P_fast:** 12  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 447 |
| net_profit_factor | 0.4631 |
| net_win_rate | 0.4139 |
| gross_profit_factor | 0.6936 |
| gross_win_rate | 0.4161 |
| sharpe_ratio | -6.2628 |
| sortino_ratio | -2.5178 |
| max_drawdown | 0.8114 |
| cagr | -0.6991 |
| net_avg_win | 37.6294 |
| net_avg_loss | -57.3721 |
| avg_hold_time_bars | 14.7696 |
| exposure | 0.5502 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

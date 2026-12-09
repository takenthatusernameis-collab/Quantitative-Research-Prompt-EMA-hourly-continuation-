# EMA Hourly Continuation — KLV/USDT P55_144

**Symbol:** KLV/USDT  |  **P_fast:** 55  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 208 |
| net_profit_factor | 0.4256 |
| net_win_rate | 0.4183 |
| gross_profit_factor | 0.7571 |
| gross_win_rate | 0.4279 |
| sharpe_ratio | -5.0119 |
| sortino_ratio | -1.3647 |
| max_drawdown | 0.6446 |
| cagr | -0.5010 |
| net_avg_win | 52.2963 |
| net_avg_loss | -88.3531 |
| avg_hold_time_bars | 19.7933 |
| exposure | 0.3431 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

# EMA Hourly Continuation — KLV/USDT P20_89

**Symbol:** KLV/USDT  |  **P_fast:** 20  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 305 |
| net_profit_factor | 0.4445 |
| net_win_rate | 0.4393 |
| gross_profit_factor | 0.7977 |
| gross_win_rate | 0.4557 |
| sharpe_ratio | -5.3050 |
| sortino_ratio | -1.7489 |
| max_drawdown | 0.7199 |
| cagr | -0.5818 |
| net_avg_win | 41.6276 |
| net_avg_loss | -73.3827 |
| avg_hold_time_bars | 19.5180 |
| exposure | 0.4961 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

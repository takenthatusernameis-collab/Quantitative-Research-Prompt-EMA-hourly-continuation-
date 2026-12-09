# EMA Hourly Continuation — SD/USDT P34_144

**Symbol:** SD/USDT  |  **P_fast:** 34  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 301 |
| net_profit_factor | 0.5054 |
| net_win_rate | 0.4286 |
| gross_profit_factor | 0.7201 |
| gross_win_rate | 0.4319 |
| sharpe_ratio | -4.5384 |
| sortino_ratio | -1.4975 |
| max_drawdown | 0.6505 |
| cagr | -0.5024 |
| net_avg_win | 48.9913 |
| net_avg_loss | -72.7064 |
| avg_hold_time_bars | 14.5349 |
| exposure | 0.3617 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

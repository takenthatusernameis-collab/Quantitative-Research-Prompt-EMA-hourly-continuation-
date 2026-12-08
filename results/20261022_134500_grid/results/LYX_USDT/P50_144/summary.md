# EMA Hourly Continuation — LYX/USDT P50_144

**Symbol:** LYX/USDT  |  **P_fast:** 50  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 338 |
| net_profit_factor | 0.5406 |
| net_win_rate | 0.4201 |
| gross_profit_factor | 0.7153 |
| gross_win_rate | 0.4201 |
| sharpe_ratio | -4.7485 |
| sortino_ratio | -1.6500 |
| max_drawdown | 0.6642 |
| cagr | -0.5469 |
| net_avg_win | 54.8457 |
| net_avg_loss | -73.5020 |
| avg_hold_time_bars | 9.8876 |
| exposure | 0.2785 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

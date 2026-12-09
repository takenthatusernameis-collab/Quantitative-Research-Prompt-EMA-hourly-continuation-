# EMA Hourly Continuation — SPA/USDT P100_144

**Symbol:** SPA/USDT  |  **P_fast:** 100  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 305 |
| net_profit_factor | 0.3064 |
| net_win_rate | 0.3934 |
| gross_profit_factor | 0.7382 |
| gross_win_rate | 0.4295 |
| sharpe_ratio | -7.6460 |
| sortino_ratio | -2.5824 |
| max_drawdown | 0.8345 |
| cagr | -0.7222 |
| net_avg_win | 30.4379 |
| net_avg_loss | -64.4457 |
| avg_hold_time_bars | 6.2984 |
| exposure | 0.1601 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

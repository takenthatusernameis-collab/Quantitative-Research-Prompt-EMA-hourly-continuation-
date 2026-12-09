# EMA Hourly Continuation — DAO/USDT P20_144

**Symbol:** DAO/USDT  |  **P_fast:** 20  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 438 |
| net_profit_factor | 0.2526 |
| net_win_rate | 0.3288 |
| gross_profit_factor | 0.4295 |
| gross_win_rate | 0.3379 |
| sharpe_ratio | -9.7422 |
| sortino_ratio | -3.9212 |
| max_drawdown | 0.9283 |
| cagr | -0.8521 |
| net_avg_win | 21.7562 |
| net_avg_loss | -42.1880 |
| avg_hold_time_bars | 14.3767 |
| exposure | 0.5248 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

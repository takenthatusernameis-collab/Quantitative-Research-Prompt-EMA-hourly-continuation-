# EMA Hourly Continuation — HSK/USDT P8_144

**Symbol:** HSK/USDT  |  **P_fast:** 8  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 315 |
| net_profit_factor | 0.4287 |
| net_win_rate | 0.4222 |
| gross_profit_factor | 0.7363 |
| gross_win_rate | 0.4413 |
| sharpe_ratio | -5.8788 |
| sortino_ratio | -1.9558 |
| max_drawdown | 0.7490 |
| cagr | -0.6266 |
| net_avg_win | 41.9442 |
| net_avg_loss | -71.4997 |
| avg_hold_time_bars | 25.4349 |
| exposure | 0.6623 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

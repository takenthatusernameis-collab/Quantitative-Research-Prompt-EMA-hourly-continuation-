# EMA Hourly Continuation — GRASS/USDT P8_26

**Symbol:** GRASS/USDT  |  **P_fast:** 8  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 868 |
| net_profit_factor | 0.5115 |
| net_win_rate | 0.4516 |
| gross_profit_factor | 0.8869 |
| gross_win_rate | 0.4643 |
| sharpe_ratio | -8.5346 |
| sortino_ratio | -4.7904 |
| max_drawdown | 0.9599 |
| cagr | -0.9019 |
| net_avg_win | 25.6039 |
| net_avg_loss | -41.2211 |
| avg_hold_time_bars | 3.9366 |
| exposure | 0.2848 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

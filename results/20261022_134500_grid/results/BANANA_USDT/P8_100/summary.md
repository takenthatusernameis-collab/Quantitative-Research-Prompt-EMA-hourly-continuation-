# EMA Hourly Continuation — BANANA/USDT P8_100

**Symbol:** BANANA/USDT  |  **P_fast:** 8  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 343 |
| net_profit_factor | 0.7066 |
| net_win_rate | 0.5131 |
| gross_profit_factor | 1.0883 |
| gross_win_rate | 0.5248 |
| sharpe_ratio | -2.6879 |
| sortino_ratio | -0.9573 |
| max_drawdown | 0.5144 |
| cagr | -0.3584 |
| net_avg_win | 62.6748 |
| net_avg_loss | -93.4850 |
| avg_hold_time_bars | 23.8105 |
| exposure | 0.6751 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

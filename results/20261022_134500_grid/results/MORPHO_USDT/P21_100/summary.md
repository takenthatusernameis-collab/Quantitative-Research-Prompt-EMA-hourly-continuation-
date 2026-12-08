# EMA Hourly Continuation — MORPHO/USDT P21_100

**Symbol:** MORPHO/USDT  |  **P_fast:** 21  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 388 |
| net_profit_factor | 0.4806 |
| net_win_rate | 0.4304 |
| gross_profit_factor | 0.7723 |
| gross_win_rate | 0.4381 |
| sharpe_ratio | -5.8950 |
| sortino_ratio | -2.2041 |
| max_drawdown | 0.7767 |
| cagr | -0.6571 |
| net_avg_win | 42.6235 |
| net_avg_loss | -67.0140 |
| avg_hold_time_bars | 11.3402 |
| exposure | 0.3667 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

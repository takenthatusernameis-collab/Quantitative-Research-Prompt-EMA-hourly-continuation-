# EMA Hourly Continuation — PRCL/USDT P8_100

**Symbol:** PRCL/USDT  |  **P_fast:** 8  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 545 |
| net_profit_factor | 0.4821 |
| net_win_rate | 0.4000 |
| gross_profit_factor | 0.7125 |
| gross_win_rate | 0.4128 |
| sharpe_ratio | -7.5822 |
| sortino_ratio | -3.3551 |
| max_drawdown | 0.8962 |
| cagr | -0.7987 |
| net_avg_win | 38.0370 |
| net_avg_loss | -52.5964 |
| avg_hold_time_bars | 12.5486 |
| exposure | 0.5653 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

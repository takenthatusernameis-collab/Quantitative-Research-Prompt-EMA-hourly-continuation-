# EMA Hourly Continuation — BAN/USDT P8_100

**Symbol:** BAN/USDT  |  **P_fast:** 8  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 446 |
| net_profit_factor | 0.4861 |
| net_win_rate | 0.4193 |
| gross_profit_factor | 0.8016 |
| gross_win_rate | 0.4439 |
| sharpe_ratio | -6.7186 |
| sortino_ratio | -2.6902 |
| max_drawdown | 0.8387 |
| cagr | -0.7286 |
| net_avg_win | 42.1132 |
| net_avg_loss | -62.5449 |
| avg_hold_time_bars | 15.4596 |
| exposure | 0.5746 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

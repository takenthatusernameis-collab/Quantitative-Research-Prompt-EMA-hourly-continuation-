# EMA Hourly Continuation — GOAT/USDT P89_100

**Symbol:** GOAT/USDT  |  **P_fast:** 89  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 354 |
| net_profit_factor | 0.2436 |
| net_win_rate | 0.4040 |
| gross_profit_factor | 0.6473 |
| gross_win_rate | 0.4407 |
| sharpe_ratio | -8.9510 |
| sortino_ratio | -3.2769 |
| max_drawdown | 0.9016 |
| cagr | -0.8135 |
| net_avg_win | 20.3077 |
| net_avg_loss | -56.4939 |
| avg_hold_time_bars | 2.4661 |
| exposure | 0.0722 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

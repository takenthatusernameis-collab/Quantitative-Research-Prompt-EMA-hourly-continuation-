# EMA Hourly Continuation — GOAT/USDT P8_100

**Symbol:** GOAT/USDT  |  **P_fast:** 8  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 358 |
| net_profit_factor | 0.5496 |
| net_win_rate | 0.4693 |
| gross_profit_factor | 0.8352 |
| gross_win_rate | 0.4749 |
| sharpe_ratio | -4.1847 |
| sortino_ratio | -1.4912 |
| max_drawdown | 0.6629 |
| cagr | -0.5158 |
| net_avg_win | 45.9555 |
| net_avg_loss | -73.9373 |
| avg_hold_time_bars | 22.4609 |
| exposure | 0.6646 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

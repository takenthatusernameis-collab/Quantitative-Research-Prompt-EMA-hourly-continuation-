# EMA Hourly Continuation — GOAT/USDT P21_100

**Symbol:** GOAT/USDT  |  **P_fast:** 21  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 375 |
| net_profit_factor | 0.5271 |
| net_win_rate | 0.4507 |
| gross_profit_factor | 0.8089 |
| gross_win_rate | 0.4640 |
| sharpe_ratio | -4.8020 |
| sortino_ratio | -1.7450 |
| max_drawdown | 0.7303 |
| cagr | -0.5727 |
| net_avg_win | 45.5653 |
| net_avg_loss | -70.9204 |
| avg_hold_time_bars | 14.0773 |
| exposure | 0.4363 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

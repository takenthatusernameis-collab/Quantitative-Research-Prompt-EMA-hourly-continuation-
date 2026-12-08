# EMA Hourly Continuation — GOAT/USDT P89_200

**Symbol:** GOAT/USDT  |  **P_fast:** 89  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 214 |
| net_profit_factor | 0.5719 |
| net_win_rate | 0.4673 |
| gross_profit_factor | 0.8658 |
| gross_win_rate | 0.4720 |
| sharpe_ratio | -3.2350 |
| sortino_ratio | -0.8984 |
| max_drawdown | 0.4706 |
| cagr | -0.3493 |
| net_avg_win | 59.7967 |
| net_avg_loss | -91.7099 |
| avg_hold_time_bars | 11.2757 |
| exposure | 0.1994 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

# EMA Hourly Continuation — TLOS/USDT P89_100

**Symbol:** TLOS/USDT  |  **P_fast:** 89  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 197 |
| net_profit_factor | 0.1213 |
| net_win_rate | 0.3299 |
| gross_profit_factor | 0.6438 |
| gross_win_rate | 0.4112 |
| sharpe_ratio | -9.2300 |
| sortino_ratio | -2.6781 |
| max_drawdown | 0.8687 |
| cagr | -0.7729 |
| net_avg_win | 18.4448 |
| net_avg_loss | -74.8961 |
| avg_hold_time_bars | 3.5635 |
| exposure | 0.0585 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

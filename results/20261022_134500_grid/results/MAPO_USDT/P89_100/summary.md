# EMA Hourly Continuation — MAPO/USDT P89_100

**Symbol:** MAPO/USDT  |  **P_fast:** 89  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 258 |
| net_profit_factor | 0.1176 |
| net_win_rate | 0.2481 |
| gross_profit_factor | 0.7961 |
| gross_win_rate | 0.3527 |
| sharpe_ratio | -11.7181 |
| sortino_ratio | -3.9438 |
| max_drawdown | 0.9539 |
| cagr | -0.8925 |
| net_avg_win | 19.8416 |
| net_avg_loss | -55.6622 |
| avg_hold_time_bars | 3.5310 |
| exposure | 0.0759 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

# EMA Hourly Continuation — BAN/USDT P89_200

**Symbol:** BAN/USDT  |  **P_fast:** 89  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 293 |
| net_profit_factor | 0.4181 |
| net_win_rate | 0.4027 |
| gross_profit_factor | 0.7569 |
| gross_win_rate | 0.4300 |
| sharpe_ratio | -6.6484 |
| sortino_ratio | -2.1736 |
| max_drawdown | 0.7880 |
| cagr | -0.6639 |
| net_avg_win | 47.2071 |
| net_avg_loss | -76.1381 |
| avg_hold_time_bars | 9.2901 |
| exposure | 0.2268 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

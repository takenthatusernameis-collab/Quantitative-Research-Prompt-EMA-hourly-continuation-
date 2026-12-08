# EMA Hourly Continuation — CAT/USDT P89_200

**Symbol:** CAT/USDT  |  **P_fast:** 89  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 239 |
| net_profit_factor | 0.5310 |
| net_win_rate | 0.4477 |
| gross_profit_factor | 0.8465 |
| gross_win_rate | 0.4519 |
| sharpe_ratio | -4.1476 |
| sortino_ratio | -1.2184 |
| max_drawdown | 0.5604 |
| cagr | -0.4470 |
| net_avg_win | 58.8136 |
| net_avg_loss | -89.7826 |
| avg_hold_time_bars | 10.8536 |
| exposure | 0.2162 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

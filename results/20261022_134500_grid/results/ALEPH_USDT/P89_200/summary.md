# EMA Hourly Continuation — ALEPH/USDT P89_200

**Symbol:** ALEPH/USDT  |  **P_fast:** 89  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 239 |
| net_profit_factor | 0.4546 |
| net_win_rate | 0.4310 |
| gross_profit_factor | 0.7596 |
| gross_win_rate | 0.4351 |
| sharpe_ratio | -4.7678 |
| sortino_ratio | -1.3967 |
| max_drawdown | 0.6244 |
| cagr | -0.4964 |
| net_avg_win | 49.2999 |
| net_avg_loss | -82.1327 |
| avg_hold_time_bars | 9.6904 |
| exposure | 0.1930 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

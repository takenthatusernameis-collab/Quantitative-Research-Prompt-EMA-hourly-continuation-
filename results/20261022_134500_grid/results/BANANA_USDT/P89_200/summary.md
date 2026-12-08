# EMA Hourly Continuation — BANANA/USDT P89_200

**Symbol:** BANANA/USDT  |  **P_fast:** 89  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 196 |
| net_profit_factor | 0.6088 |
| net_win_rate | 0.4694 |
| gross_profit_factor | 0.9010 |
| gross_win_rate | 0.4796 |
| sharpe_ratio | -2.8140 |
| sortino_ratio | -0.7527 |
| max_drawdown | 0.4303 |
| cagr | -0.2990 |
| net_avg_win | 65.5888 |
| net_avg_loss | -95.3051 |
| avg_hold_time_bars | 17.6173 |
| exposure | 0.2854 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

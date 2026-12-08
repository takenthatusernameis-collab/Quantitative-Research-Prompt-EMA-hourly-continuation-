# EMA Hourly Continuation — BANANA/USDT P89_144

**Symbol:** BANANA/USDT  |  **P_fast:** 89  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 266 |
| net_profit_factor | 0.5374 |
| net_win_rate | 0.4662 |
| gross_profit_factor | 0.9045 |
| gross_win_rate | 0.4774 |
| sharpe_ratio | -4.2089 |
| sortino_ratio | -1.3146 |
| max_drawdown | 0.5928 |
| cagr | -0.4636 |
| net_avg_win | 54.0523 |
| net_avg_loss | -87.8281 |
| avg_hold_time_bars | 7.2970 |
| exposure | 0.1605 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

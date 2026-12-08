# EMA Hourly Continuation — GIGA/USDT P34_144

**Symbol:** GIGA/USDT  |  **P_fast:** 34  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 289 |
| net_profit_factor | 0.5673 |
| net_win_rate | 0.4256 |
| gross_profit_factor | 0.7740 |
| gross_win_rate | 0.4291 |
| sharpe_ratio | -4.2646 |
| sortino_ratio | -1.3825 |
| max_drawdown | 0.5947 |
| cagr | -0.4763 |
| net_avg_win | 62.9736 |
| net_avg_loss | -82.2477 |
| avg_hold_time_bars | 17.7474 |
| exposure | 0.4239 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

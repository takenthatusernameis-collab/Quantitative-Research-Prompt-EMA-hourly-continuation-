# EMA Hourly Continuation — MORPHO/USDT P21_26

**Symbol:** MORPHO/USDT  |  **P_fast:** 21  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 646 |
| net_profit_factor | 0.2670 |
| net_win_rate | 0.3638 |
| gross_profit_factor | 0.9117 |
| gross_win_rate | 0.4288 |
| sharpe_ratio | -14.6057 |
| sortino_ratio | -7.3509 |
| max_drawdown | 0.9956 |
| cagr | -0.9806 |
| net_avg_win | 15.4294 |
| net_avg_loss | -33.0436 |
| avg_hold_time_bars | 1.8204 |
| exposure | 0.0980 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

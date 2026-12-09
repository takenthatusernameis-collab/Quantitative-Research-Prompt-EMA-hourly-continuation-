# EMA Hourly Continuation — PRCL/USDT P12_144

**Symbol:** PRCL/USDT  |  **P_fast:** 12  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 443 |
| net_profit_factor | 0.4978 |
| net_win_rate | 0.3973 |
| gross_profit_factor | 0.7112 |
| gross_win_rate | 0.4041 |
| sharpe_ratio | -6.7246 |
| sortino_ratio | -2.6726 |
| max_drawdown | 0.8348 |
| cagr | -0.7229 |
| net_avg_win | 46.7540 |
| net_avg_loss | -61.9088 |
| avg_hold_time_bars | 15.7585 |
| exposure | 0.5770 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

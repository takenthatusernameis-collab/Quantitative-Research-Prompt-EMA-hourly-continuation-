# EMA Hourly Continuation — MORPHO/USDT P12_50

**Symbol:** MORPHO/USDT  |  **P_fast:** 12  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 592 |
| net_profit_factor | 0.4473 |
| net_win_rate | 0.4257 |
| gross_profit_factor | 0.8085 |
| gross_win_rate | 0.4476 |
| sharpe_ratio | -8.0976 |
| sortino_ratio | -3.7491 |
| max_drawdown | 0.9219 |
| cagr | -0.8408 |
| net_avg_win | 29.5231 |
| net_avg_loss | -48.9198 |
| avg_hold_time_bars | 7.0389 |
| exposure | 0.3473 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

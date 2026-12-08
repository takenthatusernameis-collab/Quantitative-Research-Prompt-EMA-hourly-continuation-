# EMA Hourly Continuation — GIGA/USDT P21_55

**Symbol:** GIGA/USDT  |  **P_fast:** 21  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 510 |
| net_profit_factor | 0.5342 |
| net_win_rate | 0.4137 |
| gross_profit_factor | 0.8023 |
| gross_win_rate | 0.4255 |
| sharpe_ratio | -6.9115 |
| sortino_ratio | -2.9765 |
| max_drawdown | 0.8671 |
| cagr | -0.7558 |
| net_avg_win | 46.5897 |
| net_avg_loss | -61.5492 |
| avg_hold_time_bars | 5.9941 |
| exposure | 0.2527 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

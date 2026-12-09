# EMA Hourly Continuation — POLS/USDT P34_55

**Symbol:** POLS/USDT  |  **P_fast:** 34  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 612 |
| net_profit_factor | 0.2948 |
| net_win_rate | 0.3121 |
| gross_profit_factor | 0.6617 |
| gross_win_rate | 0.3382 |
| sharpe_ratio | -13.5835 |
| sortino_ratio | -6.4955 |
| max_drawdown | 0.9888 |
| cagr | -0.9618 |
| net_avg_win | 21.6327 |
| net_avg_loss | -33.2959 |
| avg_hold_time_bars | 4.0114 |
| exposure | 0.2046 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

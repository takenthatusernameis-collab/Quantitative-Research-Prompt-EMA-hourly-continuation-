# EMA Hourly Continuation — NATIX/USDT P34_55

**Symbol:** NATIX/USDT  |  **P_fast:** 34  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 438 |
| net_profit_factor | 0.1941 |
| net_win_rate | 0.2922 |
| gross_profit_factor | 0.5434 |
| gross_win_rate | 0.3151 |
| sharpe_ratio | -11.9862 |
| sortino_ratio | -4.8571 |
| max_drawdown | 0.9684 |
| cagr | -0.9193 |
| net_avg_win | 18.2225 |
| net_avg_loss | -38.7549 |
| avg_hold_time_bars | 4.0023 |
| exposure | 0.1461 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

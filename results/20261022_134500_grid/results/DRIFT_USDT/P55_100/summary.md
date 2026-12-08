# EMA Hourly Continuation — DRIFT/USDT P55_100

**Symbol:** DRIFT/USDT  |  **P_fast:** 55  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 310 |
| net_profit_factor | 0.4616 |
| net_win_rate | 0.3903 |
| gross_profit_factor | 0.6985 |
| gross_win_rate | 0.4032 |
| sharpe_ratio | -6.0618 |
| sortino_ratio | -2.0530 |
| max_drawdown | 0.7332 |
| cagr | -0.6189 |
| net_avg_win | 51.9480 |
| net_avg_loss | -72.0507 |
| avg_hold_time_bars | 7.4161 |
| exposure | 0.1916 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

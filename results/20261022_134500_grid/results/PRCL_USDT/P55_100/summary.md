# EMA Hourly Continuation — PRCL/USDT P55_100

**Symbol:** PRCL/USDT  |  **P_fast:** 55  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 446 |
| net_profit_factor | 0.4942 |
| net_win_rate | 0.4215 |
| gross_profit_factor | 0.8238 |
| gross_win_rate | 0.4327 |
| sharpe_ratio | -7.3693 |
| sortino_ratio | -2.9442 |
| max_drawdown | 0.8743 |
| cagr | -0.7675 |
| net_avg_win | 45.0389 |
| net_avg_loss | -66.4102 |
| avg_hold_time_bars | 4.4126 |
| exposure | 0.1627 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

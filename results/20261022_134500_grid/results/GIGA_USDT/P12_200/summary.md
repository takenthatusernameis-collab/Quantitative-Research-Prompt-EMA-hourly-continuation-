# EMA Hourly Continuation — GIGA/USDT P12_200

**Symbol:** GIGA/USDT  |  **P_fast:** 12  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 229 |
| net_profit_factor | 0.6528 |
| net_win_rate | 0.4454 |
| gross_profit_factor | 0.8231 |
| gross_win_rate | 0.4454 |
| sharpe_ratio | -2.8675 |
| sortino_ratio | -0.8269 |
| max_drawdown | 0.4563 |
| cagr | -0.3194 |
| net_avg_win | 75.9983 |
| net_avg_loss | -93.4955 |
| avg_hold_time_bars | 37.9083 |
| exposure | 0.7175 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

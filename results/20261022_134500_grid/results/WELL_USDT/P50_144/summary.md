# EMA Hourly Continuation — WELL/USDT P50_144

**Symbol:** WELL/USDT  |  **P_fast:** 50  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 233 |
| net_profit_factor | 0.5315 |
| net_win_rate | 0.4292 |
| gross_profit_factor | 0.8849 |
| gross_win_rate | 0.4721 |
| sharpe_ratio | -4.2193 |
| sortino_ratio | -1.2323 |
| max_drawdown | 0.5623 |
| cagr | -0.4469 |
| net_avg_win | 63.0314 |
| net_avg_loss | -89.1688 |
| avg_hold_time_bars | 14.0901 |
| exposure | 0.2736 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

# EMA Hourly Continuation — WELL/USDT P21_200

**Symbol:** WELL/USDT  |  **P_fast:** 21  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 192 |
| net_profit_factor | 0.7389 |
| net_win_rate | 0.4896 |
| gross_profit_factor | 0.9855 |
| gross_win_rate | 0.4896 |
| sharpe_ratio | -1.9325 |
| sortino_ratio | -0.5170 |
| max_drawdown | 0.3826 |
| cagr | -0.2133 |
| net_avg_win | 84.3317 |
| net_avg_loss | -109.4716 |
| avg_hold_time_bars | 37.7083 |
| exposure | 0.6033 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

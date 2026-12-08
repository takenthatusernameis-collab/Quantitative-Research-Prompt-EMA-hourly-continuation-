# EMA Hourly Continuation — TOSHI/USDT P12_200

**Symbol:** TOSHI/USDT  |  **P_fast:** 12  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 239 |
| net_profit_factor | 0.5882 |
| net_win_rate | 0.4603 |
| gross_profit_factor | 0.8562 |
| gross_win_rate | 0.4644 |
| sharpe_ratio | -3.2538 |
| sortino_ratio | -0.9527 |
| max_drawdown | 0.4988 |
| cagr | -0.3626 |
| net_avg_win | 60.1262 |
| net_avg_loss | -87.1663 |
| avg_hold_time_bars | 36.3682 |
| exposure | 0.7184 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

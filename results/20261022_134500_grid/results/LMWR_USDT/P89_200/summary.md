# EMA Hourly Continuation — LMWR/USDT P89_200

**Symbol:** LMWR/USDT  |  **P_fast:** 89  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 262 |
| net_profit_factor | 0.4729 |
| net_win_rate | 0.4198 |
| gross_profit_factor | 0.7117 |
| gross_win_rate | 0.4237 |
| sharpe_ratio | -4.9391 |
| sortino_ratio | -1.5241 |
| max_drawdown | 0.6574 |
| cagr | -0.5156 |
| net_avg_win | 51.3409 |
| net_avg_loss | -78.5698 |
| avg_hold_time_bars | 12.9046 |
| exposure | 0.2818 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

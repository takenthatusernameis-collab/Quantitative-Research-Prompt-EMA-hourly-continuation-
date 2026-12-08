# EMA Hourly Continuation — HMSTR/USDT P26_200

**Symbol:** HMSTR/USDT  |  **P_fast:** 26  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 243 |
| net_profit_factor | 0.6345 |
| net_win_rate | 0.4733 |
| gross_profit_factor | 0.9263 |
| gross_win_rate | 0.4815 |
| sharpe_ratio | -2.9714 |
| sortino_ratio | -0.8829 |
| max_drawdown | 0.4592 |
| cagr | -0.3426 |
| net_avg_win | 65.9785 |
| net_avg_loss | -93.4238 |
| avg_hold_time_bars | 27.5967 |
| exposure | 0.5588 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

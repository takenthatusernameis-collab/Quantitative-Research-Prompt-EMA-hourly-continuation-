# EMA Hourly Continuation — LMWR/USDT P26_34

**Symbol:** LMWR/USDT  |  **P_fast:** 26  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 663 |
| net_profit_factor | 0.1683 |
| net_win_rate | 0.3288 |
| gross_profit_factor | 0.4733 |
| gross_win_rate | 0.3801 |
| sharpe_ratio | -15.1207 |
| sortino_ratio | -7.6704 |
| max_drawdown | 0.9962 |
| cagr | -0.9826 |
| net_avg_win | 9.2442 |
| net_avg_loss | -26.9128 |
| avg_hold_time_bars | 2.7753 |
| exposure | 0.1533 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

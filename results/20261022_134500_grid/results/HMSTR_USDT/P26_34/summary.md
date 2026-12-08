# EMA Hourly Continuation — HMSTR/USDT P26_34

**Symbol:** HMSTR/USDT  |  **P_fast:** 26  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 650 |
| net_profit_factor | 0.2107 |
| net_win_rate | 0.3462 |
| gross_profit_factor | 0.5414 |
| gross_win_rate | 0.3785 |
| sharpe_ratio | -14.8232 |
| sortino_ratio | -7.4657 |
| max_drawdown | 0.9960 |
| cagr | -0.9814 |
| net_avg_win | 11.8137 |
| net_avg_loss | -29.6838 |
| avg_hold_time_bars | 2.1569 |
| exposure | 0.1168 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

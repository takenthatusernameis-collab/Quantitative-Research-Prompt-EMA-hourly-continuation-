# EMA Hourly Continuation — ALEPH/USDT P12_26

**Symbol:** ALEPH/USDT  |  **P_fast:** 12  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 542 |
| net_profit_factor | 0.3189 |
| net_win_rate | 0.3838 |
| gross_profit_factor | 0.7282 |
| gross_win_rate | 0.4299 |
| sharpe_ratio | -10.7293 |
| sortino_ratio | -4.8005 |
| max_drawdown | 0.9665 |
| cagr | -0.9163 |
| net_avg_win | 21.7537 |
| net_avg_loss | -42.4857 |
| avg_hold_time_bars | 4.5111 |
| exposure | 0.2037 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

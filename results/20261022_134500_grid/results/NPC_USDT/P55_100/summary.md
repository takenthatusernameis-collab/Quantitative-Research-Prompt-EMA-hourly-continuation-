# EMA Hourly Continuation — NPC/USDT P55_100

**Symbol:** NPC/USDT  |  **P_fast:** 55  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 311 |
| net_profit_factor | 0.6592 |
| net_win_rate | 0.4984 |
| gross_profit_factor | 1.0057 |
| gross_win_rate | 0.5016 |
| sharpe_ratio | -3.1344 |
| sortino_ratio | -1.0607 |
| max_drawdown | 0.5128 |
| cagr | -0.3971 |
| net_avg_win | 62.3842 |
| net_avg_loss | -94.0320 |
| avg_hold_time_bars | 4.8875 |
| exposure | 0.1267 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

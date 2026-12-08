# EMA Hourly Continuation — HMSTR/USDT P20_26

**Symbol:** HMSTR/USDT  |  **P_fast:** 20  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 711 |
| net_profit_factor | 0.1746 |
| net_win_rate | 0.3122 |
| gross_profit_factor | 0.4939 |
| gross_win_rate | 0.3460 |
| sharpe_ratio | -17.1728 |
| sortino_ratio | -9.1141 |
| max_drawdown | 0.9990 |
| cagr | -0.9936 |
| net_avg_win | 9.5223 |
| net_avg_loss | -24.7527 |
| avg_hold_time_bars | 2.0042 |
| exposure | 0.1187 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

# EMA Hourly Continuation — PONKE/USDT P12_55

**Symbol:** PONKE/USDT  |  **P_fast:** 12  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 642 |
| net_profit_factor | 0.4809 |
| net_win_rate | 0.3941 |
| gross_profit_factor | 0.7707 |
| gross_win_rate | 0.4034 |
| sharpe_ratio | -8.9389 |
| sortino_ratio | -4.3015 |
| max_drawdown | 0.9459 |
| cagr | -0.8733 |
| net_avg_win | 34.5030 |
| net_avg_loss | -46.6652 |
| avg_hold_time_bars | 8.2461 |
| exposure | 0.4376 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

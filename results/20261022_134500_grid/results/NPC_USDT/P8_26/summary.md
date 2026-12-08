# EMA Hourly Continuation — NPC/USDT P8_26

**Symbol:** NPC/USDT  |  **P_fast:** 8  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 774 |
| net_profit_factor | 0.6074 |
| net_win_rate | 0.4690 |
| gross_profit_factor | 0.9531 |
| gross_win_rate | 0.4742 |
| sharpe_ratio | -6.9114 |
| sortino_ratio | -3.6748 |
| max_drawdown | 0.9161 |
| cagr | -0.8295 |
| net_avg_win | 38.8343 |
| net_avg_loss | -56.4729 |
| avg_hold_time_bars | 4.1731 |
| exposure | 0.2692 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

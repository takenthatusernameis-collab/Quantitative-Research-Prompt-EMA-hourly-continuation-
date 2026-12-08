# EMA Hourly Continuation — ACT/USDT P20_34

**Symbol:** ACT/USDT  |  **P_fast:** 20  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 473 |
| net_profit_factor | 0.4550 |
| net_win_rate | 0.4144 |
| gross_profit_factor | 0.8041 |
| gross_win_rate | 0.4271 |
| sharpe_ratio | -7.4764 |
| sortino_ratio | -3.0937 |
| max_drawdown | 0.8773 |
| cagr | -0.7767 |
| net_avg_win | 37.1306 |
| net_avg_loss | -57.7437 |
| avg_hold_time_bars | 5.2854 |
| exposure | 0.2083 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

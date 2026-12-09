# EMA Hourly Continuation — POLS/USDT P20_26

**Symbol:** POLS/USDT  |  **P_fast:** 20  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 736 |
| net_profit_factor | 0.2343 |
| net_win_rate | 0.2799 |
| gross_profit_factor | 0.6959 |
| gross_win_rate | 0.3220 |
| sharpe_ratio | -17.2825 |
| sortino_ratio | -9.2478 |
| max_drawdown | 0.9986 |
| cagr | -0.9917 |
| net_avg_win | 14.8323 |
| net_avg_loss | -24.6062 |
| avg_hold_time_bars | 3.7364 |
| exposure | 0.2292 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

# EMA Hourly Continuation — ZEUS/USDT P20_144

**Symbol:** ZEUS/USDT  |  **P_fast:** 20  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 332 |
| net_profit_factor | 0.5040 |
| net_win_rate | 0.3765 |
| gross_profit_factor | 0.6681 |
| gross_win_rate | 0.3795 |
| sharpe_ratio | -5.8674 |
| sortino_ratio | -2.0341 |
| max_drawdown | 0.7369 |
| cagr | -0.6174 |
| net_avg_win | 59.5004 |
| net_avg_loss | -71.2840 |
| avg_hold_time_bars | 23.1717 |
| exposure | 0.6411 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

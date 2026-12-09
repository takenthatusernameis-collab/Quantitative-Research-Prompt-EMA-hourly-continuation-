# EMA Hourly Continuation — TOKEN/USDT P20_144

**Symbol:** TOKEN/USDT  |  **P_fast:** 20  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 310 |
| net_profit_factor | 0.5672 |
| net_win_rate | 0.4645 |
| gross_profit_factor | 0.9213 |
| gross_win_rate | 0.4839 |
| sharpe_ratio | -4.2823 |
| sortino_ratio | -1.4154 |
| max_drawdown | 0.6334 |
| cagr | -0.5102 |
| net_avg_win | 56.7646 |
| net_avg_loss | -86.8189 |
| avg_hold_time_bars | 20.2839 |
| exposure | 0.5240 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

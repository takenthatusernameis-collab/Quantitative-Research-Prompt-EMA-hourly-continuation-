# EMA Hourly Continuation — TT/USDT P26_144

**Symbol:** TT/USDT  |  **P_fast:** 26  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 724 |
| net_profit_factor | 0.3788 |
| net_win_rate | 0.3329 |
| gross_profit_factor | 0.5910 |
| gross_win_rate | 0.3343 |
| sharpe_ratio | -8.7289 |
| sortino_ratio | -3.2885 |
| max_drawdown | 0.9828 |
| cagr | -0.7970 |
| net_avg_win | 24.8451 |
| net_avg_loss | -32.7301 |
| avg_hold_time_bars | 15.2707 |
| exposure | 0.5003 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

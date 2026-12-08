# EMA Hourly Continuation — LYX/USDT P100_144

**Symbol:** LYX/USDT  |  **P_fast:** 100  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 282 |
| net_profit_factor | 0.3783 |
| net_win_rate | 0.3794 |
| gross_profit_factor | 0.5820 |
| gross_win_rate | 0.3830 |
| sharpe_ratio | -6.2942 |
| sortino_ratio | -2.0310 |
| max_drawdown | 0.7446 |
| cagr | -0.6200 |
| net_avg_win | 41.7666 |
| net_avg_loss | -67.4985 |
| avg_hold_time_bars | 5.2092 |
| exposure | 0.1224 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

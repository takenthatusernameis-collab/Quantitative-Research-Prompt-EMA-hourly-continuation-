# EMA Hourly Continuation — LRC/USDT P8_26

**Symbol:** LRC/USDT  |  **P_fast:** 8  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 997 |
| net_profit_factor | 0.3587 |
| net_win_rate | 0.3410 |
| gross_profit_factor | 0.7205 |
| gross_win_rate | 0.3691 |
| sharpe_ratio | -16.1229 |
| sortino_ratio | -9.7847 |
| max_drawdown | 0.9989 |
| cagr | -0.9928 |
| net_avg_win | 16.4323 |
| net_avg_loss | -23.7069 |
| avg_hold_time_bars | 3.5817 |
| exposure | 0.2976 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

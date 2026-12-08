# EMA Hourly Continuation — TLM/USDT P55_144

**Symbol:** TLM/USDT  |  **P_fast:** 55  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 308 |
| net_profit_factor | 0.4152 |
| net_win_rate | 0.4058 |
| gross_profit_factor | 0.7096 |
| gross_win_rate | 0.4156 |
| sharpe_ratio | -6.2014 |
| sortino_ratio | -2.0639 |
| max_drawdown | 0.7552 |
| cagr | -0.6345 |
| net_avg_win | 42.6518 |
| net_avg_loss | -70.1681 |
| avg_hold_time_bars | 9.3669 |
| exposure | 0.2384 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
